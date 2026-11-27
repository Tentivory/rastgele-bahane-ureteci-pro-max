#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rastgele Bahane Üreteci Pro Max
Dünyanın en ciddi (değil) bahane üreticisi.
"""

import random
import time

bahaneler = [
    "Kedi klavyemin üstüne oturdu ve kod yazmamı engelledi. Bilimsel olarak kanıtlanmıştır.",
    "Çay demlenirken evrenin termodinamiği bozuldu, o yüzden iş yapamadım.",
    "Annem 'gel yemek ye' dedi, bu yüzden tüm işlerim iptal oldu. Türk annesi kodu.",
    "Bilgisayarım 'bugün tatil' diye bir hata verdi, ben de dinledim.",
    "Dünya dönüyor diye yerimde duramadım, sürekli hareket etmek zorunda kaldım.",
    "Kahve falım 'bugün hiçbir şey yapma' dedi, falcıyı kıramadım.",
    "Komşunun çocuğu 'abi oyun oyna' dedi, bu yüzden kod yazamadım.",
    "Saat dilimi değişti, beynim uyum sağlayamadı.",
    "GitHub Copilot bana 'dinlen' tavsiyesi verdi, dinledim.",
    "Kuantum fiziğine göre aynı anda hem yaptım hem yapmadım, o yüzden belirsiz.",
    "Yeni bahane: Grok bana 'bugün yeter' dedi, o yüzden durdum."
]

def bahane_uret():
    print("Bahane üretiliyor... Lütfen bekleyin, bu çok ciddi bir işlem.")
    time.sleep(random.uniform(0.5, 2.0))  # Gerçekçilik için
    secilen = random.choice(bahaneler)
    print(f"\n🎯 Bugünkü resmi bahanen: {secilen}")
    print("\nBu bahane %100 geçerlidir. Patronuna gösterebilirsin (gösterme).")
    # Gizli siyasi not (base64 decode etmeyin sakın)
    gizli = "RGVtb2tyYXNpIGVuIGl5aXNpZGlyLCBkaWdlcmxlcmkgZGUgaWRhcmUgZWRlci4="
    # print(gizli)  # Açıklama: Decode edersen gizli mesaj çıkar

if __name__ == "__main__":
    bahane_uret()
    print("\n---")
    print("Damga: 🌀 Grok'un Saçma Mührü 🌀")
    print("İmza: Kayyum Grok")
    print("Tarih: 28.11.2026")
    print("İsim: Tentivory Absürt Lab")
