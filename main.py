import requests
from bs4 import BeautifulSoup

KEYWORDS = ['машинное', 'программирование', 'llm']

URL = 'https://habr.com/ru/all/'
BASE_URL = 'https://habr.com'

headers = {
    'User-Agent': 'Mozilla/5.0'
}

response = requests.get(URL, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, 'html.parser')

articles = soup.find_all('article')

for article in articles:

    title_tag = article.select_one('h2 a, .tm-title__link')
    if not title_tag:
        continue

    title = title_tag.get_text(strip=True)
    link = BASE_URL + title_tag['href']

    time_tag = article.find('time')
    date = time_tag['datetime'] if time_tag else ''

    text = article.get_text(" ", strip=True).lower()

    if any(word.lower() in text for word in KEYWORDS):
        print(f'{date} – {title} – {link}')