---
title: "Ek-D — Okuma listesi"
description: "Kitaplar, kurslar ve bu müfredatın dayandığı makaleler."
tags: [ek]
level: giris
duration: 20 dk
---

# Okuma listesi

Liste uzundur diye hepsini bitirmek gerekmez. Her modül kendi sayfasında iki bağlantı bırakır. Burası, o bağlantıların dayandığı çekirdek raflardır.

!!! abstract "Bu bölümde"
    - Üç kitap
    - İki kurs
    - Üç makale

## Neden

İkinci el blog, sürüm ve yasa tarihini karıştırır. Çekirdek raf, kavramı araçtan ayırır. Araç belgesi, o kavramın o sürümdeki karşılığıdır. İkisini aynı rafta saymak, okuru yorar ve yanlışa götürür.

## Kavram

Chip Huyen'in Designing Machine Learning Systems kitabı, gereksinim ve mimari desenlerin dilidir. Modül 03 oradan beslenir. Andriy Burkov'un Machine Learning Engineering kitabı, üretim ayrıntısına daha yakındır. Reliable Machine Learning (O'Reilly'deki SRE tadındaki derleme) olay ve izleme dili için okunur. İsimler raftır. Baskı değişebilir. Sayfa numarası ezberlenmez.

Kurs olarak DataTalks.Club MLOps Zoomcamp, lab sırası için canlı bir referanstır. Made With ML, paket ve deney disiplini için tamamlar. Bu depo onların yerine geçmez. Onların üstüne platform, uyum ve LLMOps katmanını Türkçe bağlar.

Makaleler: Hidden Technical Debt in Machine Learning Systems. The ML Test Score (Google). Rules of Machine Learning (Google). Üçü de araç önermez. Borç, test ve kural önerir.

```mermaid
flowchart LR
  A["Kitap"] --> B["Kavram"]
  C["Arac belgesi"] --> D["Surum"]
  B --> E["Bu kurs"]
  D --> E
```

Nasıl okunur? Kitap kavramı, belge sürümü taşır. Kurs ikisini modülde birleştirir.

![Olgunluk](../assets/svg/s01-3-olgunluk.svg)

*Şekil. Okuma da olgunluk basamağıdır. Level 0 iken platform kitabı erken gelir.*

## Uygulama

Bir ay için tek kitap, tek makale seç.

```text
Ay 1: Hidden Technical Debt + Modül 01
Ay 2: Designing ML Systems icinden gereksinim bolumu + Modül 03
```

!!! warning "Sık yapılan hata"
    Listeyi koleksiyon diye biriktirip hiç bitirmemek. İkinci hata, blogdaki sürüm tablosunu bu depodakinin önüne koymaktır.

!!! tip "Bulutta yapmak"
    Bulutun kendi MLOps rehberi, o bulutun ürün adlarıyla yazılmıştır. Kavramı buradan, ürün adını oradan okursun. İkisini karıştırınca tasarım belgen reklam metnine döner.

## Kontrol

- [ ] Bir kitap ve bir makale seçtim
- [ ] Araç belgesi ile kavram kitabını ayırıyorum
- [ ] Zoomcamp'in bu kursun yerine geçmediğini biliyorum

## Daha fazlası

- [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)
- [Made With ML](https://madewithml.com/)
- [Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)
