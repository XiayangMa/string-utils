# string-utils

A small collection of Python string utility functions.

## Functions

- `reverse(s)` — reverse a string
- `is_palindrome(s)` — check if a string reads the same forwards and backwards
- `word_count(s)` — count the number of words in a string
- `truncate(s, max_len)` — truncate a string to a maximum length

## Usage

```python
from utils import reverse, is_palindrome, word_count, truncate

reverse("hello")          # "olleh"
is_palindrome("racecar")  # True
word_count("hello world") # 2
truncate("hello world", 7) # "hello w"
```

## Running Tests

```bash
python -m pytest test_utils.py -v
```
