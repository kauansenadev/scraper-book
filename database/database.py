import sqlite3

from config import DB_NAME

DB_NAME = "library.db"

def create_table():
  with sqlite3.connect(DB_NAME) as connection:
    connection.execute("""
       CREATE TABLE IF NOT EXISTS books (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          book_url TEXT UNIQUE NOT NULL, 
          title TEXT NOT NULL,
          genre TEXT NOT NULL,
          rate TEXT NOT NULL,
          image_url TEXT,         
          price TEXT NOT NULL,      
          stock TEXT,     
          description TEXT
      )
   """)


def save_books(books_data):
  with sqlite3.connect(DB_NAME) as connection:
    cursor = connection.executemany("""
       INSERT OR IGNORE INTO books (books_url, title, genre, image_url, price, stock, description)
       VALUES (:book_url, :title, :genre, :image_url, :price, :stock, :description)
    """, books_data)
  print(f"{cursor.rowcount} new books saved")

