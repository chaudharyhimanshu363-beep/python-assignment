import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Target URL
# url = 'https://english.onlinekhabar.com/'
url = 'https://www.thehimalayantimes.com/'

# Fetch the page
response = requests.get(url)
soup = BeautifulSoup(response.text, features='html.parser')


editor_pick_section = soup.select_one(
    'div.sidebar-widget.editorPick'
)
news_items = editor_pick_section.find_all(
    'div',
    class_='latest_style_2_item'
)

editor_picks = []
 
for item in news_items:
    title_tag = item.find('h3', class_='alith_post_title').find('a')
# text inside a and strip removes extra space , value inside href 
    editor_picks.append({
        "title": title_tag.text.strip(),
        "url": title_tag['href']
    })

# print(editor_picks)
import json

with open("second.jsonl", "w", encoding="utf-8") as f:
    for item in editor_picks:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")