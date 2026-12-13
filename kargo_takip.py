#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Asla Gelmeyen Kargo Takip Sistemi
Dünyanın en ileri kargo takip teknolojisi.
Kargo asla gelmez ama biz takip ederiz. Çünkü bilim böyle yapar.
"""

import time
import random
import sys

def kargo_takip_et(takip_no="TR123456789"):
    print(f"\n📦 Kargo Takip Sistemi v∞ başlatıldı...")
    print(f"Takip Numarası: {takip_no}")
    print("=" * 50)
    
    durumlar = [
        "Kargo çıkış şubesinden ayrıldı (muhtemelen)",
        "Transfer merkezinde bekliyor (sonsuz döngüde)",
        "Dağıtım şubesine ulaştı (ama çıkmadı)",
        "Kurye yolda (trafik çok yoğun, evren genişliyor)",
        "Adres bulunamadı (adres aslında var ama kargo yok)",
        "Kargo kayboldu (bilimsel olarak imkansız ama oldu)",
        "Tekrar yola çıktı (yine kaybolacak)",
        "Müşteri bulunamadı (sen oradasın ama kargo değil)",
        "Depoya geri döndü (asla çıkmayacak)",
        "Kargo özel görevde (uzay istasyonuna gidiyor)"
    ]
    
    adim = 0
    while True:
        adim += 1
        durum = random.choice(durumlar)
        print(f"[Adım {adim}] {durum}")
        print("   → Tahmini teslimat: Asla")
        print("   → Güvenilirlik oranı: %0.0001")
        
        # Bilimsel bekleme
        bekleme = random.uniform(0.5, 2.0)
        time.sleep(bekleme)
        
        if adim % 7 == 0:
            print("\n⚠️  UYARI: Kargo hâlâ gelmedi. Bu normaldir. Lütfen panik yapmayın.")
            print("   Sistem çalışmaya devam ediyor... çünkü durmak bilimsel değil.\n")
        
        if adim > 1000:
            print("\n🎉 TEBRİKLER! 1000 adım tamamlandı ve kargo hâlâ gelmedi.")
            print("Bu, sistemin mükemmel çalıştığının kesin kanıtıdır.")
            break

if __name__ == "__main__":
    try:
        kargo_takip_et()
    except KeyboardInterrupt:
        print("\n\n🚫 Takip durduruldu. Kargo hâlâ gelmedi. Beklenen sonuç.")
        sys.exit(0)
