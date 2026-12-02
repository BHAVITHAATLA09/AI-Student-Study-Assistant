import csv
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

HOURS = "Monday to Saturday, 9 AM to 6 PM"

FAQS = [
    "We deliver cakes within our local area.",
    "Please order at least one day in advance.",
    "Eggless cakes are available.",
    "We accept online payments and cash."
]


def save_order(order: dict, path: str = "data/orders.csv") -> None:
    os.makedirs("data", exist_ok=True)
    is_new = not os.path.exists(path)

    with open(path, "a", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["name", "item", "qty", "date", "eggless", "total"]
        )
        if is_new:
            writer.writeheader()
        writer.writerow(order)


@tool
def search_faq(question: str) -> str:
    """Answer common questions about bakery delivery, ordering and payments."""
    return "\n".join(FAQS)


@tool
def get_price(item: str) -> str:
    """Get the price of a cake from the bakery menu."""
    item = item.lower()

    if item in MENU:
        return f"{item} costs Rs {MENU[item]}"

    return "Sorry, this item is not available."


@tool
def is_open() -> str:
    """Get the bakery opening hours."""
    return f"Our bakery timings are: {HOURS}"