import requests
from bs4 import BeautifulSoup
from datetime import datetime
import re


KEYWORDS = ['дизайн', 'фото', 'web', 'python']


URL = 'https://habr.com/ru/articles/'

def check_article_content(url):
    response = requests.get(url)
    response.raise_for_status()   
    soup = BeautifulSoup(response.text, 'html.parser')
    article_content = soup.find('div', class_='article-formatted-body')
    
    if article_content:
        return any(keyword.lower() in article_content.text.lower() 
                  for keyword in KEYWORDS)
    return False

def scrape_habr():
    response = requests.get(URL)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.find_all('article')
    
    for article in articles:
        title = article.find('h2').find('a').text
        time_tag = article.find('time')
        date_str = time_tag['datetime']
        date_str_fixed = re.sub(r'\.\d+Z$', '+0000', date_str)
        date = datetime.strptime(date_str_fixed, '%Y-%m-%dT%H:%M:%S%z').strftime('%d.%m.%Y')
        link = article.find('h2').find('a')['href']
        
        if not link.startswith('http'):
            link = 'https://habr.com' + link
        
        preview_text = ' '.join([p.text for p in article.find_all('p')])
        preview_match = any(keyword.lower() in title.lower() or 
                          keyword.lower() in preview_text.lower() 
                          for keyword in KEYWORDS)
    
        if not preview_match:
            if check_article_content(link):
                print(f'{date} – {title} – {link}')
        else:
            print(f'{date} – {title} – {link}')

if __name__ == '__main__':
    scrape_habr()
