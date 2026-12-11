# Ortak parçalar
# Malzeme listesi ve diğer dosyaların hepsinin kullandığı küçük yardımcı fonksiyonlar.

import requests

TARIF_API = "https://www.themealdb.com/api/json/v1/1/"

# Türkçe malzeme adı -> API'deki İngilizce adları
MALZEMELER = {
    "domates": ["Tomato", "Tomatoes"],
    "yumurta": ["Egg", "Eggs"],
    "soğan": ["Onion", "Onions"],
    "sarımsak": ["Garlic"],
    "patates": ["Potatoes"],
    "tavuk": ["Chicken", "Chicken Breast", "Chicken Thighs"],
    "et": ["Beef"],
    "kıyma": ["Minced Beef", "Lamb Mince"],
    "kuzu": ["Lamb"],
    "pirinç": ["Rice"],
    "makarna": ["Spaghetti", "Penne Rigate"],
    "peynir": ["Cheese"],
    "beyaz peynir": ["Feta"],
    "süt": ["Milk"],
    "un": ["Flour"],
    "tereyağı": ["Butter"],
    "havuç": ["Carrots"],
    "limon": ["Lemon"],
    "yoğurt": ["Yogurt", "Yoghurt"],
    "mantar": ["Mushrooms"],
    "patlıcan": ["Aubergine"],
    "kabak": ["Courgettes", "Zucchini"],
    "ıspanak": ["Spinach"],
    "mercimek": ["Lentils"],
    "nohut": ["Chickpeas"],
    "bulgur": ["Bulgur Wheat"],
    "salatalık": ["Cucumber"],
    "maydanoz": ["Parsley"],
    "sosis": ["Sausages"],
    "ton balığı": ["Tuna"],
    "somon": ["Salmon"],
    "bal": ["Honey"],
    "mısır": ["Sweetcorn"],
    "elma": ["Apples"],
    "muz": ["Banana"],
    "krema": ["Cream"],
    "ekmek": ["Bread"],
    "biber": ["Red Pepper", "Green Pepper"],
    "fasulye": ["Kidney Beans"],
    "karides": ["Prawns"],
    "çikolata": ["Dark Chocolate", "Milk Chocolate"],
}


def kucuk_harf(metin):
    # Python'un lower() fonksiyonu "İ" ve "I" harflerini Türkçeye göre çevirmez,
    # bu yüzden önce onları kendimiz değiştiriyoruz.
    metin = metin.replace("İ", "i").replace("I", "ı")
    return metin.lower().strip()


def api_istek(adres):
    # TheMealDB'ye istek atar, gelen cevabı sözlük (dict) olarak döndürür.
    cevap = requests.get(TARIF_API + adres, timeout=15)
    return cevap.json()


def tarifte_var_mi(malzeme, tarif_malzemeleri):
    # Türkçe malzeme (ör. "domates") tarifin malzeme listesinde geçiyor mu?
    # "Tomato" kelimesi "Cherry Tomatoes" içinde de geçtiği için onu da bulur.
    for ingilizce_ad in MALZEMELER[malzeme]:
        for tarif_malzemesi in tarif_malzemeleri:
            if ingilizce_ad.lower() in tarif_malzemesi.lower():
                return True
    return False


def malzeme_listesi(yemek):
    # API her tarifin malzemelerini strIngredient1, strIngredient2 ... strIngredient20
    # alanlarında verir. Boş olmayanları bir listeye topluyoruz.
    liste = []
    for sira in range(1, 21):
        ad = yemek.get("strIngredient" + str(sira))
        miktar = yemek.get("strMeasure" + str(sira))
        if ad is None or ad.strip() == "":    # bu sırada malzeme yoksa atla
            continue
        if miktar is None:                    # miktar yazılmamışsa boş bırak
            miktar = ""
        liste.append({"ad": ad.strip(), "miktar": miktar.strip()})
    return liste
