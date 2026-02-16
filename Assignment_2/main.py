"""
Main demonstration script for the Text Document Analyzer.
Demonstrates all features of the text analysis system.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.text_reader import TextReader
from src.word_counter import WordCounter
from src.statistics_report import StatisticsReport


def main():
    """Run the text analyzer demonstration."""
    print("=" * 70)
    print("TEXT DOCUMENT ANALYZER")
    print("=" * 70)
    print()
    
    # Create the analyzer components
    text_reader = TextReader()
    word_counter = WordCounter()
    report = StatisticsReport(text_reader, word_counter)
    
    # Analyze the sample text file
    sample_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_text.txt")
    print(f"Analyzing file: sample_text.txt")
    print("-" * 70)
    print()
    
    try:
        report.analyze_file(sample_file)
    except FileNotFoundError:
        print(f"Error: Could not find sample_text.txt")
        return
    
    # Display the full report
    print(report)
    print()
    
    # Demonstrate getTopNWords
    print("=" * 70)
    print("TOP 5 MOST FREQUENT WORDS")
    print("=" * 70)
    for i, (word, count) in enumerate(report.get_top_n_words(5), 1):
        print(f"  {i}. '{word}' - {count} occurrences")
    print()
    
    # Demonstrate getWordsStartingWith
    print("=" * 70)
    print("WORDS STARTING WITH 'dev'")
    print("=" * 70)
    dev_words = report.get_words_starting_with("dev")
    if dev_words:
        for word in dev_words:
            print(f"  - {word}")
    else:
        print("  No words found")
    print()
    
    print("=" * 70)
    print("WORDS STARTING WITH 'pro'")
    print("=" * 70)
    pro_words = report.get_words_starting_with("pro")
    if pro_words:
        for word in pro_words:
            print(f"  - {word}")
    else:
        print("  No words found")
    print()
    
    # Export the report
    output_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "analysis_report.txt")
    report.export_report(output_file)
    print("=" * 70)
    print(f"Report exported to: analysis_report.txt")
    print("=" * 70)


if __name__ == "__main__":
    main()
