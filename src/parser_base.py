# src/parser_base.py
from abc import ABC, abstractmethod

class Parser(ABC):
    """
    Abstract Base Class for Parsers.
    Ensures a consistent interface for both Top-Down and Bottom-Up parsers.
    """
    def __init__(self, grammar):
        self.grammar = grammar
        self.steps = []  # Log parsing steps here for retrieval (web/CLI friendly)

    @abstractmethod
    def parse(self, input_string):
        """
        Abstract method to parse an input string.
        Should return True/False or a Parse Tree.
        """
        pass

    def get_steps(self):
        """
        Return the list of steps taken during parsing.
        Useful for visualization in CLI or Web UI.
        """
        return self.steps
