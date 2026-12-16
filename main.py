import requests
from bs4 import BeautifulSoup

link = "https://books.toscrape.com/"
requisition = requests.get(link)
print(requisition)
print(requisition.text)