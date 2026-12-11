\# Bugün Ne Pişirsem?



Elindeki malzemelere göre yemek tarifi öneren basit bir web uygulaması.



Malzemelerini tek tek eklersin, uygulama bu malzemelerle en uyumlu tarifleri bulur ve Türkçe olarak gösterir.



\## Özellikler



\- Malzemeleri tek tek ekleme ve çıkarma

\- En az %80 uyumlu, en fazla 3 tarif önerisi

\- "Sadece Türk yemekleri" filtresi

\- Tarif sayfasında malzemeler, yapılış adımları ve varsa video

\- Elindeki malzemelerin yeşil renkle gösterilmesi

\- Tariflerin otomatik olarak Türkçeye çevrilmesi



\## Kullanılan Teknolojiler



\- \*\*Backend:\*\* Python, Flask

\- \*\*Frontend:\*\* HTML, CSS

\- \*\*Tarifler:\*\* TheMealDB API

\- \*\*Çeviri:\*\* Google Çeviri, yedek olarak MyMemory



\## Kurulum



Bilgisayarında Python kurulu olmalı.



```

git clone https://github.com/sema-agbektas/bugun-ne-pisirsem.git

cd bugun-ne-pisirsem

pip install -r requirements.txt

python app.py

```



Sonra tarayıcıdan http://localhost:5000 adresini aç.



\## Uyum Nasıl Hesaplanıyor?



Uyum = tarifte bulunan malzeme sayısı × 100 / seçilen malzeme sayısı



Örneğin 5 malzeme seçtiysen ve tarifte bunların 4'ü varsa uyum %80 olur.

