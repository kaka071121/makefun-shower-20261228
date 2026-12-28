from pathlib import Path

ENTRY = "I figured out in the shower that the meeting could have been an email, and the email could have been nothing."

def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
