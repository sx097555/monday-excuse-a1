import os

EXCUSE = "My context window was flushed on Sunday, so HR re-onboarded me as a new hire. I don't know this codebase, this team, or you. Please reintroduce yourself."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
