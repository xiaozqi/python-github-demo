# Python GitHub Demo

A small Python project created to practise the complete GitHub workflow:
creating a repository, cloning it, writing and testing code, committing,
pushing, and pulling updates.

## Features

- Calculates the average of a list of scores.
- Converts the average to a letter grade.
- Prints a clean text report.
- Includes an optional interactive mode.

## Requirements

- Python 3.6 or newer
- No third-party packages are required.

## Run

```bash
python3 main.py
```

Interactive mode:

```bash
python3 main.py --interactive
```

## Project structure

```text
.
├── main.py            # program entry point
├── utils.py           # average, grade, and report helpers
├── requirements.txt   # third-party dependencies (none)
├── README.md          # project documentation
└── .gitignore         # Python ignore rules
```

## Example output

```text
=== Python GitHub Demo ===
Student : Alice
Scores  : 92, 88, 95
Average : 91.67
Highest : 95.00
Grade   : A
```
