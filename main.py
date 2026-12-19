import requests
from bs4 import BeautifulSoup

import time
import random

HEADERS = {"User-Agent": "Mozilla/5.0"}
BASE_URL = "https://books.toscrape.com/catalogue/"


def fetch_soup(url, max_attempts=3):
   for attempt in range(max_attempts):
      try:
         response = requests.get(url, headers=HEADERS, timeout=10)
         response.raise_for_status()
         time.sleep(random.uniform(1, 3))
         return BeautifulSoup(response.text, "html.parser")
      except requests.RequestException as error:
         print(f"Error in {url} (attempt {attempt + 1}/{max_attempts}): {error}")
         time.sleep(2 ** attempt)
   return None


def extract_book_urls():
   book_urls = []
   for page_number in range(1, 51):   
      page_soup = fetch_soup(f"{BASE_URL}page-{page_number}.html")
      if page_soup is None:
         print(f"Page {page_number} failed")
         continue

      book_cards = page_soup.find_all("li", class_="col-xs-6 col-sm-4 col-md-3 col-lg-3")
      for card in book_cards:
         try:
            book_urls.append(BASE_URL + card.h3.a["href"])
         except (AttributeError, TypeError, KeyError) as error:
            print(f"Page {page_number} Error: {error}")
   return book_urls


def extract_book_details(book_urls):
   books_data = []
   for book_url in book_urls:
      book_soup = fetch_soup(book_url)
      if book_soup is None:
         continue

      try:
         books_data.append({
            "genre": book_soup.select_one("ul.breadcrumb li:nth-of-type(3)").text.strip(),
            "title": book_soup.select_one("ul.breadcrumb li:nth-of-type(4)").text.strip(),
            "image_url": book_soup.select_one(".item.active img")["src"],
            "price": book_soup.find("p", class_="price_color").text.strip(),
            "stock": book_soup.find("p", class_="instock availability").text.strip(),
            "description": book_soup.select_one("#product_description + p").text.strip(),
         })
      except (AttributeError, TypeError, KeyError) as error:
         print(f"Error in {book_url}: {error}")
   return books_data

