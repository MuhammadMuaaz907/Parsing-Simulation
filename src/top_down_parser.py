# src/top_down_parser.py
from .parser_base import Parser

class TopDownParser(Parser):
    """
    Implementation of logic for Top-Down Parsing (e.g., Recursive Descent).
    """
    def parse(self, input_string):
        """
        Attempt to parse the input_string using Recursive Descent (Backtracking).
        """
        self.steps = []
        self.input = input_string.replace(" ", "")  # Simple tokenization for simulation
        
        start_symbol = self.grammar.start_symbol
        if not start_symbol:
            self.steps.append("Error: No start symbol in grammar.")
            return False

        self.steps.append(f"Starting Top-Down Parse for input: '{self.input}'")
        self.steps.append(f"Start Symbol: {start_symbol}")

        success, final_cursor = self._parse_symbol(start_symbol, 0)

        if success and final_cursor == len(self.input):
            self.steps.append(f"Success! Input '{self.input}' Accepted.")
            return True
        else:
            self.steps.append(f"Failure! Input '{self.input}' Rejected. Stopped at index {final_cursor}.")
            return False

    def _parse_symbol(self, symbol, cursor):
        """
        Recursive function to try matches.
        Returns (Success: bool, NewCursor: int)
        """
        # Case 1: Terminal (or char literal)
        if symbol not in self.grammar.non_terminals:
            # Handle empty string (epsilon)
            if symbol == 'epsilon' or symbol == 'ε':
                self.steps.append(f"  Match epsilon at {cursor}")
                return True, cursor

            if cursor < len(self.input) and self.input[cursor] == symbol:
                self.steps.append(f"  Matched terminal '{symbol}' at index {cursor}")
                return True, cursor + 1
            else:
                expected = symbol
                actual = self.input[cursor] if cursor < len(self.input) else "End-of-Input"
                # Only log detailed failure if we are deep? No, generic log is fine.
                # self.steps.append(f"  Failed: Expected '{expected}', Found '{actual}' at {cursor}")
                return False, cursor

        # Case 2: Non-Terminal - Try all productions (Backtracking)
        productions = self.grammar.get_rules_for(symbol)
        
        for production in productions:
            self.steps.append(f"Expanding {symbol} -> {production} (Cursor: {cursor})")
            
            temp_cursor = cursor
            match_success = True
            
            # Split production into components
            # Assuming simple single-char or space-separated logic from Grammar class
            if ' ' in production:
                parts = production.split()
            else:
                parts = list(production)

            for part in parts:
                sub_success, new_cursor = self._parse_symbol(part, temp_cursor)
                if sub_success:
                    temp_cursor = new_cursor
                else:
                    match_success = False
                    break # Stop this production, try next
            
            if match_success:
                return True, temp_cursor
            
            # If we are here, this production failed. Backtrack (implied by loop continuation)
            self.steps.append(f"  Backtracking from {symbol} -> {production}")

        # If all productions fail
        self.steps.append(f"Failed to match Non-Terminal '{symbol}' at index {cursor}")
        return False, cursor

