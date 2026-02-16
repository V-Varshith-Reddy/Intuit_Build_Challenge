"""Source package for the Text Document Analyzer."""
from .text_reader import TextReader
from .word_counter import WordCounter
from .statistics_report import StatisticsReport

__all__ = ['TextReader', 'WordCounter', 'StatisticsReport']
