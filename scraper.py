"""
Scraper module for the Gutenberg Word Analyzer.
Fetches raw text from Project Gutenberg and extracts book titles.
SSL verification is disabled for environments that cannot validate certificates.
"""

import urllib.request
import ssl

# Disable SSL certificate verification
ssl._create_default_https_context = ssl._create_unverified_context


def fetch_gutenberg_text(url):
    """
    Fetches plaintext content from a Project Gutenberg .txt URL.

    Args:
        url (str): Direct URL to a Gutenberg plaintext file.

    Returns:
        str: Raw text of the book.

    Raises:
        RuntimeError: If the URL cannot be accessed.
    """
    try:
        req = urllib.request.Request(url)

        response = urllib.request.urlopen(req, timeout=20)
        raw = response.read().decode("utf-8", errors="ignore")
        return raw

    except Exception as e:
        print("DEBUG FETCH ERROR:", e)
        raise RuntimeError("Unable to fetch text from Gutenberg.")


def extract_title(raw_text):
    """
    Extracts the title from the Gutenberg header.

    Args:
        raw_text (str): Full downloaded text.

    Returns:
        str: The title if found, otherwise "Unknown Title".
    """
    for line in raw_text.splitlines():
        if line.lower().startswith("title:"):
            return line.split(":", 1)[1].strip()

    return "Unknown Title"
