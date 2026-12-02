import logging
import re
from typing import Literal
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt
from tools import llm, MENU, get_price, is_open, search_faq, save_order

log = logging.getLogger("team")


class Order(BaseModel):
    name: str
    item: Literal["plum cake", "chocolate cake", "cupcake"]
    qty: int = Field(ge=1)
    date: str
    eggless: bool


SALES_PROMPT = """
You are Sales & Support for Sweet Crumbs Home Bakery.
Use get_price, is_open and search_faq when needed.
Never guess.
Collect name, item, quantity, pickup date and eggless preference.
Ask for missing details.
Keep your answer under 60 words.
"""

sales_agent = create_agent(
    model=llm,
    tools=[get_price, is_open, search_faq],
    system_prompt=SALES_PROMPT
)


def sales(state: dict) -> dict:
    message = state["message"]
    lower = message.lower()

    try:
        result = sales_agent.invoke({
            "messages": [{"role": "user", "content": message}]
        })
        reply = result["messages"][-1].content

    except Exception as e:
        log.warning("Sales agent error: %s", e)
        reply = search_faq.invoke({"question": message})

    update = {
        "reply": reply,
        "done": state.get("done", []) + ["sales"]
    }

    order_words = ["order", "book", "buy", "want", "need"]
    has_cake = any(item in lower for item in MENU)

    if has_cake and any(word in lower for word in order_words):
        try:
            name_match = re.search(
                r"(?:i'm|i am|my name is)\s+([a-z]+)",
                lower
            )
            qty_match = re.search(r"\b(\d+)\b", lower)
            date_match = re.search(r"\bfor\s+(.+)$", lower)

            item = next(
                (item for item in MENU if item in lower),
                None
            )

            if name_match and qty_match and date_match and item:
                order = {
                    "name": name_match.group(1).capitalize(),
                    "item": item,
                    "qty": int(qty_match.group(1)),
                    "date": date_match.group(1).strip(),
                    "eggless": "eggless" in lower
                }

                order["total"] = MENU[item] * order["qty"]
                update["order"] = order

        except Exception as e:
            log.warning("Order extraction failed: %s", e)

    log.info("sales: order=%s", update.get("order"))
    return update


def marketing(state: dict) -> dict:
    post = llm.invoke([
        (
            "system",
            "Write short, warm Instagram posts for Sweet Crumbs Home Bakery. "
            "Stay under 40 words. Never invent prices or offers."
        ),
        ("human", state["message"])
    ]).content

    return {
        "post": post,
        "reply": "Draft post for you to review:\n" + post,
        "done": state.get("done", []) + ["marketing"]
    }


def owner_approval(state: dict) -> dict:
    decision = interrupt({
        "question": "Approve this order?",
        "order": state["order"]
    })

    approved = str(decision).strip().lower() in ("yes", "y")
    return {"approved": approved}


def operations(state: dict) -> dict:
    order = state["order"]
    save_order(order)

    invoice = (
        f"INVOICE - Sweet Crumbs Home Bakery\n"
        f"{order['name']} - {order['qty']} x {order['item']}"
        f"{' (eggless)' if order['eggless'] else ''}"
        f" - pickup {order['date']}\n"
        f"Total: Rs {order['total']}"
    )

    return {
        "invoice": invoice,
        "reply": f"Confirmed, {order['name']}!\n{invoice}",
        "done": state.get("done", []) + ["operations"]
    }


def decline(state: dict) -> dict:
    return {
        "reply": "Sorry, we can't confirm this order right now. "
                 "The owner will contact you shortly."
    }