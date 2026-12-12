---
title: "Modül 01 — Lab"
description: "Notebook düzeyindeki bir projeyi Level 0 diye çözümlemek ve backlog çıkarmak."
tags: [lab, olgunluk]
level: giris
duration: 40 dk
---

# Lab — Level 0 çözümlemesi

Bu lab model eğitmez. Örnek bir notebook projesini dört döngüye göre tarar ve yapılacaklar listesi çıkarır. Liste, capstone design doc'unun ilk sayfasıdır.

!!! abstract "Bu bölümde"
    - Baseline'ı çalıştırmak
    - Dört hayırın hangisi olduğunu yazmak
    - Backlog'u halkalara bölmek

## Neden

Olgunluk konuşması soyut kalınca herkes kendini Level 2 sanır. Çalışan bir baseline'ın yanında "registry yok, alarm yok" yazınca seviye tartışması biter. Bu lab o yazıyı üretir.

## Kavram

Level 0 projesi şunları yapar: tek betik, yerel dosya, elle çalıştırma, skorun terminale yazılması. Capstone başlangıcı tam olarak budur. Kural tabanlı öncelik, acil sınıfı anahtar sözcükle yakalar. Bu, utanılacak bir model değildir. Döngüsü kurulacak bir baseline'dır. Sonraki modüller onu run'a, kapıya ve servise bağlar.

```mermaid
flowchart TD
  A["Baseline calisir"] --> B["Halkalari isaretle"]
  B --> C["Ilk hayir seviyedir"]
  C --> D["Backlog"]
```

Nasıl okunur? Çalışan kod, analizin girdisidir. Çıktı, bir sonraki modülün iş listesidir.

![Sculley kutuları](../assets/svg/s01-1-sculley.svg)

*Şekil. Baseline yalnızca soldaki kutudadır. Sağdaki kutular backlog'dur.*

## Uygulama

```bash
python capstone/starter/demo.py
python -m pytest -q capstone/starter/tests labs/02-temeller/tests
```

Sonra bir dosyaya, örneğin kendi notuna, şunları yaz:

```text
Seviye: 0
Hayirlar:
- tek komutla egitim yok, betik elle
- registry alias yok
- veri kapisi yok
- alarm yok
Backlog:
- Modül 02 paketi
- Modül 03 design doc
- Modül 06 run
- Modül 12 alarm
```

Beklenen gözlem: demo bir öncelik ve bir bağlam cümlesi basar. Testler geçer. Seviye cümlesi "0, çünkü alias yok" diye biter. "Çünkü Kubernetes yok" diye bitmez.

!!! warning "Sık yapılan hata"
    Baseline'ı zayıf diye silip döngüyü ertelemek. İkinci hata, backlog'u yirmi araca çevirmektir. Backlog halkadır.

!!! tip "Bulutta yapmak"
    Aynı betik bir notebook servisinde de çalışır. Seviye değişmez. Seviye, betiğin nerede durduğuna değil, hangi kapının olduğuna bağlıdır.

## Kontrol

- [ ] Demo komutu çalıştı
- [ ] Seviyeyi ilk hayırla yazdım
- [ ] Backlog en az dört halka içeriyor

## Daha fazlası

- [Olgunluk](olgunluk.md)
- [Capstone](../21-capstone/index.md)
- [Başlangıç kodu](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone/starter)
