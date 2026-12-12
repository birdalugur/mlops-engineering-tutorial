---
title: "Modül 19.8 — Maliyet"
description: "Agent çalıştırmasının adım maliyetini bütçe tavanı ve model yönlendirmesiyle sınırlamak."
tags: [agentops, maliyet, butce]
level: ileri
duration: 25 dk
---

# Modül 19.8 — Maliyet

!!! abstract "Bu bölümde"

    - Maliyeti görev ve adım bazında yazarsınız.
    - Pahalı modeli her adıma vermezsiniz.
    - Tavan dolunca yeni model çağrısını kesersiniz.

## Neden

Araştırma agent'ı her adımda en büyük modeli çağırdı. Adımların çoğu araç seçimiydi ve küçük modelle de şema tutuyordu. Günlük bütçe öğleden önce bitti, politika asistanı aynı anahtarı paylaştığı için 429 aldı. Yönlendirme ve ayrı anahtar olsaydı araştırma kendi tavanında durur, asistan ayakta kalırdı.

İkinci sürpriz, döngünün maliyet panosunda tek bir 'agent' kalemi olmasıydı. Hangi görevin yaktığı yoktu. Ekip modeli küçültmeyi konuştu, halbuki tek bir görev sınırsız tekrar yapmıştı. Adım maliyeti görünce konuşma tavan ve döngü alarmına döndü.

## Kavram

Bir çalıştırmanın maliyeti, adımların token toplamı artı araçların dış çağrı ücretidir. Ücret yoksa da süre ve çağrı sayısı yazılır. Bütçe, görev açılırken ayrılır. Yüzde seksen uyarır, yüzde yüz yeni model çağrısını keser. Kesince görev `durdu` olur ve kısmi trajectory kayda geçer. Kısmi kayıt, sessizce sürdürüp faturayı aşmaktan daha değerlidir.

Yönlendirme, adım türüne göre model seçer. Araç seçimi ve özet küçük modeldedir. Müşteriye gidecek kaynaklı cümle, eval'den geçmiş modeldedir ve çoğu zaman agent'ın değil RAG asistanının işidir. Agent o cümleyi yeniden üretiyorsa iki kez ödeme yapılır. Tasarım, son cümleyi asistanın şablonuna bırakır.

Anahtarlar ayrılır. Araştırma, üretim asistanı ve eval ayrı bütçe taşır. Ortak anahtar, bir denemenin üretimi susturmasıdır. Rapor, görev türü kırılımında günlük token ve durdurulan görev sayısını gösterir. Durdurulan sayı ani yükselirse ya tavan dardır ya döngü vardır. İkisi farklı alarmdır.

Başabaş konuşması Modül 18'deki birim maliyetle birleşir. Agent tokenı, RAG tokenından ayrı satırdır. İkisini tek 'LLM gideri' yapmak, hangi ürünün büyüdüğünü gizler. Destek platformunun maliyet sayfası bu ayrımı capstone'da da korur.

```mermaid
flowchart LR
  A["Adim turu"] --> B{"Musteri cumlesi mi?"}
  B -->|"hayir"| C["Kucuk model"]
  B -->|"evet"| D["Evalden gecmis model"]
  C --> E["Butce sayaci"]
  D --> E
  E --> F{"Tavan"}
  F -->|"dolu"| G["Kosu durur"]
```

Nasıl okunur? Adım türü müşteri cümlesi değilse küçük modele gider. Müşteri cümlesi eval'den geçmiş modele gider. İkisi de bütçe sayacına yazılır. Tavan dolunca koşu durur.

![Maliyet, trajectory'nin her satırında görünür](../assets/svg/s19-3-trajectory.svg)

*Şekil. Yanlış araç hem başarıyı hem tokenı bozar. Tablo, gizli bir döngüyü de ele verir.*

## Uygulama

Sayaç, tavanı aşan adımı çağırmaz.

```python
def adim_izinli(harcanan: int, adim_token: int, tavan: int) -> bool:
    return harcanan + adim_token <= tavan
```

Yanlış dönüşte çalışan modeli çağırmaz, görevi `durdu` yazar. Küçük model ile büyük model ayrı sayaçlarda da izlenir ki yönlendirme gerçekten çalışıyor mu görülsün. Araştırma anahtarı asistan anahtarından farklı bir ortam gizlisidir.

!!! warning "Sık yapılan hata"

    Her adımda en büyük modeli çağırmak. Araç seçimi, müşteri cümlesiyle aynı faturayı hak etmez.

    Agent ve asistanı aynı bütçe anahtarına koymak. Bir döngü, politika cevaplarını susturur.

!!! tip "Bulutta yapmak"

    Gateway bütçesi bu tavanın uygulandığı yerdir. Hangi adımın küçük modele gideceği sizin yönlendirme kaydınızdadır.

## Kontrol

- [ ] Tavan dolunca yeni model çağrısı olmuyor ve görev durdu yazıyor.
- [ ] Araştırma ile asistanın token sayacı ayrı.
- [ ] Araç seçimi adımı küçük model kimliği taşıyor.

## Daha fazlası

Bütçe kapısı Modül 18 gateway ile aynı ürün olabilir.

- [LiteLLM](https://docs.litellm.ai/docs/)
- [OpenTelemetry GenAI](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
