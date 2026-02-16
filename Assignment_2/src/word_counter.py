"""
WordCounter module for tokenizing text and counting word frequencies.
"""
from typing import Dict, List, Set


class WordCounter:
    """
    Tokenizes text and counts word frequencies.
    
    Features:
    - Tokenizes text into individual words
    - Ignores words with fewer than 3 characters
    - Excludes common stop words
    """
    
    # List of 20+ common stop words to exclude
    STOP_WORDS: Set[str] = {
        'the', 'and', 'is', 'at', 'which', 'on', 'a', 'an', 'as', 'are',
        'was', 'were', 'been', 'be', 'have', 'has', 'had', 'do', 'does', 'did',
        'but', 'or', 'if', 'then', 'so', 'than', 'too', 'very', 'can', 'will',
        'just', 'should', 'now', 'its', 'also', 'into', 'only', 'other', 'such',
        'there', 'their', 'they', 'this', 'that', 'these', 'those', 'with', 'for',
        'from', 'not', 'you', 'your', 'what', 'when', 'where', 'who', 'how', 'all'
    }
    
    # Minimum word length to include
    MIN_WORD_LENGTH = 3
    
    def __init__(self, stop_words: Set[str] = None):
        """
        Initialize the WordCounter.
        
        Args:
            stop_words: Optional custom set of stop words (uses default if not provided)
        """
        self.stop_words = stop_words if stop_words is not None else self.STOP_WORDS
        self.word_frequencies: Dict[str, int] = {}
        self.tokens: List[str] = []
    
    def tokenize(self, text: str) -> List[str]:
        """
        Tokenize text into individual words.
        
        Args:
            text: Normalized text to tokenize
        
        Returns:
            List of word tokens
        """
        # Split on whitespace
        words = text.split()
        
        # Filter out short words
        self.tokens = [word for word in words if len(word) >= self.MIN_WORD_LENGTH]
        
        return self.tokens
    
    def count_frequencies(self, tokens: List[str] = None) -> Dict[str, int]:
        """
        Count the frequency of each unique word, excluding stop words.
        
        Args:
            tokens: List of word tokens (uses self.tokens if not provided)
        
        Returns:
            Dictionary mapping words to their frequency counts
        """
        token_list = tokens if tokens is not None else self.tokens
        
        self.word_frequencies = {}
        for word in token_list:
            # Skip stop words
            if word in self.stop_words:
                continue
            
            self.word_frequencies[word] = self.word_frequencies.get(word, 0) + 1
        
        return self.word_frequencies
    
    def process_text(self, text: str) -> Dict[str, int]:
        """
        Tokenize and count word frequencies in one step.
        
        Args:
            text: Normalized text to process
        
        Returns:
            Dictionary mapping words to their frequency counts
        """
        self.tokenize(text)
        return self.count_frequencies()
    
    def get_top_n_words(self, n: int) -> List[tuple]:
        """
        Get the n most frequent words sorted by count descending.
        
        Args:
            n: Number of top words to return
        
        Returns:
            List of (word, count) tuples sorted by count descending
        """
        sorted_words = sorted(
            self.word_frequencies.items(),
            key=lambda x: (-x[1], x[0])  # Sort by count descending, then alphabetically
        )
        return sorted_words[:n]
    
    def get_words_starting_with(self, prefix: str) -> List[str]:
        """
        Get words starting with a given prefix, sorted alphabetically.
        
        Args:
            prefix: The prefix to match
        
        Returns:
            List of matching words sorted alphabetically
        """
        prefix_lower = prefix.lower()
        matching_words = [
            word for word in self.word_frequencies.keys()
            if word.startswith(prefix_lower)
        ]
        return sorted(matching_words)
    
    def get_total_word_count(self) -> int:
        """Get the total number of words (excluding stop words and short words)."""
        return sum(self.word_frequencies.values())
    
    def get_unique_word_count(self) -> int:
        """Get the number of unique words."""
        return len(self.word_frequencies)
    
    def get_all_tokens_count(self) -> int:
        """Get the total number of tokens (including stop words, excluding short words)."""
        return len(self.tokens)
