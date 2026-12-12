---
title: "Modül 21 — Kontrol listesi"
description: "Rubrikte en az seksen puan için gözlemlenebilir capstone kanıtları."
tags: [capstone, kontrol, rubrik]
level: ileri
duration: 20 dk
---

# Modül 21 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Beş eksenin kanıt yolunu yazarsınız.
    - Toplamın seksenin üstünde olduğunu hesaplarsınız.
    - Eksik ekseni sunum notunda açık bırakırsınız.

## Neden

Capstone, sayfalar bitti diye tamamlanmaz. Tamamlanma, beş eşit eksenin toplamının en az seksen puan olmasıdır. Her eksen yirmi puandır: tasarım, otomasyon, güvenilirlik, güvenlik, anlatı. Kanıtsız işaret, puan değildir.

Destek Talepleri Zekâ Platformu bu listenin ürünüdür. Klasik öncelik yolu ile RAG asistanı ayrı kanıt taşır. Biri diğerinin maddesini kapatmaz. Agent yoksa bu, gizlenen bir eksik değil, ADR'de duran bir karardır.

## Kavram

Tasarım maddesi, problem, iki SLO ve ADR dosyalarıdır. Otomasyon maddesi, kırmızı bir CI örneği ve Git'teki manifestodur. Güvenilirlik maddesi, canary, dilim alarmı ve tatbikat saatidir. Güvenlik maddesi, maske, şema, rota testi ve hukuki tavsiye olmadığını söyleyen karttır. Anlatı maddesi, README, demo ve dürüst sınırdır.

Her maddenin yanında bir yol durur. Yol açılmıyorsa puan yazılmaz. Toplam seksenin üstündeyse çalışma tamamlanmış sayılır. Bir eksen çok düşükse toplam tutsa bile sunum o eksiği söyler. Aritmetik, dört tam eksenin bir boş ekseni ancak sıfır hata ile taşıyabildiğini gösterir.

Pano kutuları demo sırasında açıktır: p95, dilim F1, PSI, token. Klasik seksen milisaniye ile RAG ilk tokenu ayrıdır. Sürüm pinleri vLLM 0.35.0 ve MLflow 3.18.1 için sürüm tablosuna gider.

İleri uzantı bu listeyi uzatmaz. Çekirdek yeşil değilse çok kiracılık veya agent puan istemez. Liste, rubrik dosyasıyla aynı sayıları taşır. İki yerde iki farklı toplam varsa düşük olan esas alınır, ta ki kanıt düzeltene kadar.

Kapanış gününde beş yolu sırayla açın ve her birinin hâlâ aynı commit'te durduğunu kontrol edin. Yollar farklı commit'lere dağılmışsa hangisinin demo'da gösterileceğini seçin ve diğerini 'eski' diye işaretleyin. İşaretsiz eski rapor, yeni takma adın kanıtı gibi okunur. Toplamı bu seçimden sonra hesaplayın. Seçim yapılmadan yazılan seksen, kontrol listesini kapatmaz. Klasik rapor ile RAG raporu bu hesapta ayrı satır olarak kalır. Birini diğerinin klasörüne koymak, listeyi kısa gösterir ve rubrikte iki ekseni birden zayıflatır.

```mermaid
stateDiagram-v2
  [*] --> KanitVar
  KanitVar --> Toplam: "bes eksen"
  Toplam --> Tamam: "en az 80"
  Toplam --> Acik: "eksi anlatilir"
```

Nasıl okunur? Kanıtlar beş eksende toplanır. Toplam en az seksense durum tamamdır. Eksik varsa açık durumda anlatılır, gizlenmez.

![Rubrik, listenin puan halidir](../assets/svg/s21-3-rubrik.svg)

*Şekil. Seksen ve üzeri tamamlanmış sayılır. Eksenler eşit ağırlıktadır.*

## Uygulama

Liste, beş yol ve bir toplam ister.

```python
EKSEN = ("tasarim", "otomasyon", "guvenilirlik", "guvenlik", "anlati")


def tamam_mi(kanit: dict) -> bool:
    if any(e not in kanit for e in EKSEN):
        return False
    degerler = [kanit[e] for e in EKSEN]
    if any(not isinstance(d, int) or d < 0 or d > 20 for d in degerler):
        return False
    return sum(degerler) >= 80
```

Burada `kanit[e]` puan sayısıdır ve her biri için ayrı bir yol sözlükte `e + "_yol"` anahtarıyla durur. Yol boşsa puan da yazılmaz. Öz değerlendirme dosyası bu işlevin girdisidir.

!!! warning "Sık yapılan hata"

    Tek bir demo videosunu beş maddeyi kapatan kanıt sanmak. Video, anlatı ekseninin parçasıdır.

    İki dosyada iki farklı toplam bırakmak. Düşük olan, düzeltilene kadar esas alınır.

!!! tip "Bulutta yapmak"

    Kanıt yolları git bağlantısıdır. Ayrı bir değerlendirme hizmeti şart değildir.

## Kontrol

- [ ] Beş eksenin puanı ve açılan kanıt yolu duruyor.
- [ ] Toplam en az seksen veya eksik eksen sunumda açıkça söyleniyor.
- [ ] Klasik yol ile RAG yolu birbirinin maddesini kapatmıyor.

## Daha fazlası

Sürüm pinleri [sürüm tablosundadır](../ek/surum-tablosu.md). Ağaç capstone dizinindedir.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [labs/17-rag](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/17-rag)
