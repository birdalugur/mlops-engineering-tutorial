---
title: "Modül 01.4 — Roller ve RACI"
description: "Veri mühendisi, veri bilimci, ML engineer, MLOps ve platform arasındaki devir."
tags: [rol, raci]
level: giris
duration: 30 dk
---

# Roller ve RACI

MLOps, komşu rollerin işini yutmaz. Kesişir. Kesişim yazılmazsa model kimseye ait olmaz. RACI, Responsible, Accountable, Consulted, Informed kısaltmasıdır: yapan, hesap veren, danışılan, haberdar edilen.

!!! abstract "Bu bölümde"
    - Altı rolün odağı
    - Devir anında kalan artefakt
    - Küçük ekipte rol birleşince neyin hâlâ ayrı durduğu

## Neden

Bir model üretimde bozuldu. Veri bilimci "servis bende değil" dedi. Platform "model bende değil" dedi. Olay kaydı iki saat sahip aradı. Sahip, RACI'de Accountable satırıdır. O satır boşsa araçların hepsi yerinde olabilir.

## Kavram

Veri mühendisi, kaynağı ve tabloyu güvenilir tutar. Veri bilimci, problemi ve deneyi yürütür. ML engineer, modeli ürüne uygun eğitir ve servis kodunu yazar. MLOps, hattı, registry'yi, yayını ve izlemeyi otomatikleştirir. Platform mühendisi, aynı yolu birçok ekibe self-service verir. SRE, hata bütçesini ve nöbeti tutar. LLMOps, bu listenin eval, prompt ve GPU servis genişlemesidir.

Küçük ekipte bir kişi üç şapka takar. Şapkalar dursa da artefaktlar ayrı durur. Deney kaydı, servis deposu ve alarm runbook'u aynı dosyada erimez. Devir, notebook linki değil, run kimliği, veri sürümü ve model kartıdır.

```mermaid
sequenceDiagram
  participant DS as Veri bilimci
  participant MLE as ML engineer
  participant OPS as MLOps
  DS->>MLE: run, metrik, kart taslagi
  MLE->>OPS: imaj, sozlesme, test
  OPS->>DS: canli dilim raporu
```

Nasıl okunur? Oklar dosya taşır, söz taşımaz. Geri ok, canlı raporun deneyi değiştirmesidir.

![Roller](../assets/svg/s01-4-roller.svg)

*Şekil. Solda modeli üretenler, sağda sistemi işletenler. MLOps sağdadır ve sola sözleşmeyle bakar.*

## Uygulama

Dört satırlık bir RACI yeter:

```text
Veri sozlesmesi     DE yapar, DS danisilir, MLOps haberdar
Egitim kodu         MLE yapar, DS hesap verir
Yayin               MLOps yapar, MLE danisilir
Alarm               SRE veya MLOps hesap verir
```

Capstone'da bu dört satırı tek kişi doldurabilir. Yine de satırlar ayrı yazılır. Mülakatta "kim hesap verir" sorusu bu tabloyu sorar.

!!! warning "Sık yapılan hata"
    MLOps'u "Kubernetes bilen veri bilimci" diye işe almak ve veri sözleşmesini kimseye vermemek. İkinci hata, RACI'yi on sayfa yapmak ve kimsenin okumamasıdır. Dört satır yaşar.

!!! tip "Bulutta yapmak"
    Yönetilen platform, Responsible sütununu kısmen satın alır. Accountable sütunu satın alınmaz. O sütun şirket içinde kalır.

## Kontrol

- [ ] Dört iş için hesap veren rolü söyleyebiliyorum
- [ ] Devir artefaktını üç örnekle sayıyorum
- [ ] Küçük ekipte şapka birleşince dosyanın neden ayrıldığını biliyorum

## Daha fazlası

- [Kariyer rolleri](../20-kariyer/roller.md)
- [Platform ekibi](../15-platform/organizasyon.md)
- [Sözlük](../ek/sozluk.md)
