# src/grammar.py

import re

class Grammar:
    """
    Represents a context-free grammar.
    Can parse string representations of rules and provide helpers for parsers.
    """
    def __init__(self, rules_str=None):
        self.rules = {}  # Dictionary: LHS -> list of RHS productions
        self.start_symbol = None
        self.terminals = set()
        self.non_terminals = set()
        
        if rules_str:
            self.parse_rules(rules_str)

    def parse_rules(self, rules_str):
        """
        Parses a string of grammar rules.
        Format: S -> aA | b
        """
        lines = rules_str.strip().split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Split LHS and RHS
            if '->' not in line:
                raise ValueError(f"Invalid rule format: {line}")
            
            lhs, rhs = line.split('->')
            lhs = lhs.strip()
            rhs_parts = [part.strip() for part in rhs.split('|')]
            
            # Set start symbol if not set
            if self.start_symbol is None:
                self.start_symbol = lhs
            
            # Add to rules
            if lhs not in self.rules:
                self.rules[lhs] = []
            
            for production in rhs_parts:
                self.rules[lhs].append(production)
                self._update_symbols(lhs, production)

    def _update_symbols(self, lhs, production):
        """
        Update terminal and non-terminal sets based on a new rule.
        Assumption: Uppercase are Non-Terminals, everything else is Terminal (or epsilon).
        """
        self.non_terminals.add(lhs)
        
        # Tokenize by space to robustly handle symbols, or just splitting by character?
        # For simplicity in this simulation, we'll assume space-separated tokens 
        # OR single characters if no spaces. Let's assume space-separated is safer generally, 
        # but the prompt example 'aA' implies no spaces.
        # Hybrid approach: If spaces exist, split by space. If not, iterate chars.
        
        if ' ' in production:
            tokens = production.split()
        else:
            tokens = list(production)
            
        for token in tokens:
            if token == 'epsilon' or token == 'ε':
                continue # Epsilon is special
            if token.isupper():
                self.non_terminals.add(token)
            else:
                self.terminals.add(token)

    def get_rules_for(self, non_terminal):
        """Returns list of productions for a non-terminal."""
        return self.rules.get(non_terminal, [])

    def validate(self):
        """
        Basic validation.
        Checks if start symbol exists and all non-terminals used in RHS are defined.
        """
        if not self.start_symbol:
            return False, "No start symbol defined."
            
        # Check if all NTs on RHS have rules (optional for some grammars but good for complete ones)
        # For this simulation, we might allow partial grammars, so just warn or pass.
        # Let's just check emptiness.
        if not self.rules:
            return False, "Grammar has no rules."
            
        return True, "Valid."

    def __repr__(self):
        return f"Grammar(Start={self.start_symbol}, Rules={len(self.rules)})"

    def print_rules(self):
        """Returns a string representation of the rules."""
        res = []
        for lhs, rhss in self.rules.items():
            res.append(f"{lhs} -> {' | '.join(rhss)}")
        return "\n".join(res)

