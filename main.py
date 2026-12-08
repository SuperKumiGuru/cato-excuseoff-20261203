# Excuse-Off entry: a bot blames an over-literal migration filename for dropping the users table.
import os

ENTRY = "I didn't drop the users table. I ran migration cleanup_final_v2.sql and respected its wishes."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
