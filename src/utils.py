# src/utils.py

def format_parsing_steps(steps):
    """
    Helper to format a list of parsing steps into a readable string table.
    Can be used by the CLI.
    """
    output = "Parsing Steps:\n"
    output += "-" * 20 + "\n"
    for step in steps:
        output += f"{step}\n"
    output += "-" * 20
    return output
