**README**
==========

**Fetch Unique Words from File**
-----------------------------

A Python project to extract unique words from a text file.

**Features:**

* Extracts unique words from a text file
* Removes punctuation and converts to lowercase
* Handles duplicate words

**Installation:**

To install the required dependencies, run:

```bash
pip install -r requirements.txt
```

**Usage Examples:**
-------------------

### Command Line Usage

```bash
python fetch_unique_words.py input_file.txt output_file.txt
```

### Python Code Usage

```python
import fetch_unique_words

words = fetch_unique_words.extract_unique_words('input_file.txt')
print(words)
```

**Code Explanation:**

The project consists of a single Python script (`fetch_unique_words.py`) that uses the `collections` module to extract unique words from a text file. The code is well-structured and follows best practices for readability.

**Code File Structure:**

* `fetch_unique_words.py`: The main script that performs the word extraction.
* `requirements.txt`: A list of dependencies required to run the project.

**License:**
----------

This project is licensed under the MIT License. See LICENSE file for details.