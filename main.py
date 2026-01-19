"""
Fetch Unique Words from File Script

This script reads a text file and extracts unique words.
It handles errors gracefully and provides example usage.

Usage:
    python main.py <file_name>
"""

import re
from typing import List, Set

def extract_unique_words(file_path: str) -> List[str]:
    """
    Extracts unique words from a given text file.

    Args:
        file_path (str): Path to the text file.

    Returns:
        List[str]: A list of unique words.
    """

    try:
        with open(file_path, 'r') as file:
            # Read the entire file into a string
            text = file.read()
            
            # Convert the text to lowercase and split it into words
            words = re.findall(r'\b\w+\b', text.lower())
            
            # Use a set to store unique words and convert back to list
            unique_words: Set[str] = set(words)
            return list(unique_words)

    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return []
    
    except Exception as e:
        print(f"An error occurred: {e}")
        return []


def main():
    """
    Main function with example usage.
    """

    # Example usage
    file_name = "example.txt"
    unique_words = extract_unique_words(file_name)
    if unique_words:
        print("Unique words:")
        for word in unique_words:
            print(word)


if __name__ == "__main__":
    main()