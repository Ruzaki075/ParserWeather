import requests
from bs4 import BeautifulSoup
from datetime import datetime

class GitHubTrendingParser:

    URL = "https://github.com/trending"

    def parse(self):
        r = requests.get(self.URL, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(r.text, "lxml")

        repos = []
        cards = soup.select("article.Box-row")

        for card in cards:
            name = card.h2.text.strip().replace('\n', '').replace(' ', '')
            desc_tag = card.p
            desc = desc_tag.text.strip() if desc_tag else ""

            lang_tag = card.select_one('[itemprop="programmingLanguage"]')
            lang = lang_tag.text.strip() if lang_tag else "—"

            stars = card.select_one('a[href$="/stargazers"]').text.strip()

            repos.append({
                'repository': name,
                'description': desc,
                'language': lang,
                'stars_today': stars,
                'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })

        return repos
