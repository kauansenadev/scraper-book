import random
import time

import requests
from bs4 import BeautifulSoup

from config import HEADERS

import random
import time

import requests
from bs4 import BeautifulSoup

from config import HEADERS


def fetch_soup(url, max_attempts=3):
   for attempt in range(max_attempts):
      try:
         response = requests.get(url, headers=HEADERS, timeout=10)
         response.raise_for_status()
         time.sleep(random.uniform(0.2, 0.5))
         return BeautifulSoup(response.text, "html.parser")
      except requests.RequestException as error:
         print(f"Error in {url} (attempt {attempt + 1}/{max_attempts}): {error}")
         time.sleep(2 ** attempt)
   return None