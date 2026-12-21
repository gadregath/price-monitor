import requests
from bs4 import BeautifulSoup

site = requests.get("https://books.toscrape.com")

site_body = BeautifulSoup(site.content, "html.parser")

book_link = site_body.find("a", title="Tipping the Velvet")

book_card = book_link.find_parent("article")
book_price = book_card.find("p", class_="price_color").get_text(strip=True)

print(book_price)