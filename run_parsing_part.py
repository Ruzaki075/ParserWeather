from parsing.github_parser import GitHubTrendingParser
import pandas as pd
import os

parser = GitHubTrendingParser()
data = parser.parse()

os.makedirs("parsing/data", exist_ok=True)

df = pd.DataFrame(data)
df.to_csv("parsing/data/github_trending.csv", index=False, encoding="utf-8-sig")
print("Парсинг выполнен.")
