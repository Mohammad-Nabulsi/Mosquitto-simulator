import os
from dotenv import load_dotenv

load_dotenv()

PUB_BASE = os.getenv("PUB_PATH")
SUB_BASE = os.getenv("SUB_PATH")

publishers = ["temp", "hum", "people"]
subscribers = ["temp", "hum", "people"]


def run_script_in_new_terminal(path):
    os.system(f'start cmd /k python "{path}"')


def main():
    print("DEBUG -> PUB_BASE:", PUB_BASE)
    print("DEBUG -> SUB_BASE:", SUB_BASE)

    print("Starting all subscribers...")
    for s in subscribers:
        path = f"{SUB_BASE}{s}.py"
        print(f"Launching subscriber: {path}")
        run_script_in_new_terminal(path)

    print("Starting all publishers...")
    for p in publishers:
        path = f"{PUB_BASE}{p}.py"
        print(f"Launching publisher: {path}")
        run_script_in_new_terminal(path)

    print("\nAll MQTT publishers and subscribers are now running.")
    print("Check the opened CMD windows to see live messages.")


if __name__ == "__main__":
    main()
