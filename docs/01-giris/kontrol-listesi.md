---
title: "Modül 01 — Kontrol listesi"
description: "Giriş modülünün tamamlanması: seviye gerekçesi ve döngü dili."
tags: [kontrol, olgunluk]
level: giris
duration: 15 dk
---

# Kontrol listesi — Modül 01

Modül bittiğinde bir projenin olgunluk seviyesini gerekçesiyle söyleyebilirsin. Gerekçe, kurulu araç değil, kapalı veya açık döngüdür.

!!! abstract "Bu bölümde"
    - Tamamlanma cümlesi
    - Backlog'un capstone'a taşınması
    - Sonraki modülün neyi varsaydığı

## Neden

Seviye etiketi, CV cümlesi diye yapıştırılırsa mülakatta dağılır. Dağıtan soru "alias değişince ne olur" sorusudur. Bu liste, o soruya şimdiden bir cevap bırakır: Level 0'da hiçbir şey olmaz, çünkü alias yoktur.

## Kavram

Tamamlanmış sayılmanın kanıtı bir paragraftır. Paragrafta proje, ilk hayır ve dört döngüden hangisinin açık olduğu yazar. Capstone bu paragrafı design doc'un "bugünkü durum" bölümüne taşır. Modül 02, paragrafın "paket yok" cümlesini kapatır.

```mermaid
stateDiagram-v2
  [*] --> Level0
  Level0 --> Level1: egitim hatti ve kayit
  Level1 --> Level2: test, yayin, izleme
  Level2 --> Platform: self-service ve eval
```

Nasıl okunur? Durumlar araç değil, yetenektir. Okun üstündeki yazı, kapanan döngüdür.

![Olgunluk](../assets/svg/s01-3-olgunluk.svg)

*Şekil. Bulunduğun basamağı işaretle. Üst basamak bu haftanın hedefi olmak zorunda değildir.*

![Roller](../assets/svg/s01-4-roller.svg)

*Şekil. Seviye yükselirken hesap veren rol netleşir.*

## Uygulama

Paragrafı yaz ve lab notunun yanına koy:

```text
Capstone baseline Level 0'dadir.
Egitim tekrarlanabilir paket degildir, alarm yoktur,
registry alias yoktur. Ilk is paket ve design doc'tur.
```

!!! warning "Sık yapılan hata"
    Paragrafı araç listesiyle doldurmak. İkinci hata, seviyeyi utanılacak bir not sanmaktır. Level 0, doğru teşhistir.

!!! tip "Bulutta yapmak"
    Şirketindeki gerçek projeye aynı paragrafı yaz. Capstone'dan daha değerli portfolyo malzemesi olabilir. Gizli veri yazma.

## Kontrol

- [ ] Dört döngüyü adlarıyla ayırıyorum
- [ ] Sculley kutusunu üretim halkalarıyla anlatıyorum
- [ ] Bir projenin seviyesini ilk hayırla yazdım
- [ ] Rollerden hesap vereni söyleyebiliyorum
- [ ] LLMOps'ta değişen ve değişmeyen birer şey biliyorum

## Daha fazlası

- [Modül 02](../02-temeller/index.md)
- [Lab](lab.md)
- [Sözlük](../ek/sozluk.md)
