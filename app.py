# Bugün Ne Pişirsem?
# Elindeki malzemelere göre yemek tarifi bulan basit bir web uygulaması.
# Bu dosya sadece sayfaları yönetir. Asıl işler diğer dosyalarda:
#
#   ortak.py          -> malzeme listesi ve küçük yardımcı fonksiyonlar
#   turk_tarifleri.py -> sadece Türk yemekleri içinde arama
#   tarif_arama.py    -> en uyumlu 3 tarifi bulma
#   tarif_detay.py    -> tıklanan tarifin malzemeleri ve yapılışı
#   ceviri.py         -> İngilizce metinleri Türkçeye çevirme

import requests
from flask import Flask, render_template, request

from ortak import MALZEMELER, kucuk_harf
from tarif_arama import UYUM_SINIRI, tarif_ara
from tarif_detay import tarif_detay


app = Flask(__name__)


def sadece_turk_secili_mi():
    # Sayfa ilk açıldığında (adreste hiçbir bilgi yokken) kutucuk işaretli gelsin.
    # Sonrasında formda işaretliyse adreste "turk=1" olur.
    if len(request.args) == 0:
        return True
    return request.args.get("turk") == "1"


@app.route("/")
def ana_sayfa():
    sadece_turk = sadece_turk_secili_mi()

    # Daha önce eklenip işareti duran malzemeler (adreste ?m=domates&m=yumurta)
    malzemeler = []
    for malzeme in request.args.getlist("m"):
        if malzeme in MALZEMELER and malzeme not in malzemeler:
            malzemeler.append(malzeme)

    # Kutuya yeni yazılan malzeme
    yeni = kucuk_harf(request.args.get("yeni", ""))
    taninmayan = ""
    if yeni != "":
        if yeni in MALZEMELER:
            if yeni not in malzemeler:
                malzemeler.append(yeni)
        else:
            taninmayan = yeni

    # Tarifler sadece "Tarifleri Getir" düğmesine basılınca aranır.
    # "Ekle" düğmesi veya Enter sadece malzemeyi listeye ekler.
    ara = request.args.get("ara") == "1"

    tarifler = []
    hata = ""
    if ara and len(malzemeler) > 0:
        try:
            tarifler = tarif_ara(malzemeler, sadece_turk)
        except requests.RequestException:
            hata = "Tarif servisine ulaşılamadı, biraz sonra tekrar dene."

    return render_template(
        "index.html",
        malzemeler=malzemeler,
        sadece_turk=sadece_turk,
        ara=ara,
        taninmayan=taninmayan,
        tarifler=tarifler,
        hata=hata,
        sinir=UYUM_SINIRI,
        tum_malzemeler=sorted(MALZEMELER.keys()),
    )


@app.route("/tarif/<yemek_id>")
def tarif_sayfasi(yemek_id):
    sadece_turk = sadece_turk_secili_mi()
    malzemeler = []
    for malzeme in request.args.getlist("m"):
        if malzeme in MALZEMELER:
            malzemeler.append(malzeme)

    try:
        tarif = tarif_detay(yemek_id, malzemeler)
    except requests.RequestException:
        return "Tarif servisine ulaşılamadı, biraz sonra tekrar dene.", 503
    if tarif is None:
        return "Tarif bulunamadı.", 404

    return render_template("tarif.html", tarif=tarif, malzemeler=malzemeler, sadece_turk=sadece_turk)


if __name__ == "__main__":
    app.run(debug=True)
