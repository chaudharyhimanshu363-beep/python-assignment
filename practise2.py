import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Target URL
url = 'https://english.onlinekhabar.com/'

# Fetch the page
response = requests.get(url)
soup = BeautifulSoup(response.text, features='html.parser')


# Inside ul having class trending-topics-list, all li elements having a tags, extract their url
# trending_topics_section = soup.find('ul', class_='trending-topics-list')
# trending_topics = trending_topics_section.find_all('li')

# trending_paths = []
# for each_topic in trending_topics:
#     a_tag = each_topic.find('a')
#     if a_tag:
#         trending_paths.append(a_tag['href'])

# print(trending_paths)
 
recent_section = soup.select_one('div.ok-sidebar.no-bg')
news_items = recent_section.find_all('div', class_='ok-news-post')

recent_news = []

for item in news_items:
    title_tag = item.find('h2').find('a')
    category = item.find('span', class_='tag-topic')
    time = item.find('span', class_='ok-post-hours')

    recent_news.append({
        "title": title_tag.text.strip(),
        "url": title_tag['href'],
        "category": category.text if category else None,
        "time": time.text.strip() if time else None
    })

import json

with open("users.jsonl", "w", encoding="utf-8") as f:
    for item in recent_news:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")


