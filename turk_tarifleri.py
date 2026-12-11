# Türk yemekleri
# "Sadece Türk yemekleri" seçiliyken arama bu dosyadaki fonksiyonlarla yapılır.

from ortak import api_istek, malzeme_listesi, tarifte_var_mi

# Türk yemekleri ilk aramada bir kere indirilip burada saklanır
turk_tarifleri = []


def turk_tariflerini_getir():
    # API'deki 30 Türk yemeğini malzemeleriyle birlikte indirir.
    # Sadece ilk seferde indirir, sonra saklanan listeyi kullanır.
    if len(turk_tarifleri) == 0:
        # Önce geçici bir listeye indiriyoruz. Bağlantı yarıda koparsa
        # eksik liste saklanmaz, sonraki aramada baştan indirilir.
        inenler = []
        ozetler = api_istek("filter.php?a=Turkish")["meals"]
        for ozet in ozetler:
            yemek = api_istek("lookup.php?i=" + ozet["idMeal"])["meals"][0]
            inenler.append(yemek)
        # Hepsi indi, artık saklayabiliriz
        turk_tarifleri.extend(inenler)
    return turk_tarifleri


def turk_yemeklerinde_ara(malzemeler):
    sonuclar = []
    for yemek in turk_tariflerini_getir():
        tarif_malzemeleri = []
        for malzeme in malzeme_listesi(yemek):
            tarif_malzemeleri.append(malzeme["ad"])

        # Seçilen malzemelerden kaçı bu tarifte var?
        bulunan = 0
        for malzeme in malzemeler:
            if tarifte_var_mi(malzeme, tarif_malzemeleri):
                bulunan = bulunan + 1

        if bulunan > 0:
            sonuclar.append({
                "id": yemek["idMeal"],
                "ad": yemek["strMeal"],
                "resim": yemek["strMealThumb"],
                "bulunan": bulunan,
            })
    return sonuclar
