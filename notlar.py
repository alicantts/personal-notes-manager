"""Not Defteri: yapılacaklar, alışveriş ve hatırlatmaları txt dosyalarında tutar.

Program dosyasının yanında otomatik oluşan klasör yapısı:

    notlar/
        yapilacaklar.txt   -> sözlük  {"görev": "yapıldı" / "yapılmadı"}
        alisveris.txt      -> sözlük  {"ürün": "alındı" / "alınacak"}
        hatirlatmalar.txt  -> düz metin (her satır bir hatırlatma)

Sözlükler txt içine JSON metni olarak yazılır (json.dumps / json.loads).
"""

import json
from pathlib import Path

# Program nereden çalıştırılırsa çalıştırılsın klasör, script'in yanında olsun
KLASOR = Path(__file__).parent / "notlar"
YAPILACAKLAR = KLASOR / "yapilacaklar.txt"
ALISVERIS = KLASOR / "alisveris.txt"
HATIRLATMALAR = KLASOR / "hatirlatmalar.txt"

# (bekleyen durum, biten durum)
GOREV_DURUMLARI = ("yapılmadı", "yapıldı")
ALISVERIS_DURUMLARI = ("alınacak", "alındı")


# ---------------------------------------------------------------
# Dosya işlemleri
# ---------------------------------------------------------------
def klasoru_hazirla() -> None:
    """notlar klasörünü ve txt dosyalarını yoksa oluşturur."""
    KLASOR.mkdir(exist_ok=True)
    for dosya in (YAPILACAKLAR, ALISVERIS):
        if not dosya.exists():
            dosya.write_text("{}", encoding="utf-8")
    if not HATIRLATMALAR.exists():
        HATIRLATMALAR.write_text("", encoding="utf-8")


def sozluk_yukle(dosya: Path) -> dict:
    """txt içindeki JSON metnini sözlüğe çevirir. Bozuksa yedek alıp boş döner."""
    if not dosya.exists():
        return {}

    metin = dosya.read_text(encoding="utf-8").strip()
    if not metin:
        return {}

    try:
        veri = json.loads(metin)
    except json.JSONDecodeError:
        veri = None

    if isinstance(veri, dict):
        return veri

    # Dosya elle düzenlenirken bozulmuş olabilir: veri kaybolmasın diye yedekle
    yedek = dosya.with_suffix(".bak")
    dosya.replace(yedek)
    print(f"! {dosya.name} okunamadı, eski hali {yedek.name} olarak saklandı.")
    return {}


def sozluk_kaydet(dosya: Path, veri: dict) -> None:
    metin = json.dumps(veri, ensure_ascii=False, indent=2)
    dosya.write_text(metin, encoding="utf-8")


def liste_yukle(dosya: Path) -> list:
    if not dosya.exists():
        return []

    temiz = []
    for satir in dosya.read_text(encoding="utf-8").splitlines():
        if satir.strip():
            temiz.append(satir.strip())
    return temiz


def liste_kaydet(dosya: Path, satirlar: list) -> None:
    dosya.write_text("\n".join(satirlar) + "\n", encoding="utf-8")


# ---------------------------------------------------------------
# Yardımcılar
# ---------------------------------------------------------------
def numara_sor(adet: int) -> int:
    giris = input("Numara: ").strip()
    if giris.isdigit() and 1 <= int(giris) <= adet:
        return int(giris) - 1
    print("Geçersiz numara!")
    return -1


def sozluk_goster(veri: dict, biten: str) -> None:
    if not veri:
        print("(boş)")
        return
    for sira, (ad, durum) in enumerate(veri.items(), start=1):
        isaret = "x" if durum == biten else " "
        print(f"{sira}. [{isaret}] {ad} - {durum}")


