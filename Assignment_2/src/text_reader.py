"""
TextReader module for reading and normalizing text files.
"""
import re
from typing import Optional


class TextReader:
    """
    Reads and normalizes text file content.
    
    Normalization includes:
    - Converting to lowercase
    - Removing punctuation (keeping only alphanumeric and spaces)
    """
    
    def __init__(self, file_path: Optional[str] = None):
        """
        Initialize the TextReader.
        
        Args:
            file_path: Optional path to the text file to read
        """
        self.file_path = file_path
        self.raw_content = ""
        self.normalized_content = ""
    
    def read_file(self, file_path: Optional[str] = None) -> str:
        """
        Read the content of a text file.
        
        Args:
            file_path: Path to the file (optional if set in constructor)
        
        Returns:
            The raw content of the file
        
        Raises:
            FileNotFoundError: If the file does not exist
            ValueError: If no file path is provided
        """
        path = file_path or self.file_path
        if not path:
            raise ValueError("No file path provided")
        
        with open(path, 'r', encoding='utf-8') as f:
            self.raw_content = f.read()
        
        return self.raw_content
    
    def normalize_text(self, text: Optional[str] = None) -> str:
        """
        Normalize text by converting to lowercase and removing punctuation.
        
        Args:
            text: Text to normalize (uses raw_content if not provided)
        
        Returns:
            Normalized text with only alphanumeric characters and spaces
        """
        content = text if text is not None else self.raw_content
        
        # Convert to lowercase
        content = content.lower()
        
        # Remove punctuation (keep only alphanumeric and spaces)
        content = re.sub(r'[^a-z0-9\s]', '', content)
        
        # Normalize whitespace (collapse multiple spaces into one)
        content = re.sub(r'\s+', ' ', content).strip()
        
        self.normalized_content = content
        return content
    
    def read_and_normalize(self, file_path: Optional[str] = None) -> str:
        """
        Read a file and normalize its content in one step.
        
        Args:
            file_path: Path to the file (optional if set in constructor)
        
        Returns:
            Normalized text content
        """
        self.read_file(file_path)
        return self.normalize_text()
