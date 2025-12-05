"""
Text processing module for cleaning book text and extracting word frequencies.

The cleaning process:
- Lowercases all text
- Removes punctuation and hyphens
- Normalizes whitespace
- Splits text by spaces
- Filters out stopwords such as articles, pronouns, prepositions,
  conjunctions, auxiliary verbs, and other commonly used low-meaning words.
"""

import re
from collections import Counter

# ---------------------------------------------------
# STOPWORDS — words excluded from frequency analysis
# ---------------------------------------------------

STOPWORDS = {
    # Articles
    "the", "a", "an",

    # Pronouns
    "i", "you", "he", "she", "it", "we", "they",
    "me", "him", "her", "them", "us",
    "my", "your", "our", "their",
    "mine", "yours", "ours", "theirs",
    "his", "hers",

    # Prepositions
    "in", "on", "at", "by", "to", "from", "for",
    "with", "about", "over", "under", "between",
    "through", "into", "across", "against",
    "upon", "within", "beyond", "without",
    "of", "up",

    # Conjunctions
    "and", "or", "but", "nor", "yet", "so",
    "if", "when", "while", "though", "because",

    # Auxiliary verbs
    "is", "am", "are", "was", "were",
    "be", "been", "being",
    "do", "does", "did", "doing",
    "have", "has", "had", "having",

    # Determiners
    "all", "every", "each",

    # Other commonly filtered words
    "as", "that", "this", "those", "these",
    "there", "here", "then", "than", "not", "no",

    # OCR / Gutenberg artifacts
    "t", "s", "ll", "re", "ve", "d"
}


# ---------------------------------------------------
# CLEANING FUNCTION
# ---------------------------------------------------

def clean_text(original_text):
    """
    Cleans and tokenizes text.

    Steps:
    - Convert to lowercase
    - Replace hyphens with spaces
    - Remove non-alphabetic characters
    - Normalize whitespace
    - Split into words
    - Remove stopwords and single-character tokens

    Returns:
        list[str]: A list of cleaned meaningful words.
    """
    text = original_text.lower()
    text = text.replace("-", " ")
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    words = text.split()

    cleaned = []
    for w in words:
        if len(w) < 2:
            continue
        if w in STOPWORDS:
            continue
        cleaned.append(w)

    return cleaned


# ---------------------------------------------------
# FREQUENCY FUNCTION
# ---------------------------------------------------

def get_top_frequencies(text, n=10):
    """
    Returns the top `n` most frequent words from cleaned text.

    Args:
        text (str): Raw book text.
        n (int): Number of top words to return.

    Returns:
        list[tuple[str, int]]: Word-frequency pairs sorted by frequency.
    """
    words = clean_text(text)
    return Counter(words).most_common(n)
