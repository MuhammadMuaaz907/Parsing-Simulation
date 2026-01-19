# Simulation of Top-Down and Bottom-Up Parsing

## Project Overview
This project is an educational simulation designed to demonstrate the inner workings of two fundamental parsing strategies used in Compiler Construction:
1.  **Top-Down Parsing** (specifically Recursive Descent with Backtracking)
2.  **Bottom-Up Parsing** (specifically Shift-Reduce)

The application provides a generic Command Line Interface (CLI) that allows users to define Context-Free Grammars (CFG) and visualize the step-by-step derivation or reduction process for a given input string.

## How to Run
1.  Ensure you have **Python 3.x** installed.
2.  Navigate to the project root directory.
3.  Execute the main script:
    ```bash
    python main.py
    ```
4.  Follow the on-screen prompts to:
    -   Enter a grammar (or use the default Palindrome grammar).
    -   Select a parsing method.
    -   Enter an input string to parse.

## Example Usage

### Default Grammar
The default grammar represents a language of palindromes over `{0, 1, 2}`:
```text
S -> 0 S 0 | 1 S 1 | 2
```

### 1. Top-Down Parsing (Recursive Descent)
**Input:** `021` (Invalid palindrome)
**Output Preview:**
```text
Starting Top-Down Parse for input: '021'
Start Symbol: S
Expanding S -> 0 S 0 (Cursor: 0)
  Matched terminal '0' at index 0
  Expanding S -> 2 (Cursor: 1)
    Matched terminal '2' at index 1
  Failed: Expected '0', Found '1' at index 2
  Backtracking...
Result: REJECTED
```

### 2. Bottom-Up Parsing (Shift-Reduce)
**Input:** `020` (Valid palindrome)
**Output Preview:**
```text
Stack                | Input                | Action
------------------------------------------------------------
                     | 020                  | SHIFT '0'
0                    | 20                   | SHIFT '2'
02                   | 0                    | REDUCE S -> 2
0S                   | 0                    | SHIFT '0'
0S0                  |                      | REDUCE S -> 0 S 0
S                    |                      | ACCEPTED
```

## Concepts Explained

### Top-Down Parsing (Recursive Descent)
This strategy builds the parse tree from the top (Start Symbol) down to the leaves (Terminals).
-   **Method**: It attempts to match the input by recursively expanding non-terminals.
-   **Backtracking**: If a production rule fails to match the input, the parser "backtracks" (undoes its steps) and tries the next available rule.
-   **Pros**: Intuitive and easy to implement manually.
-   **Cons**: Can be slow due to backtracking; cannot handle Left-Recursive grammars without modification.

### Bottom-Up Parsing (Shift-Reduce)
This strategy builds the parse tree from the leaves (Input String) up to the root (Start Symbol).
-   **Method**: It uses a stack to hold symbols.
    -   **Shift**: Move the next input symbol onto the stack.
    -   **Reduce**: Replace a sequence of symbols on top of the stack with a non-terminal that produces them.
-   **Pros**: More powerful; handles a larger class of grammars (like LR).
-   **Cons**: More complex to implement; usually requires a parsing table (skipped here in favor of a greedy simulation).

## Future Enhancements
The current implementation relies on a CLI. A planned future enhancement is to wrap this logic in a **Flask Web Application**. 
-   **Frontend**: A web interface to input grammars and strings visually.
-   **Backend**: The existing Python classes (`Grammar`, `TopDownParser`, `BottomUpParser`) will process requests and return the parsing steps as JSON to be rendered dynamically in the browser.
