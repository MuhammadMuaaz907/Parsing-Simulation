# main.py
import utils.http_session
import utils.transport
import utils.session
import sys
import os

# Ensure src can be imported
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.grammar import Grammar
from src.top_down_parser import TopDownParser
from src.bottom_up_parser import BottomUpParser
from src.utils import format_parsing_steps

def get_grammar_input():
    print("\n--- Grammar Configuration ---")
    print("Enter grammar rules (one per line).")
    print("Format: S -> a A | b")
    print("Use 'epsilon' for empty productions.")
    print("Press Enter on an empty line to finish.")
    print("Press Enter immediately to use the DEFAULT Grammar.")
    
    rules = []
    print("Rules:")
    while True:
        try:
            line = input("> ").strip()
            if not line:
                break
            rules.append(line)
        except EOFError:
            break
            
    if not rules:
        # Default Grammar (Palindromes over {0, 1})
        print("Using Default Grammar:")
        default_rules = "S -> 0 S 0 | 1 S 1 | 2"
        print(default_rules)
        return Grammar(default_rules)
    
    return Grammar("\n".join(rules))

def main():
    """
    CLI Entry Point.
    """
    print("=============================================")
    print("   Top-Down & Bottom-Up Parsing Simulation   ")
    print("=============================================")
    
    grammar = get_grammar_input()
    
    if not grammar.validate()[0]:
        print(f"Error: Invalid Grammar - {grammar.validate()[1]}")
        return

    while True:
        print("\n------------------------------------------")
        print(f"Current Grammar Start Symbol: {grammar.start_symbol}")
        print("1. Top-Down Parsing (Recursive Descent)")
        print("2. Bottom-Up Parsing (Shift-Reduce)")
        print("3. Change Grammar")
        print("4. Exit")
        
        choice = input("Select Option (1-4): ").strip()
        
        if choice == '1':
            input_str = input("Enter string to parse: ").strip()
            parser = TopDownParser(grammar)
            result = parser.parse(input_str)
            print("\n" + format_parsing_steps(parser.get_steps()))
            print(f"\nResult: {'ACCEPTED' if result else 'REJECTED'}")
                
        elif choice == '2':
            input_str = input("Enter string to parse: ").strip()
            parser = BottomUpParser(grammar)
            result = parser.parse(input_str)
            print("\n" + format_parsing_steps(parser.get_steps()))
            print(f"\nResult: {'ACCEPTED' if result else 'REJECTED'}")
        
        elif choice == '3':
            grammar = get_grammar_input()
            
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
