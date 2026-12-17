import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get("https://books.toscrape.com", headers=headers)

print(response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

for book in books:
  URLbook = book.find("a", class_="href")
  URLimage = book.find("a", class_="thumbnail")
  rate = book.find("p", class_="star-rating")
  title = book.find("a", class_="title")
  price = book.find("p", class_="price_color")
  stock = book.find("p", class_="in stockavailability")
  #genre = book.find("span")
  #description = book.find("span") 
  print(book.text)
  


  

  


