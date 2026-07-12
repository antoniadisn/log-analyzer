import argparse   # stdlib module: reads arguments typed in the terminal
import sys

class LogAnalyzer:
    """Reads a log file and counts INFO / WARNING / ERROR lines."""

    def __init__(self, file_path):
        # Runs ONCE, when the object is created.
        # Stores the data this analyzer will carry around.
        self.file_path = file_path                                # which file to analyze
        self.log_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}   # counters, all start at 0

    def read_and_count(self):
        # Opens the file, walks every line, updates the counters.
        with open(self.file_path, "r") as file:   # "with" closes the file automatically
            lines = file.readlines()              # whole file -> list of strings
        for line in lines:
            if line.startswith("INFO"):
                self.log_counts["INFO"] += 1      # += 1 means "add one to current value"
            elif line.startswith("WARNING"):
                self.log_counts["WARNING"] += 1
            elif line.startswith("ERROR"):
                self.log_counts["ERROR"] += 1

    def print_summary(self):
        # Display only — no counting logic here (separation of concerns).
        print("======== Log Summary ========")
        print(f"INFO: {self.log_counts['INFO']}")
        print(f"WARNING: {self.log_counts['WARNING']}")
        print(f"ERROR: {self.log_counts['ERROR']}")


if __name__ == "__main__":
    # Only runs when this file is executed directly (not imported).

    # 1. Define what the terminal command looks like.
    parser = argparse.ArgumentParser(description="Count log levels in a log file")
    parser.add_argument("file_path")          # positional = required
    parser.add_argument("--level",            # flag = optional
                        choices=["INFO", "WARNING", "ERROR"])  # anything else is rejected

    # 2. Read what the user ACTUALLY typed. Wrong usage -> argparse
    #    prints the usage error you saw and stops the program here.
    args = parser.parse_args()

    # 3. Build the analyzer with the path from the terminal...
    analyzer = LogAnalyzer(args.file_path)
    try:
        analyzer.read_and_count()
    except FileNotFoundError:
        print(f"Error: File not found: {args.file_path}", file=sys.stderr)
        sys.exit(1)  # exit with error code 1
    if args.level:
        print(f"{args.level}: {analyzer.log_counts[args.level]}")
    else:
        analyzer.print_summary()