# ---------------------------------------------------------------
# Sözlük tabanlı menü (yapılacaklar ve alışveriş aynı kodu kullanır)
# ---------------------------------------------------------------
def sozluk_menusu(baslik: str, dosya: Path, durumlar: tuple) -> None:
    bekleyen, biten = durumlar

    while True:
        veri = sozluk_yukle(dosya)  # her turda dosyadan taze oku
        print(f"\n--- {baslik} ---")
        sozluk_goster(veri, biten)
        print("1. Ekle")
        print("2. Durum değiştir")
        print("3. Sil")
        print("4. Tamamlananları temizle")
        print("0. Geri")
        secim = input("Seçim: ").strip()

        if secim == "1":
            ad = input("Eklenecek: ").strip()
            if not ad:
                print("Boş olamaz!")
            elif ad in veri:
                print("Bu zaten listede!")
            else:
                veri[ad] = bekleyen
                sozluk_kaydet(dosya, veri)
                print("Eklendi.")

        elif secim == "2":
            if not veri:
                print("Liste boş.")
                continue
            indeks = numara_sor(len(veri))
            if indeks != -1:
                ad = list(veri)[indeks]
                veri[ad] = biten if veri[ad] == bekleyen else bekleyen
                sozluk_kaydet(dosya, veri)
                print(f"'{ad}' -> {veri[ad]}")

        elif secim == "3":
            if not veri:
                print("Liste boş.")
                continue
            indeks = numara_sor(len(veri))
            if indeks != -1:
                ad = list(veri)[indeks]
                del veri[ad]
                sozluk_kaydet(dosya, veri)
                print(f"'{ad}' silindi.")

        elif secim == "4":
            kalan = {}
            for ad, durum in veri.items():
                if durum != biten:
                    kalan[ad] = durum
            sozluk_kaydet(dosya, kalan)
            print(f"{len(veri) - len(kalan)} kayıt temizlendi.")

        elif secim == "0":
            break

        else:
            print("Geçersiz seçim!")


# ---------------------------------------------------------------
# Düz metin menüsü (hatırlatmalar)
# ---------------------------------------------------------------
def hatirlatma_menusu() -> None:
    while True:
        satirlar = liste_yukle(HATIRLATMALAR)
        print("\n--- Hatırlatmalar ---")
        if not satirlar:
            print("(boş)")
        for sira, satir in enumerate(satirlar, start=1):
            print(f"{sira}. {satir}")
        print("1. Ekle")
        print("2. Düzenle")
        print("3. Sil")
        print("0. Geri")
        secim = input("Seçim: ").strip()

        if secim == "1":
            yeni = input("Hatırlatma: ").strip()
            if yeni:
                satirlar.append(yeni)
                liste_kaydet(HATIRLATMALAR, satirlar)
                print("Eklendi.")
            else:
                print("Boş olamaz!")

        elif secim == "2":
            if not satirlar:
                print("Liste boş.")
                continue
            indeks = numara_sor(len(satirlar))
            if indeks != -1:
                yeni = input(f"Yeni metin ({satirlar[indeks]}): ").strip()
                if yeni:
                    satirlar[indeks] = yeni
                    liste_kaydet(HATIRLATMALAR, satirlar)
                    print("Güncellendi.")

        elif secim == "3":
            if not satirlar:
                print("Liste boş.")
                continue
            indeks = numara_sor(len(satirlar))
            if indeks != -1:
                silinen = satirlar.pop(indeks)
                liste_kaydet(HATIRLATMALAR, satirlar)
                print(f"'{silinen}' silindi.")

        elif secim == "0":
            break

        else:
            print("Geçersiz seçim!")


# ---------------------------------------------------------------
# Ana menü
# ---------------------------------------------------------------
def ozet_goster() -> None:
    gorevler = sozluk_yukle(YAPILACAKLAR)
    urunler = sozluk_yukle(ALISVERIS)
    hatirlatmalar = liste_yukle(HATIRLATMALAR)

    bekleyen_gorev = list(gorevler.values()).count(GOREV_DURUMLARI[0])
    alinacak_urun = list(urunler.values()).count(ALISVERIS_DURUMLARI[0])
    print(
        f"Bekleyen görev: {bekleyen_gorev} | "
        f"Alınacak ürün: {alinacak_urun} | "
        f"Hatırlatma: {len(hatirlatmalar)}"
    )


klasoru_hazirla()

while True:
    print("\n===== NOT DEFTERİ =====")
    ozet_goster()
    print("1. Yapılacaklar")
    print("2. Alışveriş")
    print("3. Hatırlatmalar")
    print("0. Çıkış")
    secim = input("Seçim: ").strip()

    if secim == "1":
        sozluk_menusu("Yapılacaklar", YAPILACAKLAR, GOREV_DURUMLARI)
    elif secim == "2":
        sozluk_menusu("Alışveriş", ALISVERIS, ALISVERIS_DURUMLARI)
    elif secim == "3":
        hatirlatma_menusu()
    elif secim == "0":
        print("Görüşürüz!")
        break
    else:
        print("Geçersiz seçim!")
