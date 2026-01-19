# tests/manual_test.py
import sys
import os

# Add src to path
# Add project root to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.grammar import Grammar
from src.top_down_parser import TopDownParser
from src.bottom_up_parser import BottomUpParser
from src.utils import format_parsing_steps

def run_test():
    print("--- Running Manual Tests ---")
    
    # 1. Define Grammar
    # S -> 0 S 1 | 2
    rules = "S -> 0 S 1 | 2"
    grammar = Grammar(rules)
    print(f"Grammar:\n{grammar.print_rules()}")
    
    input_str = "021"
    
    # 2. Test Top Down
    print(f"\nTesting Top-Down Parser with '{input_str}'...")
    td_parser = TopDownParser(grammar)
    res_td = td_parser.parse(input_str)
    print(format_parsing_steps(td_parser.get_steps()))
    print(f"Top-Down Result: {res_td}")
    
    # 3. Test Bottom Up
    print(f"\nTesting Bottom-Up Parser with '{input_str}'...")
    bu_parser = BottomUpParser(grammar)
    res_bu = bu_parser.parse(input_str)
    print(format_parsing_steps(bu_parser.get_steps()))
    print(f"Bottom-Up Result: {res_bu}")

if __name__ == "__main__":
    run_test()
