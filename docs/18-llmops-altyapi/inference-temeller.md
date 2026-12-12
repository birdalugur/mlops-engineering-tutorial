---
title: "Modül 18.1 — Inference temelleri"
description: "Prefill, decode, KV cache, continuous batching ve prefix caching kavramlarını işletime bağlamak."
tags: [llmops, inference, kv-cache]
level: ileri
duration: 35 dk
---

# Modül 18.1 — Inference temelleri

!!! abstract "Bu bölümde"

    - Prefill ile decode'un hangi kaynağı tükettiğini ayırırsınız.
    - KV cache bellek payını eşzamanlı istek sayısıyla okursunuz.
    - Continuous batching ve prefix caching'in kuyruğa etkisini anlatırsınız.

## Neden

Uzun runbook bağlamı eklenince GPU belleği doldu ve sunucu istek reddetmeye başladı. Ağırlık dosyasının boyu değişmemişti. Büyüyen, her eşzamanlı isteğin attention anahtar ve değer önbelleğiydi. Şekildeki göreli pay örnektir: uzun eşzamanlı isteklerde KV cache baskın olabilir. Ekip ağırlığı bir kez daha indirdi, red devam etti.

Kısa sorular da yavaşladı. Statik batch, en uzun üretimi bitene kadar yeni istek almıyordu. Continuous batching olsaydı biten istek slotu bir sonraki adımda boşaltır, yeni istek prefill ile katılırdı. Şekilde t0'dan t3'e kadar A, B ve C'nin aynı zaman çizgisinde ayrışması bu farkı gösterir.

## Kavram

Prefill, gelen tokenların tamamını işleyip ilk çıktıya hazırlayan aşamadır. Hesap yoğunluğu yüksektir. TTFT büyük ölçüde bu aşamanın süresidir. Uzun bağlam, prefill'i uzatır. Decode, çıktı tokenlarını sırayla üretir. Bellek bant genişliğine yaslanır. TPOT bu döngünün temposudur. İkisini tek 'gecikme' sayısında eritmek, yanlış katmana kapasite ekletir.

KV cache, her katmanda tutulan anahtar ve değer tensörleridir. Üretilen her yeni token bu belleği büyütür. PagedAttention, bu belleği sabit sayfalara böler ve parçalanmayı azaltır. Sayfa yoksa istek kuyrukta bekler veya reddedilir. Red, ağırlığın sığmadığı anlamına gelmeyebilir. Eşzamanlılık tavanı, sayfa bütçesinden hesaplanır. Bütçe yazılmadan replika sayısı konuşulmaz.

Continuous batching, batch'i istek ömrüne değil token adımına bağlar. Biten istek bir sonraki adımda ayrılır, bekleyen istek prefill ile katılır. Statik batch ise en yavaş isteği bekler. Prefix caching, aynı sistem promptu veya aynı uzun politika öneki için KV sayfalarını yeniden kullanır. Destek asistanında şablon ortaktır, soru ve bağlam değişir. Önek isabeti TTFT'yi düşürür. İstekler tamamen aynıysa Modül 17'nin cevap önbelleği zaten model çağrısını keser.

Speculative decoding, taslak modelin birkaç token önermesi ve hedef modelin bunları doğrulamasıdır. İsabet yüksekse decode adımı kısalır. İsabet düşükse doğrulama maliyeti kazancı yer. Bu yüzden özellik, ölçülmeden açılmaz. Ölçüm, aynı altın küme ve aynı çıktı uzunluğuyla TTFT, TPOT ve token başına kalite notunu yan yana koyar.

```mermaid
sequenceDiagram
  participant Istek as "Istek"
  participant Prefill as "Prefill"
  participant KV as "KV sayfalari"
  participant Decode as "Decode"
  Istek->>Prefill: "Baglam"
  Prefill->>KV: "Sayfa ayir"
  Decode->>KV: "Token basina oku"
  Decode-->>Istek: "Parca parca cikti"
```

Nasıl okunur? İstek önce prefill'e gider ve KV sayfaları ayrılır. Decode her tokende bu sayfaları okur. Çıktı, kullanıcıya parça parça döner.

![KV cache bellek payı](../assets/svg/s18-2-kv-cache.svg)

*Şekil. Göreli pay örnektir. Uzun eşzamanlı isteklerde KV cache ağırlığı geçebilir.*

## Uygulama

Eşzamanlılık tavanı, sayfa bütçesinden türetilen bir sözleşmedir. Sayılar örnektir ve sizin GPU ölçümünüzle değişir.

```python
def eszamanli_tavan(sayfa_butcesi: int, istek_basina_sayfa: int) -> int:
    if istek_basina_sayfa < 1:
        raise ValueError("sayfa")
    return sayfa_butcesi // istek_basina_sayfa


if __name__ == "__main__":
    print(eszamanli_tavan(1024, 40))
```

Üretimde `istek_basina_sayfa` uzun bağlamlı bir örneklemden gelir. Tavan, sunucunun kabul kuyruğu sınırına yazılır. Sınır dolunca yeni istek 429 ile döner ve gateway yedeğe veya kuyruğa bakar. Sessizce belleği taşıran kabul, tüm replikayı düşürebilir.

!!! warning "Sık yapılan hata"

    Bellek dolunca ağırlığı yeniden indirmeyi birinci müdahale sanmak. Dolan şey KV sayfaları olabilir.

    Speculative decoding'i kalite ölçmeden açmak. Düşük isabet, gecikmeyi artırabilir.

!!! tip "Bulutta yapmak"

    Yönetilen bir çıkarım ucu bu mekanizmaları hazır açabilir. Sayfa bütçesi, bağlam tavanı ve 429 davranışı yine sizin kapasite kaydınızdadır.

## Kontrol

- [ ] Prefill ile decode'un hangi gecikme ölçüsüne yaslandığını söyleyebiliyorum.
- [ ] Eşzamanlılık tavanını sayfa bütçesinden örnekleyebiliyorum.
- [ ] Prefix caching ile cevap önbelleğinin farklı katmanlar olduğunu ayırabiliyorum.

## Daha fazlası

Sunucu seçenekleri bir sonraki sayfada karşılaştırılır.

- [vLLM 0.35.0](https://docs.vllm.ai/en/v0.35.0/)
- [vLLM hızlı başlangıç](https://docs.vllm.ai/en/v0.35.0/getting_started/quickstart/)
