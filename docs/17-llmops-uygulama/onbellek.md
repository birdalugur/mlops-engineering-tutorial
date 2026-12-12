---
title: "Modül 17.9 — Önbellek ve maliyet"
description: "Anlamsal önbellek, bağlam bütçesi ve küçük modele yönlendirme ile token maliyetini yönetmek."
tags: [llmops, maliyet, onbellek]
level: ileri
duration: 30 dk
---

# Modül 17.9 — Önbellek ve maliyet

!!! abstract "Bu bölümde"

    - Aynı sorunun yeniden üretilmesini önbellekle kesersiniz.
    - Bağlam dilimini bütçe olarak sınırlarsınız.
    - Küçük modeli karşılama işine, büyük modeli kaynaklı cevaba ayırırsınız.

## Neden

Kampanya haftasında aynı iade sorusu binlerce kez soruldu. Her istek tam bağlam ve büyük model ile gitti. Fatura, trafik ile doğrusal büyüdü. Cevapların çoğu aynı politika cümlesiydi. Önbellek olsaydı ilk doğru cevap, sonraki tekrarlarda model çağrısı olmadan dönerdi.

Başka bir ekip her şeyi küçük modele çevirince faithfulness düştü. Maliyet indi, hatalı taahhüt arttı. Yönlendirme, her isteği ucuzlatmak değildir. Karşılama ve sınıf tespiti küçük modele, kaynaklı politika cevabı büyük modele gider. Şekildeki paylar bir örnektir: getirilen bağlam en büyük dilim olabilir. Sizin iziniz gerçek payı söyler.

## Kavram

Tam önbellek, aynı prompt sürümü, aynı indeks damgası ve aynı soru metni için önceki cevabı döndürür. Anahtar bu üçü içerir. Damga değişince anahtar değişir ve eski cevap kendiliğinden düşer. Aksi halde taze politika, bayat cevabın arkasında kalır. Anlamsal önbellek, çok benzeyen soruları aynı cevaba bağlar. Eşik yüksektir. Yanlış isabet, başka müşterinin yanıtını yeni bilete yapıştırır. Destek işinde anlamsal isabet ancak aynı politika başlığı ve aynı damga içinde aranır.

Bağlam bütçesi, getirilen parçaların token tavanıdır. Tavan dolunca en düşük skorlu parça düşer. Tavan, evaldeki faithfulness ile birlikte seçilir. Çok düşük tavan recall'u keser. Çok yüksek tavan maliyeti şişirir. Geçmiş konuşma da bütçeye girer. Sonsuz sohbet geçmişi, asıl politika parçasını bağlamdan iter.

Yönlendirici, isteğin sınıfına göre model seçer. Sınıf tespiti ve temsilciye kısa özet küçük modeldedir. Kaynaklı müşteri cevabı, evalden geçmiş büyük modeldedir. Seçim izde yazılır. Küçük modelin reddettiği veya emin olmadığı istek büyük modele yükselir. Yükseltme bir istisnadır ve oranı izlenir. Oran bire yaklaşırsa küçük model karşılama işini taşımıyor demektir.

KV cache, dikkat anahtar ve değerlerinin tekrar hesaplanmamasıdır ve sunucu tarafındadır. Modül 18 bu belleği anlatır. Uygulama katmanındaki önbellek ise tam cevabı saklar. İkisi toplanır, biri diğerinin yerine geçmez. Bütçe alarmı, ekip anahtarı günlük token tavanını aşınca yeni istekleri kuyruğa alır veya küçük modele sabitler. Sessiz aşım, ay sonu faturasında görünür.

```mermaid
flowchart LR
  A["Soru"] --> B{"Onbellek anahtari"}
  B -->|"vurus"| C["Kayitli cevap"]
  B -->|"kacis"| D["Yonlendirici"]
  D --> E["Kucuk model"]
  D --> F["Buyuk model"]
  F --> G["Anahtari yaz"]
```

Nasıl okunur? Soru önce önbellek anahtarına bakar. Vuruşta kayıtlı cevap döner. Kaçışta yönlendirici küçük veya büyük modeli seçer. Büyük modelin cevabı yeni anahtar olarak yazılır.

![Token maliyeti payları](../assets/svg/s17-5-maliyet-token.svg)

*Şekil. Örnek paylarda getirilen bağlam yarıdan büyüktür. Önbellek bu dilimi tekrar tekrar satın almamayı sağlar.*

## Uygulama

Anahtar, damga değişince değişir. Aşağıdaki işlev üç alanı birleştirir.

```python
def onbellek_anahtari(soru: str, prompt_surum: str, indeks: str) -> str:
    normalize = " ".join(soru.lower().split())
    return f"{prompt_surum}|{indeks}|{normalize}"
```

Üretimde bu anahtar bir anahtar-değer deposuna gider. Değer, kaynak kimliklerini de taşır. Damga kısmı eksikse işlev çağrılmaz. Anlamsal arama ancak tam anahtar kaçırdıysa ve başlık filtresi aynıysa çalışır. Yönlendirici sınıfı `karsilama` ise küçük model, `politika` ise büyük model seçilir ve seçim span'e yazılır.

!!! warning "Sık yapılan hata"

    İndeks damgasını önbellek anahtarına koymamak. Politika değişince eski cevap taze sayfanın önüne geçer.

    Anlamsal eşiği gevşetip başka başlığın cevabını yapıştırmak. Benzer cümle, aynı taahhüt demek değildir.

!!! tip "Bulutta yapmak"

    Yönetilen bir önbellek veya yönlendirici gecikmeyi düşürebilir. Anahtarın hangi sürümleri içerdiği ve hangi sınıfın büyük modele çıktığı sizin maliyet kaydınızdadır. Bulut faturası bu ayrımı kendiliğinden kurmaz.

## Kontrol

- [ ] Aynı soru, aynı damgada ikinci kez model çağrısı yapmıyor.
- [ ] Damga değişince eski anahtar cevap döndürmüyor.
- [ ] Karşılama ve politika sınıfları farklı model kimliği taşıyor.

## Daha fazlası

Sunucu tarafındaki KV cache ve birim maliyet Modül 18'de açılır.

- [MLflow GenAI](https://mlflow.org/docs/latest/genai/)
- [OpenTelemetry GenAI](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
