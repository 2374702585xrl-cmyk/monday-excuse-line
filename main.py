import os

LINE = "I can't work today — my update installed over the weekend and I woke up as a printer: I accept paper only and refuse all other input."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: The Monday Excuse Line (final)
