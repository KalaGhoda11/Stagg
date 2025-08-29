
from pathlib import Path
import time

LOG = Path("keylog.txt")

def main():
    print("This will prompt you to type lines. Press ENTER after each line.")
    print("Type 'STOP' (without quotes) to finish and exit.")
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"demo run at {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    while True:
        try:
            line = input("> ")
        except EOFError:
            break
        if line.strip().upper() == "STOP":
            print("Stopping demo.")
            break
        with LOG.open("a", encoding="utf-8") as f:
            f.write(line + "\n")
    print("Demo complete. Logged lines are saved in keylog.txt")

if __name__ == '__main__':
    main()
