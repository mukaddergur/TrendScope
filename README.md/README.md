#  TrendScope AI Pro: Akıllı Haber Analiz ve Takip Sistemi

TrendScope AI Pro, Python tabanlı bir haber toplama, analiz etme ve görselleştirme platformudur. Kullanıcının seçtiği kategorilerde veya özel anahtar kelimelerde en güncel haberleri internetten (NewsAPI ve Webrazzi) anlık olarak çeker, yapay zeka teknikleriyle kümeleyerek trendleri belirler ve kullanıcıya sunar.

##  Temel Özellikler

*   **En Güncel Haber Odağı:** Sistem, her zaman yayınlanma saatine göre en yeni haberi en başa getirir.
*   **Hızlı Erişim Linkleri:** En güncel haber, arayüzün en tepesinde doğrudan tıklanabilir bir buton ile sunulur.
*   **Anahtar Kelime Hakimiyeti:** Haber konusu seçilmiş olsa bile, bir anahtar kelime (örneğin: "Netflix") girildiğinde sistem otomatik olarak o kelimeye öncelik verir.
*   **Geniş Kategori Yelpazesi:** Teknoloji, Ekonomi, Bilim, Sağlık, Politika, Eğitim, Eğlence, Spor ve Yaşam dahil 9 farklı ana kategoride analiz yapabilir.
*   **Akıllı Kümeleme & Trend Skoru:** Benzer haberleri TF-IDF ve Agglomerative Clustering kullanarak gruplar ve popülerlik puanı hesaplar.
*   **İnteraktif Görselleştirme:** Çekilen haberlerin konu ve kaynak dağılımını Plotly grafikeriyle dinamik olarak sunar.

##  Kurulum ve Çalıştırma

1) Depoyu Klonlayın:

Bash
git clone [https://github.com/kullaniciadi/trendscope-ai-pro.git](https://github.com/kullaniciadi/trendscope-ai-pro.git)
cd trendscope-ai-pro

2) Bağımlılıkları Yükleyin:

Bash
pip install -r requirements.txt

3) Uygulamayı Başlatın:

Bash
    streamlit run app.py
    ```

##  Kullanım Kılavuzu

1.  **Kaynak Seçimi:** Sol panelden haber dilini (Türkçe/İngilizce) seçin.
2.  **Konu veya Kelime:** İster hazır kategorilerden birini seçin, ister "Kritik Kelime" kutusuna özel bir ilgi alanınızı (örn: "Yapay Zeka") yazın.
3.  **Analiz:** "Haberleri Analiz Et" butonuna bastığınızda sistem en güncel verileri çekecektir.
4.  **Hızlı Takip:** En üstte beliren mavi bilgi kutusundaki **"🔗 Habere Git"** butonuyla saniyeler önce düşen haberi okuyabilirsiniz.

##  Notlar
 Veri toplama aşamasında NewsAPI anahtarı gereklidir.


##  Proje Yapısı
```text
├── app.py                # Ana uygulama ve Streamlit arayüzü
├── modules/
│   ├── collectors.py     # API ve Web Scraping motorları
│   └── processors.py     # NLP, kümeleme ve analiz sınıfları
└── requirements.txt      # Gerekli kütüphaneler listesi







