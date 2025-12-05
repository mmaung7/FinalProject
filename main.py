"""
Main launcher for Gutenberg Word Analyzer
Author: Myint Myat Aung
Date: December 2025
"""

import tkinter as tk
import database
from gui import App

if __name__ == "__main__":
    database.init_db()

    root = tk.Tk()
    app = App(root)
    root.mainloop()
