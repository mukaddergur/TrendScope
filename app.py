import streamlit as st
import pandas as pd
import plotly.express as px
from modules.collectors import NewsCollector
from modules.processors import NewsProcessor

def main():
    st.set_page_config(page_title="TrendScope AI Pro", layout="wide")
    st.title(" TrendScope: Akıllı Haber Analizi")
    
    # Not: API anahtarını çevre değişkeni veya secrets.toml'da tutman daha güvenlidir.
    collector = NewsCollector("958f41d0ae294b5fb5dc938adb5c3c8b")
    processor = NewsProcessor()

    st.sidebar.header(" Kaynak ve Konu")
    language = st.sidebar.selectbox("Haber Dili", ["Türkçe", "İngilizce"])
    
    topic_map = {
        "Genel Güncel": "general", "Teknoloji": "technology", 
        "Finans & Ekonomi": "business", "Sağlık": "health", 
        "Bilim": "science", "Spor": "sports", 
        "Eğlence & Magazin": "entertainment", "Eğitim": "general", "Politika": "politics"
    }
    selected_topic_label = st.sidebar.selectbox("Haber Konusu", list(topic_map.keys()))
    api_key_word = topic_map[selected_topic_label]

    st.sidebar.divider()
    st.sidebar.header(" Haber Önerici")
    search_query = st.sidebar.text_input("Kritik kelime")

    if st.button("Haberleri Analiz Et"):
        search_target = search_query if search_query else selected_topic_label  
        with st.spinner(f"'{search_target}' haberleri taranıyor..."):
            lang_code = 'tr' if language == "Türkçe" else 'en'
            
            df = collector.fetch_news(category=api_key_word, query=search_query, lang=lang_code)   
            if not search_query:
                df_local = collector.scrape_webrazzi(category_key=api_key_word)
                df = pd.concat([df, df_local], ignore_index=True)
            
            if not df.empty:
                df = processor.cluster_headlines(df)
                df = processor.calculate_trend_score(df)
                df['category'] = df['title'].apply(processor.predict_category)
                st.session_state['data'] = df
            else:
                st.error(f"'{search_target}' ile ilgili sonuç bulunamadı.")

    if 'data' in st.session_state:
        df = st.session_state['data']
        if not df.empty:
            latest = df.iloc[0]
            col_msg, col_btn = st.columns([0.82, 0.18])
            with col_msg:
                st.info(f" **En Son Gelişme ({latest['source']}):** {latest['title']}")
            with col_btn:
                st.link_button("🔗 Habere Git", latest['link'], width="stretch")

        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(px.pie(df, names='category', title="Konu Dağılımı"), width="stretch")
        with c2:
            st.plotly_chart(px.bar(df['source'].value_counts(), title="Kaynak Yoğunluğu"), width="stretch")
        
        header_text = f" '{search_query}' Haber Akışı" if search_query else f" {selected_topic_label} Akışı"
        st.subheader(header_text)
        
        st.data_editor(
            df[['date', 'category', 'title', 'source', 'link']], 
            column_config={
                "link": st.column_config.LinkColumn("Habere Git", display_text="🔗 Oku"),
                "date": st.column_config.DatetimeColumn("Yayın Saati", format="DD.MM.YYYY HH:mm"),
                "title": st.column_config.TextColumn("Haber Başlığı", width="large")
            },
            width="stretch",
            disabled=True,
            hide_index=True
        )

if __name__ == "__main__":
    main()