import os
import pandas as pd

def test_veri_dosyalari_okunuyor():
    veri = pd.read_csv("cocuk_suclulugu_verileri.csv", sep=";")
    suclar = pd.read_csv("cocuk_suclulugu_suc_turleri.csv.csv", sep=";")
    assert not veri.empty
    assert not suclar.empty

def test_eksik_veri_yok():
    veri = pd.read_csv("cocuk_suclulugu_verileri.csv", sep=";")
    suclar = pd.read_csv("cocuk_suclulugu_suc_turleri.csv.csv", sep=";")
    assert veri.isnull().sum().sum() == 0
    assert suclar.isnull().sum().sum() == 0

def test_toplam_olay_sayisi():
    veri = pd.read_csv("cocuk_suclulugu_verileri.csv", sep=";")
    assert veri["suca_suruklenme_olay_sayisi"].sum() == 399093

def test_yillik_ortalama():
    veri = pd.read_csv("cocuk_suclulugu_verileri.csv", sep=";")
    assert veri["suca_suruklenme_olay_sayisi"].mean() == 199546.5

def test_cikti_dosyalari_var():
    dosyalar = [
        "cocuk_suclulugu_grafigi.png",
        "suc_turleri_karsilastirma.png",
        "cocuk_suclulugu_analiz_verisi.csv",
        "cocuk_suclulugu_suc_turleri_analiz.csv"
    ]
    for dosya in dosyalar:
        assert os.path.exists(dosya)
