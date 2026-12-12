---
title: "Karşılaştırma — LLM gözlemlenebilirliği"
description: "MLflow tracing, Langfuse, LangSmith, Phoenix."
tags: [ek]
level: giris
duration: 20 dk
---

# LLM gözlemlenebilirliği

Karşılaştırma, kazanan ilan etmez. Ekibin olgunluğu, veri yerleşimi ve nöbet yüküne göre birincil aracı seçtirir. Bu kurstaki birincil araç, laboratuvarın tekrarlanabilir olması için seçilmiştir. Şirketin aracı farklı olabilir. Kayıt yerinin tek olması koşulu değişmez.

!!! abstract "Bu bölümde"
    - Seçim eksenleri
    - Bu kurstaki birincil ve alternatif
    - Geçişte sabit kalan sözleşmeler

## Neden

Üç aracı birden "denemek" altı ay sürer ve hiçbiri üretim kaydı olmaz. Eksenleri yazınca deneme iki haftaya iner. Eksenler şunlardır: açık kaynak mı yönetilen mi, Kubernetes şart mı, ekip Python ile mi yaşıyor, veri hangi bölgede durmak zorunda, kim nöbet tutuyor.

## Kavram

MLflow tracing, Langfuse, LangSmith, Phoenix. Birincil araç derslerde kodla gösterilir. Alternatif, aynı sözleşmeyi başka üründe araman için adlandırılır. Sözleşme, aracın kendisi değildir. Deneyde sözleşme run kimliği, parametre, metrik ve veri sürümüdür. Orkestrasyonda sözleşme idempotent görev ve kalite kapısıdır. Serving'de sözleşme sağlık ucu, şema ve geri almadır. Feature Store'da sözleşme point-in-time birleşimdir. Vektör depoda sözleşme parça, gömü modeli ve yeniden indekslemedir. LLM izinde sözleşme span, token maliyeti ve eval kimliğidir.

```mermaid
flowchart TD
  A["Eksenleri yaz"] --> B["Birincil sec"]
  B --> C["Alternatifi adlandir"]
  C --> D["Sozlesmeyi sabit tut"]
```

Nasıl okunur? Araç değişebilir. Dördüncü kutu değişmez. Değişirse karşılaştırma değil, yeni ürün icat etmiş olursun.

![LLM gözlemlenebilirliği görseli](../../assets/svg/s17-3-eval-radar.svg)

*Şekil. LLM gözlemlenebilirliği kararında kullanılan görsel özet.*

## Uygulama

Beş satırlık karar notu:

```text
Kategori: LLM gözlemlenebilirliği
Birincil: kurs labi
Alternatif: ekip standardi
Veri bolgesi: EU veya Kanada
Nobet: platform
```

Not, ADR şablonuna yapışır. ADR'siz araç değişikliği, bir sonraki kişi için sürprizdir.

!!! warning "Sık yapılan hata"
    Karşılaştırmayı yıldız sayısı ve GitHub trendiyle bitirmek. İkinci hata, iki aracı aynı anda kayıt yeri yapmaktır.

!!! tip "Bulutta yapmak"
    Yönetilen karşılık, nöbet satırını kısaltır. Çıkış maliyeti ve bölge kilidi ADR'ye yazılır. Yazılmazsa bir yıl sonra taşınamazsın.

## Kontrol

- [ ] Beş eksenden üçünü bu kategori için doldurdum
- [ ] Birincil ve alternatifi adlandırdım
- [ ] Araç değişince hangi sözleşmenin durduğunu biliyorum

## Daha fazlası

- [Dizin](index.md)
- [Sürüm tablosu](../surum-tablosu.md)
- [ADR şablonu](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/adr.md)
