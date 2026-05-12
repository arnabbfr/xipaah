from translator import Translator

# ── CONFIG ──────────────────────────────────────────────
MODEL_PATH = "Llama-3.2-3B-Instruct-Q4_K_M.gguf"
# ─────────────────────────────────────────────────────────

BANNER = """
╔══════════════════════════════════════════════════════╗
║         XIPAAH-AI  —  Xipaah-Ai (root)              ║
║   Preserving Assam's Endangered Dialects             ║
║   Powered by llama.cpp  |  100% Offline & Private    ║
╚══════════════════════════════════════════════════════╝
"""


def print_result(result: dict):
    print("\n" + "─" * 54)
    print(f"  Dialect   : {result['dialect']}")
    print(f"  Direction : {result['direction'].replace('_', ' → ')}")
    print(f"  Input     : {result['input']}")
    print(f"  Output    : {result['output']}")
    print("─" * 54 + "\n")


def main():
    print(BANNER)

    # Initialize translator (loads model once — Singleton at work)
    print("Initializing Xipaah-Ai engine...")
    engine = Translator(MODEL_PATH)

    dialects = engine.available_dialects()
    print(f"\nAvailable dialects: {', '.join(dialects)}\n")

    while True:
        print("Options:")
        print("  [1] Translate English/Assamese → Dialect")
        print("  [2] Translate Dialect → English")
        print("  [3] Run demo (preset examples)")
        print("  [q] Quit\n")

        choice = input("Enter choice: ").strip().lower()

        if choice == "q":
            print("\nXipaah-Ai shutting down. Data stays local. Always.\n")
            break

        elif choice == "1":
            text = input("Enter English or Assamese text: ").strip()
            print(f"Available dialects: {', '.join(dialects)}")
            dialect = input("Choose dialect: ").strip().lower()
            try:
                result = engine.translate(text, dialect, "to_dialect")
                print_result(result)
            except ValueError as e:
                print(f"\n[Error] {e}\n")

        elif choice == "2":
            text = input("Enter dialect text: ").strip()
            print(f"Available dialects: {', '.join(dialects)}")
            dialect = input("Choose dialect: ").strip().lower()
            try:
                result = engine.translate(text, dialect, "to_english")
                print_result(result)
            except ValueError as e:
                print(f"\n[Error] {e}\n")

        elif choice == "3":
            print("\n[DEMO] Running preset translation examples...\n")

            demo_cases = [
                ("Hello, how are you?",       "tiwa",   "to_dialect"),
                ("Water is life.",             "ahom",   "to_dialect"),
                ("The forest is our home.",    "karbi",  "to_dialect"),
                ("Mother and child.",          "dimasa", "to_dialect"),
            ]

            for text, dialect, direction in demo_cases:
                print(f"Translating: '{text}' → {dialect.capitalize()}...")
                try:
                    result = engine.translate(text, dialect, direction)
                    print_result(result)
                except Exception as e:
                    print(f"[Error] {e}\n")

        else:
            print("\nInvalid choice. Please enter 1, 2, 3, or q.\n")


if __name__ == "__main__":
    main()
