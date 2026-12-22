import requests
from bs4 import BeautifulSoup
import json
from decimal import Decimal
import time
import plyer

try:
    with open("prices.json", "r") as prices:
        lowest_book_price = Decimal(json.load(prices))
except FileNotFoundError:
    lowest_book_price = None

while True:    
    site = requests.get("https://books.toscrape.com")
    site_body = BeautifulSoup(site.content, "html.parser")
    book_link = site_body.find("a", title="Tipping the Velvet")
    book_card = book_link.find_parent("article")
    actual_book_price = Decimal(book_card.find("p", class_="price_color").get_text(strip=True).removeprefix('£'))

    if lowest_book_price is None or actual_book_price < lowest_book_price:
        with open("prices.json", "w") as prices:
            json.dump(str(actual_book_price), prices)
            lowest_book_price = actual_book_price
            plyer.notification.notify(
                title="Tipping the Velvet",
                message="The book price has decreased!"
            )
                
    time.sleep(60)
