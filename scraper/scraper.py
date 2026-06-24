import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

from scraper.artists import ARTISTS


def scrape_artist(wiki_name, country):

    url = f"https://en.wikipedia.org/wiki/{wiki_name}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Gagal: {wiki_name}")
        return None

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("span", class_="mw-page-title-main")

    if not title:
        return None

    name = title.text

    birth_date = None

    infobox = soup.find("table", class_="infobox")

    if infobox:

        for row in infobox.find_all("tr"):

            header = row.find("th")

            if header and "Born" in header.text:

                text = row.find("td").get_text(" ", strip=True)

                match = re.search(
                    r"\d{4}-\d{2}-\d{2}",
                    text
                )

                if match:
                    birth_date = match.group()

                break

    return {
        "name": name,
        "birth_date": birth_date,
        "country": country
    }


results = []

for country, artist_list in ARTISTS.items():

    for artist in artist_list:

        print(f"Scraping {artist}...")

        data = scrape_artist(
            artist,
            country
        )

        if data:
            results.append(data)


df = pd.DataFrame(results)

df.to_csv(
    "artists.csv",
    index=False
)

print("\nSelesai!")
print(f"Total artis: {len(results)}")