# Assignment 2 — Text Document Analyzer (Streams & File I/O)

## Objective

Implement a text document analyzer using:

- File I/O operations
- String manipulation and parsing
- Map/Dictionary operations
- Sorting and ranking
- Functional programming patterns
- Text normalization and tokenization
- Stop word filtering

## Key Components

| Class | Responsibility |
|-------|---------------|
| `TextReader` | Reads and normalizes text file content |
| `WordCounter` | Tokenizes text and counts word frequencies |
| `StatisticsReport` | Generates formatted statistics and exports reports |

## Functions Implemented

### TextReader Methods

| Method | Description |
|--------|-------------|
| `read_file(file_path)` | Reads raw content from text file |
| `normalize_text(text)` | Converts to lowercase, removes punctuation |
| `read_and_normalize(file_path)` | Combined read and normalize operation |

### WordCounter Methods

| Method | Description |
|--------|-------------|
| `tokenize(text)` | Splits text into word tokens (min 3 chars) |
| `count_frequencies(tokens)` | Counts word occurrences, excludes stop words |
| `process_text(text)` | Combined tokenize and count operation |
| `get_top_n_words(n)` | Returns N most frequent words sorted descending |
| `get_words_starting_with(prefix)` | Returns matching words sorted alphabetically |

### StatisticsReport Methods

| Method | Description |
|--------|-------------|
| `analyze_file(file_path)` | Full analysis pipeline on file |
| `analyze_text(text)` | Full analysis on raw text |
| `get_top_n_words(n)` | Delegates to WordCounter |
| `get_words_starting_with(prefix)` | Delegates to WordCounter |
| `export_report(output_file_path)` | Writes formatted report to file |

## Analytics & Operations Implemented

| Statistic | Description |
|-----------|-------------|
| Total Word Count | Sum of all word frequencies |
| Unique Word Count | Number of distinct words |
| Average Word Length | Mean character count per word |
| Longest Word | Word with most characters |
| Most Frequent Word | Word with highest occurrence count |
| Top N Words | Ranked list by frequency |
| Words by Prefix | Filtered list by starting characters |

## Text Processing Rules

- **Normalization**: Convert to lowercase
- **Punctuation**: Remove all non-alphanumeric (keep spaces)
- **Minimum Length**: Filter words < 3 characters
- **Stop Words**: Exclude 60+ common words

### Stop Words List (60+)

```
the, and, is, at, which, on, a, an, as, are, was, were, been, be, 
have, has, had, do, does, did, but, or, if, then, so, than, too, 
very, can, will, just, should, now, its, also, into, only, other, 
such, there, their, they, this, that, these, those, with, for, 
from, not, you, your, what, when, where, who, how, all
```

## Functional Constructs Used

| Operation | Python Implementation |
|-----------|----------------------|
| Filter | List comprehensions with conditions |
| Map | Dictionary transformations |
| Sort | `sorted()` with key functions |
| Aggregate | `sum()`, `max()`, `len()` |
| Group | Dictionary accumulation |

## Project Structure

```
Assignment_2/
├── src/                      # Source code package
│   ├── __init__.py           # Package initialization
│   ├── text_reader.py        # TextReader class
│   ├── word_counter.py       # WordCounter class
│   └── statistics_report.py  # StatisticsReport class
├── main.py                   # Demo script
├── sample_text.txt           # Sample text (500+ words)
├── test_analyzer.py          # Unit tests (21 tests)
├── requirements.txt          # Dependencies
└── README.md                 # This file
```

## Requirements

- Python 3.9+
- No external dependencies (uses standard library only)

## How to Run

```bash
cd Assignment_2

# Run the demo
python3 main.py

# Run tests
python3 -m unittest test_analyzer -v
```

## Sample Output

```
+==========================================================+
|              TEXT DOCUMENT ANALYSIS REPORT               |
+==========================================================+
| SUMMARY STATISTICS                                       |
+----------------------------------------------------------+
| Total Word Count                                     546 |
| Unique Word Count                                    398 |
| Average Word Length                           7.84 chars |
| Longest Word                            disproportionate |
| Most Frequent Word                          'code' (11x) |
+==========================================================+
| TOP 10 MOST FREQUENT WORDS                               |
+----------------------------------------------------------+
|  1. code                                  11 occurrences |
|  2. applications                           8 occurrences |
|  3. data                                   8 occurrences |
|  4. developers                             8 occurrences |
|  5. development                            8 occurrences |
|  6. software                               6 occurrences |
|  7. while                                  6 occurrences |
|  8. across                                 5 occurrences |
|  9. design                                 5 occurrences |
| 10. testing                                5 occurrences |
+==========================================================+

WORDS STARTING WITH 'pro'
  - process, produces, production, profiling, programming...
```

## Test Coverage

- Text normalization (lowercase, punctuation removal)
- Whitespace collapsing
- File reading and error handling
- Word tokenization and filtering
- Stop word exclusion
- Frequency counting
- Top N words sorting
- Prefix matching and alphabetical sort
- Report generation and export
- Full pipeline integration tests
