---
title: "Ek-E — Şablonlar"
description: "Design doc, ADR, model card, runbook, post-mortem ve üretim listesi."
tags: [ek]
level: giris
duration: 20 dk
---

# Şablonlar

Şablon, boş sayfa korkusunu keser. İçini doldurmayan şablon, belge değildir. Bu depodaki altı dosya Türkçedir ve capstone rubriğine bağlanır.

!!! abstract "Bu bölümde"
    - Hangi şablonun hangi modülde doldurulduğu
    - Şablonun kanıt sayıldığı yer
    - Boş başlığın neden puan getirmediği

## Neden

Her ekip kendi başlığını icat edince denetçi altı belgeyi altı dilde okur. Ortak başlık, eksik bölümü görünür kılar. "Etik" başlığı boşsa boş olduğu anlaşılır. Başlık yoksa yokluğu gizlenir.

## Kavram

Design doc problemi, metriği, veriyi, mimariyi ve açığı sorar. ADR tek kararı kilitler. Model card amacı, veriyi, metriği, sınırı ve operasyonu yazar. Runbook belirtiyle başlar, kahramanlıkla değil. Post-mortem suçlamadan zaman çizgisi tutar. Üretim listesi, yayından önce kutuları sayar.

```mermaid
flowchart LR
  A["Design doc"] --> B["ADR"]
  B --> C["Model card"]
  C --> D["Runbook"]
  D --> E["Post-mortem"]
```

Nasıl okunur? Soldan sağa belgenin ömrü uzar. Post-mortem, ancak olay olursa dolar. Diğerleri olaydan önce dolar.

![Design doc iskeleti](../assets/svg/s03-3-design-doc.svg)

*Şekil. Design doc'un altı bloğu. Şablon aynı blokları sorar.*

## Dosyalar

- [ML Design Doc](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/ml-design-doc.md)
- [ADR](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/adr.md)
- [Model card](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/model-card.md)
- [Runbook](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/runbook.md)
- [Post-mortem](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/postmortem.md)
- [Üretim listesi](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/prod-readiness.md)

## Uygulama

Capstone için design doc'u kopyala ve problemi destek talebi yap. Boş başlık bırakma. Bilmiyorsan "bilinmiyor, Modül 12'de kapanacak" yaz.

```bash
cp templates/ml-design-doc.md capstone/starter/DESIGN.md
```

!!! warning "Sık yapılan hata"
    Şablonu logo ve kapakla süsleyip metriği boş bırakmak. İkinci hata, ADR'yi toplantı tutanağına çevirmektir. ADR tek karar içindir.

!!! tip "Bulutta yapmak"
    İç wiki aynı başlıkları kullanabilir. Depodaki dosya, incelemenin kanıtıdır. Wiki, duyurudur.

## Kontrol

- [ ] Altı şablonun işini ayırabiliyorum
- [ ] Design doc'ta boş başlık bırakmayacağım
- [ ] Runbook'un belirtiyle başladığını biliyorum

## Daha fazlası

- [Modül 03](../03-sistem-tasarimi/design-doc.md)
- [Modül 08 model card](../08-registry-paketleme/model-card.md)
- [Rubrik](../21-capstone/rubrik.md)
