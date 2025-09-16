import requests 
import pandas as pd
from bs4 import BeautifulSoup


URL = "https://owalalife.com/products/freesip?Color=Very%2C+Very+Dark&Material=Stainless+Steel&Size=40oz&selectionType=local"

headers = {"User-Agent": 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Safari/605.1.15'}

page = requests.get(URL, headers=headers)

soup = BeautifulSoup(page.content, 'html.parser')

all_text = soup.get_text()
