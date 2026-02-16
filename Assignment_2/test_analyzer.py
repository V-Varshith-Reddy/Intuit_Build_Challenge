"""
Unit tests for the Text Document Analyzer system.
Tests TextReader, WordCounter, and StatisticsReport classes.
"""
import unittest
import os
import sys
import tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.text_reader import TextReader
from src.word_counter import WordCounter
from src.statistics_report import StatisticsReport


class TestTextReader(unittest.TestCase):
    """Tests for the TextReader class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.reader = TextReader()
    
    def test_normalize_lowercase(self):
        """Text should be converted to lowercase."""
        result = self.reader.normalize_text("Hello WORLD Test")
        self.assertEqual(result, "hello world test")
    
    def test_normalize_remove_punctuation(self):
        """Punctuation should be removed."""
        result = self.reader.normalize_text("Hello, World! Test... it's working?")
        self.assertEqual(result, "hello world test its working")
    
    def test_normalize_preserve_numbers(self):
        """Numbers should be preserved."""
        result = self.reader.normalize_text("Test 123 numbers 456")
        self.assertEqual(result, "test 123 numbers 456")
    
    def test_normalize_whitespace(self):
        """Multiple whitespace should be collapsed."""
        result = self.reader.normalize_text("hello    world   test")
        self.assertEqual(result, "hello world test")
    
    def test_read_file(self):
        """Test reading from a file."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("Test content")
            temp_path = f.name
        
        try:
            content = self.reader.read_file(temp_path)
            self.assertEqual(content, "Test content")
        finally:
            os.unlink(temp_path)
    
    def test_read_file_not_found(self):
        """FileNotFoundError should be raised for missing files."""
        with self.assertRaises(FileNotFoundError):
            self.reader.read_file("nonexistent_file.txt")
    
    def test_read_file_no_path(self):
        """ValueError should be raised when no path provided."""
        with self.assertRaises(ValueError):
            self.reader.read_file()


class TestWordCounter(unittest.TestCase):
    """Tests for the WordCounter class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.counter = WordCounter()
    
    def test_tokenize_basic(self):
        """Text should be tokenized into words."""
        tokens = self.counter.tokenize("hello world test programming")
        self.assertEqual(len(tokens), 4)
        self.assertIn("hello", tokens)
    
    def test_tokenize_filter_short_words(self):
        """Words shorter than 3 characters should be filtered."""
        tokens = self.counter.tokenize("a an the test is it")
        # Only "the", "test" have 3+ chars
        self.assertEqual(len(tokens), 2)
        self.assertNotIn("a", tokens)
        self.assertNotIn("an", tokens)
        self.assertNotIn("is", tokens)
        self.assertNotIn("it", tokens)
    
    def test_count_frequencies(self):
        """Word frequencies should be counted correctly."""
        self.counter.tokenize("test test test hello hello world")
        frequencies = self.counter.count_frequencies()
        self.assertEqual(frequencies.get("test", 0), 3)
        self.assertEqual(frequencies.get("hello", 0), 2)
        self.assertEqual(frequencies.get("world", 0), 1)
    
    def test_stop_words_excluded(self):
        """Stop words should be excluded from frequencies."""
        self.counter.tokenize("the and development testing")
        frequencies = self.counter.count_frequencies()
        self.assertNotIn("the", frequencies)
        self.assertNotIn("and", frequencies)
        self.assertIn("development", frequencies)
        self.assertIn("testing", frequencies)
    
    def test_get_top_n_words(self):
        """Top N words should be returned in descending order."""
        text = "python python python java java code"
        self.counter.process_text(text)
        top2 = self.counter.get_top_n_words(2)
        self.assertEqual(len(top2), 2)
        self.assertEqual(top2[0][0], "python")
        self.assertEqual(top2[0][1], 3)
        self.assertEqual(top2[1][0], "java")
        self.assertEqual(top2[1][1], 2)
    
    def test_get_words_starting_with(self):
        """Words starting with prefix should be returned alphabetically."""
        text = "programming program process testing test"
        self.counter.process_text(text)
        pro_words = self.counter.get_words_starting_with("pro")
        self.assertEqual(len(pro_words), 3)
        self.assertEqual(pro_words, ["process", "program", "programming"])
    
    def test_get_words_starting_with_no_match(self):
        """Empty list should be returned when no words match prefix."""
        text = "hello world test"
        self.counter.process_text(text)
        xyz_words = self.counter.get_words_starting_with("xyz")
        self.assertEqual(xyz_words, [])


class TestStatisticsReport(unittest.TestCase):
    """Tests for the StatisticsReport class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.report = StatisticsReport()
    
    def test_analyze_text(self):
        """Statistics should be calculated correctly from text."""
        text = "development development development testing testing code programming"
        self.report.analyze_text(text)
        
        self.assertEqual(self.report.total_word_count, 7)
        self.assertEqual(self.report.unique_word_count, 4)
        self.assertEqual(self.report.most_frequent_word, ("development", 3))
    
    def test_longest_word(self):
        """Longest word should be identified correctly."""
        text = "code software infrastructure"
        self.report.analyze_text(text)
        self.assertEqual(self.report.longest_word, "infrastructure")
    
    def test_average_word_length(self):
        """Average word length should be calculated correctly."""
        text = "code test word"  # 4 + 4 + 4 = 12 chars, 3 words
        self.report.analyze_text(text)
        self.assertEqual(self.report.average_word_length, 4.0)
    
    def test_export_report(self):
        """Report should be exported to file."""
        text = "testing testing development"
        self.report.analyze_text(text)
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            temp_path = f.name
        
        try:
            self.report.export_report(temp_path)
            with open(temp_path, 'r') as f:
                content = f.read()
            self.assertIn("ANALYSIS REPORT", content)
            self.assertIn("Total Word Count", content)
        finally:
            os.unlink(temp_path)
    
    def test_get_top_n_words(self):
        """get_top_n_words should delegate to WordCounter."""
        text = "python python java code"
        self.report.analyze_text(text)
        top2 = self.report.get_top_n_words(2)
        self.assertEqual(len(top2), 2)
        self.assertEqual(top2[0][0], "python")
    
    def test_get_words_starting_with(self):
        """get_words_starting_with should delegate to WordCounter."""
        text = "programming program test"
        self.report.analyze_text(text)
        pro_words = self.report.get_words_starting_with("pro")
        self.assertIn("programming", pro_words)
        self.assertIn("program", pro_words)


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete analysis pipeline."""
    
    def test_full_pipeline(self):
        """Test the complete analysis pipeline with a sample file."""
        # Create a temporary test file
        test_content = """
        Python is a popular programming language used for development.
        Development with Python is efficient and productive.
        Programming in Python promotes clean code practices.
        """
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(test_content)
            temp_path = f.name
        
        try:
            report = StatisticsReport()
            report.analyze_file(temp_path)
            
            # Verify statistics are calculated
            self.assertGreater(report.total_word_count, 0)
            self.assertGreater(report.unique_word_count, 0)
            self.assertGreater(report.average_word_length, 0)
            self.assertNotEqual(report.longest_word, "")
            self.assertNotEqual(report.most_frequent_word[0], "")
        finally:
            os.unlink(temp_path)


if __name__ == "__main__":
    unittest.main()
