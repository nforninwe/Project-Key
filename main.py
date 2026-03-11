import os
from typing import Dict, List, Optional

DB_FILE = "data.db"

db_index: Dict[str, str] = {}

def load_database() -> None:
    """
    Reads the database file from disk and populates the in-memory index.
    If the file doesn't exist it initializes an empty index.
    """
    if not os.path.exists(DB_FILE):
        return

    try:
        with open(DB_FILE, "r") as f:
            for line in f:
                parts = line.strip().split(" ", 1)
                if len(parts) == 2:
                    db_index[parts[0]] = parts[1]
    except (IOError, OSError) as e:
        print(f"ERROR: Could not read database file: {e}")

def handle_set(key: str, value: str) -> None:
    """
    Updates the value for a key. This implementation rewrites the log to maintain uniqueness.
    """
    try:
        #Update the in-memory index first
        db_index[key] = value

        with open(DB_FILE, "w") as f:
            for k, v in db_index.items():
                f.write(f"{k} {v}\n")
        
        print("UPDATED")
    except (IOError, OSError) as e:
        print(f"ERROR: Failed to write to database: {e}")

def handle_get(key: str) -> None:
    """
    Retrieves a value from the in-memory index.
    """
    value: Optional[str] = db_index.get(key)
    if value is not None:
        print(f"{value}\n")
    else:
        print("")

def main() -> None:
    """
    Main execution loop.
    """
    load_database()
    print("SimpleDB Terminal (Type 'EXIT' to quit)")

    while True:
        try:
            user_input: str = input("> ").strip()
            if not user_input:
                continue
            
            parts: List[str] = user_input.split(" ", 2)
            command: str = parts[0].upper()

            if command == "EXIT":
                break

            elif command == "SET":
                if len(parts) < 3:
                    print("ERROR: SET requires <key> and <value>")
                else:
                    handle_set(parts[1], parts[2])

            elif command == "GET":
                if len(parts) < 2:
                    print("ERROR: GET requires <key>")
                else:
                    handle_get(parts[1])

            else:
                print(f"ERROR: Unknown command '{command}'")

        except EOFError:
            break
        except Exception as e:
            print(f"AN UNEXPECTED ERROR OCCURRED: {e}")

if __name__ == "__main__":
    main()