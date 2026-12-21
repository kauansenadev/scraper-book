from database.database import create_table, save_books
from scraper.extract import extract_book_urls, extract_book_details

def main():
  create_table()

  book_urls = extract_book_urls()
  print(f"{len(book_urls)} links found")

  books_data = extract_book_details(book_urls)
  print(f"{len(books_data)} books extracted")

  save_books(books_data)

if __name__ == "__main__":
  main()