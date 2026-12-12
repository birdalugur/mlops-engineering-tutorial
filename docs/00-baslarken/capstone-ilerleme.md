---
title: "Modül 00.5 — Capstone ilerlemesi"
description: "Destek talepleri projesine her modülün hangi artefaktı eklediği."
tags: [capstone, ilerleme]
level: giris
duration: 25 dk
---

# Capstone ilerlemesi

Capstone son haftanın sürprizi değildir. Her modül ona bir dosya, bir karar ya da bir kapı ekler. Eklenmeyen parça, rubrikte boş eksen olarak geri döner.

!!! abstract "Bu bölümde"
    - İki ürün: öncelik modeli ve bilgi tabanı asistanı
    - Modüllerin bıraktığı artefaktlar
    - 80 puan eşiği

## Neden

Ekipler final haftasında "uçtan uca demo" ister. O hafta veri sözleşmesi, imza ve alarm aynı anda yazılmaz. Yazılmaya çalışılınca demo bir notebook ve bir slayt olur. Bu kurs, artefaktı modülün labıyla birlikte biriktirir. Capstone dizini o birikimin adresidir.

## Kavram

Proje, destek taleplerini iki yüzden işler. Klasik model, önceliği ve çözüm süresini tahmin eder. RAG asistanı, onaylanmış yardım maddelerinden cevap taslağı çıkarır. İkisi aynı olay kaydına bakar, aynı izleme panosunda durur ve aynı Git deposundan yayınlanır. Alternatif temalar (sahtekârlık, talep tahmini) aynı iskelete oturur. Tema değişirse sözleşme ve metrik değişir, döngü değişmez.

İlerleme şöyle birikir. Modül 03 design doc ve ADR yazar. 04 veri kapısını, 05 özellik tanımını, 06 run izini, 07 DAG'ı, 08 registry kaydını, 09 CI'yı, 10 servisi, 12 alarmı, 14 model kartını ekler. 17 eval setini, 18 gateway bütçesini ekler. 21 bunları tek rubrikte toplar.

```mermaid
flowchart LR
  A["Design doc"] --> B["Veri kapisi"]
  B --> C["Run ve DAG"]
  C --> D["Servis"]
  D --> E["Alarm"]
  E --> F["Eval ve kart"]
```

Nasıl okunur? Oklar zaman sırasıdır. Servis, kapıdan önce gelirse demo çalışır ve denetim düşer.

![Capstone kilometre taşları](../assets/svg/s21-2-milestone.svg)

*Şekil. Beş taş. Her taş bir modül grubuna bağlıdır.*

![Rubrik radarı](../assets/svg/s21-3-rubrik.svg)

*Şekil. Tasarım, otomasyon, güvenilirlik, güvenlik ve anlatı. Eşik her eksende dörttür.*

## Uygulama

İskeleti bugün çalıştır:

```bash
python capstone/starter/demo.py
python -m pytest -q capstone/starter/tests
```

Çıktı bir öncelik ve bir bağlam cümlesidir. Bu, Level 0 ile Level 1 arasındaki çizgidir. Çizgiyi geçen şey, aynı fonksiyonun registry'deki bir sürüme ve bir sağlık ucuna bağlanmasıdır.

İlerleme cetvelini `capstone/ILERLEME.md` diye kendin açabilirsin. Depo bu dosyayı zorunlu tutmaz. Zorunlu olan, rubrikteki beş eksenin her birinde en az bir kanıttır. Kanıt, çalışan komut veya yazılmış runbook'tur.

!!! warning "Sık yapılan hata"
    RAG kısmını klasik model bitmeden "daha heyecanlı" diye öne almak. İkinci hata, rubriği sunum günü okumaktır. Eşik 80 puandır ve eksikler erken görünür.

!!! tip "Bulutta yapmak"
    Demo'yu bir sanal makinede açacaksan aynı `demo.py` yeter. Yönetilen vektör veritabanı 17. modüle kadar gerekmez. Kelime kesişimi, sözleşmeyi öğretir.

## Kontrol

- [ ] `demo.py` bir öncelik basıyor
- [ ] İki ürünü iş cümlesiyle ayırabiliyorum
- [ ] Hangi modülün hangi artefaktı eklediğini üç örnekle söyleyebiliyorum

## Daha fazlası

- [Capstone modülü](../21-capstone/index.md)
- [Rubrik](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/capstone/rubric.md)
- [Design doc şablonu](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/ml-design-doc.md)
