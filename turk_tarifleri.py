# Türk yemekleri
# Türk tarifleri internetten gelmez, turk_tarifleri.json dosyasında Türkçe olarak durur.
# "Sadece Türk yemekleri" seçiliyken arama bu dosyadaki fonksiyonlarla yapılır.

import json
import os

TARIF_DOSYASI = os.path.join(os.path.dirname(__file__), "turk_tarifleri.json")

with open(TARIF_DOSYASI, encoding="utf-8") as dosya:
    turk_tarifleri = json.load(dosya)


def turk_yemeklerinde_ara(malzemeler):
    sonuclar = []
    for yemek in turk_tarifleri:
        # Bu tarifte geçen bütün malzeme adlarını tek listede topla
        tarif_malzemeleri = []
        for malzeme in yemek["malzemeler"]:
            tarif_malzemeleri.extend(malzeme["adlar"])

        # Seçilen malzemelerden kaçı bu tarifte var?
        bulunan = 0
        for malzeme in malzemeler:
            if malzeme in tarif_malzemeleri:
                bulunan = bulunan + 1

        if bulunan > 0:
            sonuclar.append({
                "id": yemek["id"],
                "ad": yemek["ad"],
                "resim": yemek["resim"],
                "bulunan": bulunan,
            })
    return sonuclar


def turk_tarif_detay(yemek_id, secilen_malzemeler):
    # Numarası verilen Türk tarifini bulur, elimizde olan malzemeleri işaretler.
    for yemek in turk_tarifleri:
        if yemek["id"] == yemek_id:
            malzemeler = []
            for malzeme in yemek["malzemeler"]:
                elimde_var = False
                for secilen in secilen_malzemeler:
                    if secilen in malzeme["adlar"]:
                        elimde_var = True
                malzemeler.append({"metin": malzeme["metin"], "elimde_var": elimde_var})

            return {
                "ad": yemek["ad"],
                "resim": yemek["resim"],
                "malzemeler": malzemeler,
                "adimlar": yemek["adimlar"],
                "video": None,
            }
    return None    # bu numarada tarif yok
