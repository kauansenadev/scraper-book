import requests
from bs4 import BeautifulSoup

import time
import random

headers = {"User-Agent": "Mozilla/5.0"}
BASE_URL = "https://books.toscrape.com/catalogue/"

def extract_URL():
   all_books_URL = []
   for page_num in range(1, 51):
      try:
         response = requests.get(f"{BASE_URL}page-{page_num}.html", headers=headers, timeout=10)
         response.raise_for_status()
         soup = BeautifulSoup(response.text, "html.parser")
         books = soup.find_all("li", class_="col-xs-6 col-sm-4 col-md-3 col-lg-3")
         for book in books:
            all_books_URL.append(BASE_URL + book.h3.a["href"])
      except requests.RequestException as page_error:
         print(f"Page:{page_num} Error: {page_error}")
         continue
      finally:
         time.sleep(random.uniform(1, 3))
   return all_books_URL

 
def extract_books(URLs):
   all_books = []
   for URLbook in URLs:   
      try:
         inside_response = requests.get(URLbook, headers=headers, timeout=10)
         inside_response.raise_for_status()
         inside_soup = BeautifulSoup(inside_response.text, "html.parser")

         all_books.append({
            "genre": inside_soup.select_one("ul.breadcrumb li:nth-of-type(3)").text.strip(),
            "title": inside_soup.select_one("ul.breadcrumb li:nth-of-type(4)").text.strip(),
            "URLimage": inside_soup.select_one(".item.active img")["src"],
            "price": inside_soup.find("p", class_="price_color").text.strip(),
            "stock": inside_soup.find("p", class_="instock availability").text.strip(),
            "description": inside_soup.select_one("#product_description + p").text.strip(),
         })
      except (AttributeError, TypeError, KeyError, requests.RequestException) as book_error:
         print(f"Error in {URLbook}: {book_error}")
         continue
      finally:
         time.sleep(random.uniform(1, 3))
   return all_books



    

    


    







  



  

