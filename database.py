"""
Database module for Gutenberg Word Analyzer
Author: Myint Myat Aung
Date: December 2025

Handles all SQLite interactions: creating tables, inserting books,
retrieving stored word frequencies.
"""

import sqlite3

DB_NAME = "books.db"

def init_db():
    """Create tables if they do not exist."""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT UNIQUE,
        url TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS word_frequencies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        word TEXT,
        frequency INTEGER,
        FOREIGN KEY(book_id) REFERENCES books(id)
    )
    """)

    conn.commit()
    conn.close()


def get_book_by_title(title):
    """Return book ID if it exists in the database."""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("SELECT id FROM books WHERE title = ?", (title,))
    result = cur.fetchone()

    conn.close()
    return result


def save_book(title, url, freq_list):
    """
    Save book title + word frequencies.
    freq_list is a list of (word, frequency) pairs.
    """
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    try:
        cur.execute("INSERT INTO books(title, url) VALUES (?, ?)", (title, url))
        book_id = cur.lastrowid
    except sqlite3.IntegrityError:
        conn.close()
        return  # Book already exists

    for word, count in freq_list:
        cur.execute("""
        INSERT INTO word_frequencies(book_id, word, frequency)
        VALUES (?, ?, ?)
        """, (book_id, word, count))

    conn.commit()
    conn.close()


def get_word_frequencies(title):
    """Return the 10 words for a stored book title."""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("SELECT id FROM books WHERE title = ?", (title,))
    row = cur.fetchone()
    if not row:
        conn.close()
        return None

    book_id = row[0]

    cur.execute("""
    SELECT word, frequency
    FROM word_frequencies
    WHERE book_id = ?
    ORDER BY frequency DESC
    LIMIT 10
    """, (book_id,))

    result = cur.fetchall()
    conn.close()
    return result
