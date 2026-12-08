# Formal Languages and Automata — Lexical Analyzer

A lightweight Python & **Tkinter** desktop application that validates whether an input string is a legal programming language variable identifier.

## Validation Rules

- Cannot be empty or whitespace-only
- Cannot be a reserved keyword (`int`, `float`, `double`, `char`, `string`, `boolean`, `if`, `else`, `for`, `while`, `do`, `switch`, `case`, `break`, `continue`, `return`, `class`, `public`, `private`, `protected`, `void`, `static`)
- Must start with an ASCII letter (`a-z` or `A-Z`)
- Remaining characters may only contain ASCII letters, digits (`0-9`), or underscores (`_`)

## Getting Started

No external dependencies are required (uses Python's built-in `tkinter` module).

```bash
# Clone the repository
git clone https://github.com/metehanbucan/formal-languages-and-automata-project.git
cd formal-languages-and-automata-project

# Run the GUI application
python lexical_analyzer.py
```
