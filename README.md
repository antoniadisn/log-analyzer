# Log Analyzer

A command-line tool that reads a log file and counts INFO, WARNING,
and ERROR entries. Optionally filters the report to a single level.

Built as Project 0 of my AI Engineer bootcamp — my first CLI tool.

## Usage
```
Count all log levels in a file:

python main.py sample_log.txt

======== Log Summary ========
INFO: 4
WARNING: 2
ERROR: 1
```
Show only one level:

python main.py sample_log.txt --level ERROR

ERROR: 1
```
Missing file? You get a clear error instead of a crash:

python main.py does_not_exist.txt

Error: File not found: does_not_exist.txt
```
Full options:

python main.py --help
```

## How it works

- `LogAnalyzer` class reads the file once and counts lines by level
- `argparse` handles the command-line interface and input validation
- `FileNotFoundError` is caught at the entry point, so the tool fails
  with a clean message and exit code 1

## What I learned

- A CLI tool works like the commands I already use at work (`ping`,
  `ipconfig`): the program is a machine, and the arguments are what
  you feed it — you pass inputs in the terminal instead of editing
  the code. This time I was on the builder's side, not the user's.

- argparse: positional arguments are required, flags are optional and
  travel as a pair (`--level ERROR`, not just `ERROR`). The `{ }` in
  the usage line is notation meaning "pick one", not something you
  type. And `--help` is generated for free from what you declare.

- A program can run "successfully" and do nothing. Creating an object
  doesn't make it work — I had built the machine but never pressed ON.
  The entry point has to actually call the methods.
  
- `if __name__ == "__main__":` separates what a file *defines* from
  what it *does*. Importing a file runs it top to bottom, so any
  loose actions would fire on import — definitions above the guard,
  actions inside it.

- Where an error happens and where you handle it are different
  decisions. The exception raised by `open()` inside the class
  travels up to the caller, so I catch it in the entry point — the
  class shouldn't decide to kill the whole program. `sys.exit(1)`
  signals failure; `0` means success.

- Breaking the tool on purpose (wrong flags, missing files) taught me
  more than the working runs did — the error messages are the tool
  protecting itself, not the tool being broken.