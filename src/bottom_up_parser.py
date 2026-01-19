# src/bottom_up_parser.py
from .parser_base import Parser

class BottomUpParser(Parser):
    """
    Implementation of logic for Bottom-Up Parsing (e.g., Shift-Reduce).
    """
    def parse(self, input_string):
        """
        Attempt to parse the input_string using Shift-Reduce (Bottom-Up).
        Note: This is a simulation without a Parse Table. It greedily reduces
        matching suffixes on the stack.
        """
        self.steps = []
        input_tokens = list(input_string.replace(" ", "")) # Just characters for simple simulation
        stack = []
        
        self.steps.append(f"{'Stack':<20} | {'Input':<20} | Action")
        self.steps.append("-" * 60)
        
        step_count = 0 
        max_steps = 100 # Safety break
        
        while step_count < max_steps:
            # Format status for log
            stack_str = "".join(stack)
            input_str = "".join(input_tokens)
            
            # Check for Acceptance
            # Stack has only Start Symbol AND Input is empty
            if len(stack) == 1 and stack[0] == self.grammar.start_symbol and not input_tokens:
                self.steps.append(f"{stack_str:<20} | {input_str:<20} | ACCEPTED")
                return True
            
            # 1. Try to REDUCE
            # Look for a rule RHS that matches the top of the stack
            reduced = False
            
            # We need to check all rules. 
            # Strategy: Check longest RHS first to avoid partial reductions effectively?
            # Or just check all and pick one. 
            
            for lhs, productions in self.grammar.rules.items():
                for production in productions:
                    # Parse production into tokens (for this simple logic assume char or space split)
                    if ' ' in production:
                        rhs_tokens = production.split()
                    else:
                        rhs_tokens = list(production)
                        
                    # Check if stack ends with these tokens
                    n = len(rhs_tokens)
                    if len(stack) >= n and stack[-n:] == rhs_tokens:
                        # Found a match! Reduce.
                        # Pop RHS
                        for _ in range(n):
                            stack.pop()
                        # Push LHS
                        stack.append(lhs)
                        
                        self.steps.append(f"{stack_str:<20} | {input_str:<20} | REDUCE {lhs} -> {production}")
                        reduced = True
                        break # Break inner loop
                if reduced:
                    break # Break outer loop, restart cycle to see if we can reduce again
            
            if reduced:
                step_count += 1
                continue
                
            # 2. If no Reduce, try to SHIFT
            if input_tokens:
                next_token = input_tokens.pop(0)
                stack.append(next_token)
                self.steps.append(f"{stack_str:<20} | {input_str:<20} | SHIFT '{next_token}'")
            else:
                # No input left and cannot reduce. Fail.
                self.steps.append(f"{stack_str:<20} | {input_str:<20} | REJECTED (No actions left)")
                return False
                
            step_count += 1
            
        self.steps.append("Error: Max steps reached (Infinite Loop?)")
        return False

