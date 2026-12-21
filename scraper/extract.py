
BASE_URL = "https://books.toscrape.com/catalogue/"
MAX_PAGES = 50

from scraper.fetch import fetch_soup

def extract_book_urls():
   book_urls = []
   for page_number in range(1, MAX_PAGES + 1):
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
      print(f"Page {page_number} ok ({len(book_urls)} links)")
   return book_urls


def extract_book_details(book_urls):
   books_data = []
   for book_url in book_urls:
      book_soup = fetch_soup(book_url)
      if book_soup is None:
         continue

      description_tag = book_soup.select_one("#product_description + p")
      description = description_tag.text.strip() if description_tag else None
      
      try:
         books_data.append({
            "book_url": book_url,
            "genre": book_soup.select_one("ul.breadcrumb li:nth-of-type(3)").text.strip(),
            "title": book_soup.select_one("ul.breadcrumb li:nth-of-type(4)").text.strip(),
            "image_url": book_soup.select_one(".item.active img")["src"],
            "price": book_soup.find("p", class_="price_color").text.strip(),
            "stock": book_soup.find("p", class_="instock availability").text.strip(),
            "description": description,
         })
         print(f"{len(books_data)}/{len(book_urls)} books")
      except (AttributeError, TypeError, KeyError) as error:
         print(f"Error in {book_url}: {error}")
   return books_data