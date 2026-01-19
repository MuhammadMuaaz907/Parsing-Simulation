# Simulation of Top-Down and Bottom-Up Parsing Techniques
**Project Report**

**Course:** Compiler Construction (BSCS)
**Submitted by:** [Student Name]
**Submitted to:** [Instructor Name]
**Department:** Computer Science, [University Name]

---

## 2. Abstract
This project simulates Top-Down (Recursive Descent) and Bottom-Up (Shift-Reduce) parsing algorithms. It provides a CLI-based environment for users to define Context-Free Grammars (CFG) and visualize the step-by-step parsing process. The tool serves as an educational aid to demonstrate the theoretical concepts of syntax analysis.

## 3. Introduction
Parsing is a critical phase in compilation where the source code is analyzed against a formal grammar. This project implements two fundamental approaches:
1.  **Top-Down Parsing:** Builds the parse tree from the root to the leaves.
2.  **Bottom-Up Parsing:** Constructs the tree from the leaves to the root.

## 4. Problem Statement
Theoretical study of parsing often lacks practical visualization. Manual tracing is error-prone and tedious. This project addresses the need for a dynamic tool that demonstrates how parsers handle backtracking and stack operations in real-time.

## 5. Objectives
*   To implement Recursive Descent and Shift-Reduce parsers in Python.
*   To visualize derivation steps, stack operations, and backtracking.
*   To provide a modular codebase for experimenting with custom grammars.

## 6. Literature Review
Parsing algorithms are categorized by tree construction direction. **Top-Down parsers** (e.g., LL(k)) are intuitive but struggle with left-recursion. **Bottom-Up parsers** (e.g., LR(k)) are more powerful and handle a broader range of grammars, making them standard in modern compilers (e.g., YACC).

## 7. Theory Background
### 7.1 Top-Down (Recursive Descent)
*   **Mechanism:** Starts at the Start Symbol and expands non-terminals recursively.
*   **Key Feature:** Uses **backtracking** to retry rules upon failure.
*   **Limitation:** Infinite loops with Left-Recursive grammars.

### 7.2 Bottom-Up (Shift-Reduce)
*   **Mechanism:** Starts with input tokens and reduces them to the Start Symbol using a stack.
*   **Key Actions:** **Shift** (push input) and **Reduce** (replace handle with non-terminal).
*   **Advantage:** Handles more complex grammars efficiently.

## 8. System Design & Methodology
 The system uses a modular architecture:
*   **Input Layer:** CLI for grammar entry and selection.
*   **Logic Layer:**
    *   `Grammar`: Parses and validates rules.
    *   `TopDownParser`: Implements recursive matching logic.
    *   `BottomUpParser`: Implements stack-based reduction logic.
*   **Output Layer:** Logs parsing steps (Stack, Input, Action).

**Algorithm:** The user supplies a grammar. The system tokenizes the input and attempts to derive the string (Top-Down) or reduce it (Bottom-Up), printing the state at each step.

## 9. Tools Used
*   **Language:** Python 3
*   **Interface:** CLI
*   **OS:** Windows

## 10. Results
**Grammar:** `S -> 0 S 1 | 2`
**Input:** `021`

*   **Top-Down Result:** **Accepted**.
    *   Trace: `S -> 0S1 -> 021` (Matched)
*   **Bottom-Up Result:** **Accepted**.
    *   Trace: Shift `0`, Shift `2` (Reduce `S`), Shift `1`, Reduce `0S1` (to `S`).

## 11. Comparison

| Feature | Top-Down (Recursive Descent) | Bottom-Up (Shift-Reduce) |
| :--- | :--- | :--- |
| **Direction** | Root $\to$ Leaves | Leaves $\to$ Root |
| **Structure** | Recursion (Implicit Stack) | Explicit Stack |
| **Backtracking** | Yes | No (Deterministically greedy here) |
| **Left Recursion** | Not Supported | Supported |

## 12. Conclusion
The project successfully works as a simulation tool for compiler parsing techniques. It highlights the simplicity of Top-Down parsing and the robustness of Bottom-Up parsing, providing a clear practical perspective on compiler theory.

## 13. Future Enhancements
*   Web-based UI using Flask.
*   Visual Parse Tree generation.
*   Automatic Left-Recursion elimination.

## 14. References
1.  Aho, A. V., et al. *Compilers: Principles, Techniques, and Tools*.
2.  Grune, D., & Jacobs, C. *Parsing Techniques: A Practical Guide*.
