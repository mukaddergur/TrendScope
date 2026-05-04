import requests
from bs4 import BeautifulSoup
import pandas as pd

class NewsCollector:
    def __init__(self, api_key):
        self.api_key = api_key

    def fetch_news(self, category='general', query=None, lang='tr'):
        if query:
            url = f'https://newsapi.org/v2/everything?q={query}&language={lang}&sortBy=publishedAt&apiKey={self.api_key}'
        else:
            url = f'https://newsapi.org/v2/top-headlines?category={category}&language={lang}&apiKey={self.api_key}'
            
        response = requests.get(url)
        articles = response.json().get('articles', [])
        
        if not articles and not query:
            url = f'https://newsapi.org/v2/everything?q={category}&language={lang}&sortBy=publishedAt&apiKey={self.api_key}'
            response = requests.get(url)
            articles = response.json().get('articles', [])[:30]

        data = [{'title': a.get('title', ''), 'source': a.get('source', {}).get('name', ''), 
                 'date': a.get('publishedAt', ''), 'link': a.get('url', '')} for a in articles]
        return pd.DataFrame(data)

    def scrape_webrazzi(self, category_key):
        paths = {
            "technology": "kategori/teknoloji/",
            "business": "kategori/finans/",
            "science": "kategori/bilim/",
            "health": "kategori/saglik-teknolojileri/"
        }
        url = f"https://webrazzi.com/{paths.get(category_key, '')}"
        headers = {'User-Agent': 'Mozilla/5.0'}
        try:
            response = requests.get(url, headers=headers, timeout=5)
            soup = BeautifulSoup(response.text, 'html.parser')
            headlines = []
            for h in soup.find_all('h2')[:15]:
                a_tag = h.find('a')
                if a_tag:
                    headlines.append({
                        'title': a_tag.get_text().strip(),
                        'source': 'Webrazzi',
                        'link': a_tag.get('href', ''),
                        'date': pd.Timestamp.now().isoformat()
                    })
            return pd.DataFrame(headlines)
        except:
            return pd.DataFrame()