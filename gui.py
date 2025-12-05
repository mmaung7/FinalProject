"""
GUI module for the Gutenberg Word Analyzer.
Provides a Tkinter interface for searching stored titles
and fetching new books from Project Gutenberg.
"""

import tkinter as tk
from tkinter import messagebox

import database
import scraper
import text_processing


class App:

    def __init__(self, root):
        self.root = root
        root.title("Gutenberg Word Analyzer")
        root.geometry("600x600")

        # --- Search by title ---
        tk.Label(root, text="Search Title in Database:").pack()
        self.title_entry = tk.Entry(root, width=50)
        self.title_entry.pack()

        tk.Button(root, text="Search Title", command=self.search_title).pack()

        # --- Load by URL ---
        tk.Label(root, text="\nLoad Book from Gutenberg URL:").pack()
        self.url_entry = tk.Entry(root, width=50)
        self.url_entry.pack()

        tk.Button(root, text="Fetch from URL", command=self.fetch_from_url).pack()

        # --- Output area ---
        tk.Label(root, text="\nTop Ten Words:").pack()
        self.output = tk.Text(root, height=20, width=60)
        self.output.pack()

    # ---------------------------
    def search_title(self):
        """Search for a book title stored in the local database."""
        title = self.title_entry.get().strip()
        if not title:
            messagebox.showerror("Error", "Enter a title.")
            return

        freq = database.get_word_frequencies(title)
        if not freq:
            self.output.delete("1.0", tk.END)
            self.output.insert(tk.END, "Book not found in local database.\n")
            return

        self.show_results(freq, title)

    # ---------------------------
    def fetch_from_url(self):
        """Fetch book text from a Gutenberg URL and store results."""
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Enter a valid URL.")
            return

        try:
            raw = scraper.fetch_gutenberg_text(url)
        except RuntimeError:
            messagebox.showerror("Error", "Unable to fetch text from Gutenberg.")
            return

        title = scraper.extract_title(raw)
        freq = text_processing.get_top_frequencies(raw)

        database.save_book(title, url, freq)

        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, f"Stored: {title}\n\n")
        self.show_results(freq, title)

    # ---------------------------
    def show_results(self, freq_list, title=None):
        """
        Display top word frequencies in the text box.
        If a title is provided, show it above the list.
        """
        self.output.delete("1.0", tk.END)

        if title:
            self.output.insert(tk.END, f"Title: {title}\n\n")

        for i, (word, count) in enumerate(freq_list, 1):
            self.output.insert(tk.END, f"{i}. {word} – {count}\n")
