import logging
import uuid
from langgraph.types import Command
from langgraph.errors import GraphRecursionError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[
        logging.FileHandler("team.log"),
        logging.StreamHandler()
    ]
)

from team import graph

print("Type a customer message, or start with 'Owner:' for owner requests. 'quit' to stop.")

while True:
    msg = input("\n> ").strip()

    if msg.lower() == "quit":
        break

    config = {
        "configurable": {"thread_id": str(uuid.uuid4())},
        "recursion_limit": 15
    }

    try:
        result = graph.invoke(
            {"message": msg, "done": []},
            config
        )

        if "__interrupt__" in result:
            order = result["__interrupt__"][0].value["order"]

            print(
                f"OWNER, approve? {order['name']} · "
                f"{order['qty']} x {order['item']} · "
                f"{order['date']} · Rs {order['total']}"
            )

            answer = input("yes / no: ")
            result = graph.invoke(
                Command(resume=answer),
                config
            )

        print("Bot:", result["reply"])

    except GraphRecursionError:
        print("Bot: Sorry, that took longer than expected. The owner will reply personally.")

    except Exception:
        logging.getLogger("team").exception("error")
        print("Bot: Sorry, something went wrong. Please try again.")