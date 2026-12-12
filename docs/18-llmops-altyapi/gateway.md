---
title: "Modül 18.7 — LLM Gateway"
description: "Yönlendirme, yedek, hız sınırı ve bütçeyi tek bir LLM kapısında toplamak."
tags: [llmops, gateway, litellm]
level: ileri
duration: 30 dk
---

# Modül 18.7 — LLM Gateway

!!! abstract "Bu bölümde"

    - Ekip anahtarını ve bütçeyi gateway'de tutarsınız.
    - Birincil model düşünce yedek rotayı tanımlarsınız.
    - Sağlayıcı ve kendi barındırdığınız ucu aynı şemada konuşturursunuz.

## Neden

Üç ekip aynı sağlayıcı anahtarını ortam değişkenine kopyaladı. Biri yük testi yapınca aylık kota bitti, destek asistanı 429 almaya başladı. Kimse hangi ekibin yaktığını o gün göremedi. Anahtar, kod deposunda da iz bırakmıştı.

Gateway bu dağılmayı tek kapıya çeker. LiteLLM, Envoy AI Gateway, Kong ve Portkey bu iş için anılan ürünlerdir. Seçim, ekip anahtarı, bütçe, hız sınırı ve yedek rota özelliklerine bakarak yapılır. Destek platformunda asistan bir ekip anahtarı, laboratuvar başka bir anahtardır. İkisinin bütçesi karışmaz.

## Kavram

Gateway, istemcinin gördüğü OpenAI uyumlu uçtur. Arkasında kendi vLLM replikanız veya bir sağlayıcı olabilir. İstemci hedefi bilmez. Rota, iş sınıfına göre seçilir. Politika cevabı pinlenmiş kendi modelinize, kısa özet daha küçük bir modele gidebilir. Rota tablosu Git'te durur. Konsoldan sessiz değiştirilen rota, eval'siz yayın olur.

Yedek rota, birincil 5xx veya zaman aşımında devreye girer. Yedek de aynı şema denetiminden geçer. Düşük faithfulness yedek tetiklemez. O durumda Modül 17'deki ret davranışı çalışır. Hız sınırı, saniye başına istek ve günlük token olarak yazılır. Aşım 429 ve net bir hata kodu döner. Sonsuz kuyruk, temsilci ekranını dondurur.

Bütçe, ekip anahtarı başına token tavanıdır. Tavan dolunca o anahtar durur, diğer ekip çalışmaya devam eder. Uyarı, tavanın yüzde sekseninde gider. Günlük, anahtar kimliği ve token sayısını yazar, ham promptu yazmaz. Sağlayıcı anahtarı gateway'in gizli deposundadır. İstemciye dağıtılan anahtar, iç anahtardan farklıdır ve iptal edilebilir.

Çoklu sağlayıcı, aynı şema arkasında OpenAI, Anthropic veya açık model tutmaktır. Sözleşme değişirse gateway uyarlar, uygulama kodu durur. Veri egemenliği kuralı, bazı kiracıların yalnızca kendi bölgesindeki uca gideceğini rotada sabitler. Bu kural hukuki tavsiye değildir. İşletim karşılığı, rotanın dış sağlayıcıya düşmemesidir.

```mermaid
sequenceDiagram
  participant Ekip as "Ekip anahtari"
  participant Gw as "Gateway"
  participant Bir as "Birincil vLLM"
  participant Yed as "Yedek"
  Ekip->>Gw: "Istemi"
  Gw->>Bir: "Rota"
  Bir-->>Gw: "Zaman asimi"
  Gw->>Yed: "Yedek rota"
  Yed-->>Ekip: "Sema denetimli cevap"
```

Nasıl okunur? Ekip anahtarı gateway'e gelir. Birincil zaman aşımına düşünce yedek rota çalışır. Kullanıcıya dönen cevap, şema denetiminden geçmiş olandır.

![API ve kendi barındırma maliyeti](../assets/svg/s18-4-breakeven.svg)

*Şekil. Gateway, iki yolu aynı bütçe kapısında tutar. Çubuklar göreli aylık maliyettir.*

## Uygulama

Rota tablosu küçük bir sözlüktür. Kiracı `bolge-ici` ise dış sağlayıcı seçilmez.

```python
ROTA = {
    "politika": "vllm-yerel",
    "ozet": "kucuk-model",
}


def hedef(sinif: str, kiraci: str) -> str:
    if kiraci == "bolge-ici":
        return "vllm-yerel"
    return ROTA[sinif]
```

LiteLLM veya seçtiğiniz gateway bu tabloyu uygular. Anahtar deposu ortam dosyası değildir. Bütçe sayacı Prometheus metriği olarak ekip etiketini taşır. 429 oranı bu etikette alarm olur.

!!! warning "Sık yapılan hata"

    Sağlayıcı anahtarını uygulama dağıtımına koymak. Sızıntı, tüm ekiplerin kotasını tek anahtarda toplar.

    Yedek rotayı şema denetiminden muaf tutmak. Zaman aşımı kurtulur, hatalı taahhüt kalır.

!!! tip "Bulutta yapmak"

    Yönetilen bir AI gateway anahtar ve bütçe ekranını hazır verebilir. Hangi kiracının bölge içinde kalacağı ve hangi sınıfın hangi modele gideceği sizin rota kaydınızdadır.

## Kontrol

- [ ] İki ekip anahtarının token sayacı ayrı görünüyor.
- [ ] Birincil zaman aşımında yedek rota çalışıyor ve şema denetimi duruyor.
- [ ] Bölge içi kiracı dış sağlayıcıya düşmüyor.

## Daha fazlası

LiteLLM rota modeli resmi belgededir. Sürüm pinleri tablodadır.

- [LiteLLM](https://docs.litellm.ai/docs/)
- [vLLM 0.35.0](https://docs.vllm.ai/en/v0.35.0/)
