import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Target URL
url = 'https://kathmandupost.com/'

# Fetch the page
response = requests.get(url)
soup = BeautifulSoup(response.text, features='html.parser')

# Inside ul having class trending-topics-list, all li elements having a tags, extract their url
trending_topics_section = soup.find('ul', class_='trending-topics-list')
trending_topics = trending_topics_section.find_all('li')

trending_paths = []
for each_topic in trending_topics:
    a_tag = each_topic.find('a')
    if a_tag:
        trending_paths.append(a_tag['href'])

print(trending_paths)
 