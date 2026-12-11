# Çeviri işleri
# İngilizce tarifleri Türkçeye çevirir.
# app.py bu dosyadaki cevir() fonksiyonunu kullanır.

import json
import os

import requests

GOOGLE_CEVIRI = "https://translate.googleapis.com/translate_a/single"
MYMEMORY_CEVIRI = "https://api.mymemory.translated.net/get"
# Çeviriler bu dosyayla aynı klasördeki ceviriler.json dosyasında saklanır
CEVIRI_DOSYASI = os.path.join(os.path.dirname(__file__), "ceviriler.json")


# Daha önce yapılan çeviriler: {"İngilizce metin": "Türkçe metin"}
# Ücretsiz çeviri servisleri çok istek gelince bizi bir süre engelliyor.
# Bu yüzden her çeviriyi dosyaya kaydediyoruz, aynı metni bir daha çevirtmiyoruz.
ceviriler = {}
if os.path.exists(CEVIRI_DOSYASI):
    with open(CEVIRI_DOSYASI, encoding="utf-8") as dosya:
        ceviriler = json.load(dosya)


def google_ile_cevir(metin):
    parametreler = {"client": "gtx", "sl": "en", "tl": "tr", "dt": "t"}
    cevap = requests.post(GOOGLE_CEVIRI, params=parametreler, data={"q": metin}, timeout=15)
    cevap.raise_for_status()    # Google engellediyse burada hata verir
    ceviri = ""
    for parca in cevap.json()[0]:
        ceviri = ceviri + parca[0]
    return ceviri


def mymemory_ile_cevir(metin):
    # MyMemory tek seferde en fazla 500 harf kabul ettiği için satır satır çeviriyoruz.
    turkce_satirlar = []
    for satir in metin.split("\n"):
        if satir.strip() == "":
            turkce_satirlar.append(satir)
            continue
        cevap = requests.get(MYMEMORY_CEVIRI, params={"q": satir[:500], "langpair": "en|tr"}, timeout=15)
        veri = cevap.json()
        if veri.get("responseStatus") != 200:    # günlük sınır dolduysa
            raise Exception("MyMemory çeviri yapamadı")
        turkce_satirlar.append(veri["responseData"]["translatedText"])
    return "\n".join(turkce_satirlar)


def cevir(metin):
    # İngilizce metni Türkçeye çevirir.
    # 1) Daha önce çevrildiyse kayıttan verir.
    # 2) Önce Google'ı, o olmazsa MyMemory'yi dener.
    # 3) İkisi de olmazsa metni İngilizce olarak geri verir.
    if metin.strip() == "":
        return metin
    if metin in ceviriler:
        return ceviriler[metin]

    ceviri = None

    # Önce Google'ı dene
    try:
        ceviri = google_ile_cevir(metin)
    except Exception:
        pass    # olmadıysa aşağıda MyMemory denenecek

    # Google olmadıysa MyMemory'yi dene
    if ceviri is None:
        try:
            ceviri = mymemory_ile_cevir(metin)
        except Exception:
            pass

    # İkisi de olmadıysa İngilizce haliyle bırak
    if ceviri is None:
        return metin

    # Yeni çeviriyi kaydet
    ceviriler[metin] = ceviri
    with open(CEVIRI_DOSYASI, "w", encoding="utf-8") as dosya:
        json.dump(ceviriler, dosya, ensure_ascii=False, indent=2)
    return ceviri
