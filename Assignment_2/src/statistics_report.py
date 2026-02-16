"""
StatisticsReport module for generating formatted text statistics.
"""
from typing import List, Dict, Optional
from .text_reader import TextReader
from .word_counter import WordCounter


class StatisticsReport:
    """
    Generates comprehensive word statistics from text.
    
    Statistics include:
    - Total word count
    - Unique word count  
    - Average word length
    - Longest word
    - Most frequent word
    """
    
    def __init__(self, text_reader: TextReader = None, word_counter: WordCounter = None):
        """
        Initialize the StatisticsReport.
        
        Args:
            text_reader: TextReader instance (creates new one if not provided)
            word_counter: WordCounter instance (creates new one if not provided)
        """
        self.text_reader = text_reader or TextReader()
        self.word_counter = word_counter or WordCounter()
        
        # Statistics
        self.total_word_count = 0
        self.unique_word_count = 0
        self.average_word_length = 0.0
        self.longest_word = ""
        self.most_frequent_word = ("", 0)
        self.normalized_text = ""
    
    def analyze_file(self, file_path: str) -> None:
        """
        Analyze a text file and calculate all statistics.
        
        Args:
            file_path: Path to the text file to analyze
        """
        # Read and normalize the text
        self.normalized_text = self.text_reader.read_and_normalize(file_path)
        
        # Process the text
        self.word_counter.process_text(self.normalized_text)
        
        # Calculate statistics
        self._calculate_statistics()
    
    def analyze_text(self, text: str) -> None:
        """
        Analyze text directly and calculate all statistics.
        
        Args:
            text: The text to analyze
        """
        # Normalize the text
        self.normalized_text = self.text_reader.normalize_text(text)
        
        # Process the text
        self.word_counter.process_text(self.normalized_text)
        
        # Calculate statistics
        self._calculate_statistics()
    
    def _calculate_statistics(self) -> None:
        """Calculate all statistics from processed text."""
        frequencies = self.word_counter.word_frequencies
        
        # Total word count (sum of all frequencies)
        self.total_word_count = sum(frequencies.values())
        
        # Unique word count
        self.unique_word_count = len(frequencies)
        
        # Average word length
        if self.total_word_count > 0:
            total_chars = sum(len(word) * count for word, count in frequencies.items())
            self.average_word_length = round(total_chars / self.total_word_count, 2)
        else:
            self.average_word_length = 0.0
        
        # Longest word
        if frequencies:
            self.longest_word = max(frequencies.keys(), key=len)
        else:
            self.longest_word = ""
        
        # Most frequent word
        if frequencies:
            top_words = self.word_counter.get_top_n_words(1)
            if top_words:
                self.most_frequent_word = top_words[0]
        else:
            self.most_frequent_word = ("", 0)
    
    def get_top_n_words(self, n: int) -> List[tuple]:
        """
        Get the n most frequent words sorted by count descending.
        
        Args:
            n: Number of top words to return
        
        Returns:
            List of (word, count) tuples sorted by count descending
        """
        return self.word_counter.get_top_n_words(n)
    
    def get_words_starting_with(self, prefix: str) -> List[str]:
        """
        Get words starting with a given prefix, sorted alphabetically.
        
        Args:
            prefix: The prefix to match
        
        Returns:
            List of matching words sorted alphabetically
        """
        return self.word_counter.get_words_starting_with(prefix)
    
    def export_report(self, output_file_path: str) -> None:
        """
        Write all statistics to a formatted text file.
        
        Args:
            output_file_path: Path to the output file
        """
        report = self._generate_report_text()
        
        with open(output_file_path, 'w', encoding='utf-8') as f:
            f.write(report)
    
    def _generate_report_text(self) -> str:
        """
        Generate a formatted tabular report as a string.
        
        Returns:
            Formatted report text
        """
        width = 60
        
        lines = [
            "+" + "=" * (width - 2) + "+",
            "|" + "TEXT DOCUMENT ANALYSIS REPORT".center(width - 2) + "|",
            "+" + "=" * (width - 2) + "+",
            "|" + " SUMMARY STATISTICS".ljust(width - 2) + "|",
            "+" + "-" * (width - 2) + "+",
            self._format_row("Total Word Count", f"{self.total_word_count:,}", width),
            self._format_row("Unique Word Count", f"{self.unique_word_count:,}", width),
            self._format_row("Average Word Length", f"{self.average_word_length:.2f} chars", width),
            self._format_row("Longest Word", self.longest_word, width),
            self._format_row("Most Frequent Word", f"'{self.most_frequent_word[0]}' ({self.most_frequent_word[1]}x)", width),
            "+" + "=" * (width - 2) + "+",
            "|" + " TOP 10 MOST FREQUENT WORDS".ljust(width - 2) + "|",
            "+" + "-" * (width - 2) + "+",
        ]
        
        for i, (word, count) in enumerate(self.get_top_n_words(10), 1):
            lines.append(self._format_row(f"{i:>2}. {word}", f"{count} occurrences", width))
        
        lines.extend([
            "+" + "=" * (width - 2) + "+",
        ])
        
        return "\n".join(lines)
    
    def _format_row(self, label: str, value: str, width: int) -> str:
        """Format a single row with label and value."""
        inner_width = width - 4  # Account for "| " and " |"
        value_width = 20
        label_width = inner_width - value_width
        return f"| {label:<{label_width}}{value:>{value_width}} |"
    
    def __str__(self) -> str:
        """Return the formatted report as a string."""
        return self._generate_report_text()

