# Web Scraping

import requests
from bs4 import BeautifulSoup
import json

url = "http://quotes.toscrape.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes_data = []

quotes = soup.find_all("div", class_="quote")

for quote in quotes:
    text = quote.find("span", class_="text").text
    author = quote.find("small", class_="author").text

    quotes_data.append({
        "quote": text,
        "author": author
    })

print("Quotes by Albert Einstein:\n")

for q in quotes_data:
    if q["author"] == "Albert Einstein":
        print(q["quote"])

with open("quotes.json", "w") as file:
    json.dump(quotes_data, file, indent=4)

print("\nTotal Quotes Scraped:", len(quotes_data))
