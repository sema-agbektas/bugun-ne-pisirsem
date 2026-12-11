# Tarif detayı
# Tıklanan tarifin malzemelerini ve yapılışını Türkçe olarak hazırlar.

from ceviri import cevir
from ortak import api_istek, malzeme_listesi, tarifte_var_mi
from turk_tarifleri import turk_tarif_detay


def tarif_detay(yemek_id, secilen_malzemeler):
    # Türk tariflerinin numarası "turk-" ile başlar, onlar kendi dosyamızda
    if yemek_id.startswith("turk-"):
        return turk_tarif_detay(yemek_id, secilen_malzemeler)

    cevap = api_istek("lookup.php?i=" + yemek_id)
    if cevap["meals"] is None:    # bu numarada tarif yoksa
        return None
    yemek = cevap["meals"][0]

    # Malzemeleri "miktar + ad" şeklinde satır satır yaz ("3 cloves Garlic" gibi)
    # ve hangilerinin elimizde olduğunu işaretle.
    malzemeler = []
    for malzeme in malzeme_listesi(yemek):
        elimde_var = False
        for secilen in secilen_malzemeler:
            if tarifte_var_mi(secilen, [malzeme["ad"]]):
                elimde_var = True
        malzemeler.append({
            "metin": malzeme["miktar"] + " " + malzeme["ad"],
            "elimde_var": elimde_var,
        })

    # Tüm malzemeleri tek seferde çevir (her satır alt alta)
    ingilizce_satirlar = []
    for malzeme in malzemeler:
        ingilizce_satirlar.append(malzeme["metin"])
    turkce_satirlar = cevir("\n".join(ingilizce_satirlar)).split("\n")
    # Çeviride satır sayısı tutuyorsa Türkçesini kullan, tutmuyorsa İngilizce kalsın
    if len(turkce_satirlar) == len(malzemeler):
        for sira in range(len(malzemeler)):
            malzemeler[sira]["metin"] = turkce_satirlar[sira]

    # Yapılışı çevir ve adımlara böl (her satır bir adım)
    yapilis = yemek["strInstructions"]
    if yapilis is None:    # yapılışı yazılmamışsa boş metin
        yapilis = ""
    yapilis = cevir(yapilis)
    adimlar = []
    for satir in yapilis.split("\n"):
        if satir.strip() != "":
            adimlar.append(satir.strip())

    return {
        "ad": cevir(yemek["strMeal"]),
        "resim": yemek["strMealThumb"],
        "malzemeler": malzemeler,
        "adimlar": adimlar,
        "video": yemek.get("strYoutube"),
    }
