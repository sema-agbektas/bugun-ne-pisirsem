# Tarif arama
# Seçilen malzemelere göre en uyumlu 3 tarifi bulur.

from ceviri import cevir
from ortak import MALZEMELER, api_istek
from turk_tarifleri import turk_yemeklerinde_ara

UYUM_SINIRI = 80     # tarif, seçilen malzemelerin en az %80'ini içermeli
TARIF_SAYISI = 3     # en fazla kaç tarif gösterilecek


def tum_yemeklerde_ara(malzemeler):
    # API'ye her malzeme için "bu malzemeyi içeren yemekler hangileri?" diye sorarız.
    # Bir yemek kaç malzemenin listesinde çıkarsa, o kadar malzemeyi içeriyor demektir.
    yemekler = {}    # yemek id -> yemek bilgisi
    for malzeme in malzemeler:
        # Bu malzemeyi içeren yemeklerin id'leri.
        # Aynı yemeği bir malzeme için iki kez saymamak için kontrol ediyoruz.
        bu_malzemeyle = []
        for ingilizce_ad in MALZEMELER[malzeme]:
            cevap = api_istek("filter.php?i=" + ingilizce_ad)
            if cevap["meals"] is None:    # bu malzemeyle hiç yemek yoksa
                continue
            for yemek in cevap["meals"]:
                if yemek["idMeal"] not in bu_malzemeyle:
                    bu_malzemeyle.append(yemek["idMeal"])
                if yemek["idMeal"] not in yemekler:
                    yemekler[yemek["idMeal"]] = {
                        "id": yemek["idMeal"],
                        "ad": yemek["strMeal"],
                        "resim": yemek["strMealThumb"] + "/medium",    # küçük boy resim
                        "bulunan": 0,
                    }
        for yemek_id in bu_malzemeyle:
            yemekler[yemek_id]["bulunan"] = yemekler[yemek_id]["bulunan"] + 1
    return list(yemekler.values())


def uyum_puani(tarif):
    # Sıralama yaparken her tarifin neye göre sıralanacağını söyler.
    return tarif["uyum"]


def tarif_ara(malzemeler, sadece_turk):
    if sadece_turk:
        sonuclar = turk_yemeklerinde_ara(malzemeler)
    else:
        sonuclar = tum_yemeklerde_ara(malzemeler)

    # Uyum yüzdesini hesapla: seçilen malzemelerin yüzde kaçı tarifte var?
    # %80'in altında kalan tarifleri hiç almıyoruz.
    uygun_tarifler = []
    for tarif in sonuclar:
        tarif["uyum"] = round(tarif["bulunan"] * 100 / len(malzemeler))
        if tarif["uyum"] >= UYUM_SINIRI:
            uygun_tarifler.append(tarif)

    # En uyumlu tarifler başa gelsin (uyum puanına göre büyükten küçüğe), ilk 3 tanesini al
    uygun_tarifler.sort(key=uyum_puani, reverse=True)
    en_iyiler = uygun_tarifler[:TARIF_SAYISI]

    # Türk tarifleri zaten Türkçe, sadece diğerlerinin adını çeviriyoruz
    if not sadece_turk:
        for tarif in en_iyiler:
            tarif["ad"] = cevir(tarif["ad"])
    return en_iyiler
