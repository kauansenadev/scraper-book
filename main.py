import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0"}

for x in range(1, 51):
  response = requests.get(f"https://books.toscrape.com/catalogue/page-{x}.html", headers=headers)
  soup = BeautifulSoup(response.text, "html.parser")
  books = soup.find_all("li", class_="col-xs-6 col-sm-4 col-md-3 col-lg-3")

  for book in books:
    URLbook = book.h3.a["href"]
    inside_response = requests.get(f"https://books.toscrape.com/catalogue/{URLbook}", headers=headers)
    inside_soup = BeautifulSoup(inside_response.text, "html.parser")
    inside_books = inside_soup.find_all("div", class_="page_inner")
    
    genre = inside_soup.select_one("ul.breadcrumb li:nth-of-type(3)")
    title = inside_soup.select_one("ul.breadcrumb li:nth-of-type(4)")
    URLimage = inside_soup.select_one(".item.active img")
    price = inside_soup.find("p", class_="price_color")
    stock = inside_soup.find("p", class_="instock availability")
    description = inside_soup.select_one("#product_description + p")

    


    







  



  

