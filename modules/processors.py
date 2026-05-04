import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import AgglomerativeClustering

class NewsProcessor:
    def clean_text(self, text):
        text = str(text).lower()
        text = re.sub(r'[^\w\s]', '', text)
        return text

    def cluster_headlines(self, df, threshold=0.35):
        if df.empty or len(df) < 2: 
            df['cluster_id'] = 0
            return df
        df['clean_title'] = df['title'].apply(self.clean_text)
        vectorizer = TfidfVectorizer()
        tfidf_matrix = vectorizer.fit_transform(df['clean_title'])
        cluster_model = AgglomerativeClustering(n_clusters=None, distance_threshold=threshold, metric='cosine', linkage='average')
        df['cluster_id'] = cluster_model.fit_predict(tfidf_matrix.toarray())
        return df

    def calculate_trend_score(self, df):
        if df.empty: return df
        df['date'] = pd.to_datetime(df['date'], errors='coerce')
        df = df.sort_values(by='date', ascending=False)
        counts = df['cluster_id'].value_counts().to_dict()
        df['trend_score'] = df['cluster_id'].map(counts)
        return df

    def predict_category(self, title):
        title = title.lower()
        keywords = {
            'Ekonomi': ['borsa', 'dolar', 'ekonomi', 'faiz', 'banka', 'para', 'altın'],
            'Teknoloji': ['ai', 'yazılım', 'telefon', 'apple', 'teknoloji', 'gpt', 'robot'],
            'Bilim': ['uzay', 'nasa', 'bilim', 'deney', 'araştırma', 'gezegen'],
            'Sağlık': ['hastane', 'virüs', 'doktor', 'sağlık', 'tıp', 'ilaç'],
            'Politika': ['seçim', 'siyaset', 'parti', 'meclis', 'bakan', 'hükümet'],
            'Eğitim': ['okul', 'üniversite', 'öğrenci', 'sınav', 'eğitim', 'burs'],
            'Eğlence': ['film', 'dizi', 'konser', 'netflix', 'oyun', 'magazin', 'ünlü'],
            'Spor': ['futbol', 'basketbol', 'maç', 'gol', 'transfer'],
            'Yaşam': ['yemek', 'gezi', 'kültür', 'sanat', 'moda', 'dekorasyon']
        }
        for cat, words in keywords.items():
            if any(w in title for w in words): return cat
        return 'Genel'