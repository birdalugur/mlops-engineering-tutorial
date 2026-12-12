---
title: "Modül 18.2 — Model sunucuları"
description: "vLLM, SGLang, TensorRT-LLM ve yerel çalıştırıcıları TTFT ve throughput ile karşılaştırmak."
tags: [llmops, vllm, sunucu]
level: ileri
duration: 30 dk
---

# Modül 18.2 — Model sunucuları

!!! abstract "Bu bölümde"

    - Sunucuyu ölçütle seçersiniz, isimle değil.
    - OpenAI uyumlu ucu istemci sözleşmesi yaparsınız.
    - Yerel çalıştırıcı ile üretim sunucusunun işini ayırırsınız.

## Neden

Geliştirici dizüstünde Ollama ile akan sohbet, üretim SLO'sunun kanıtı sayıldı. Aynı model kümede ilk token süresini tutturamadı. Dizüstü tek kullanıcıydı. Küme eşzamanlı politika soruları gördü. Araç doğru işte kullanılmıştı, yanlış işin kanıtı yapılmıştı.

İkinci denemede üç sunucu aynı hafta kuruldu ve hiçbiri aynı istemci şemasına bağlanmadı. Uygulama kodu her sunucu için ayrı dal oldu. OpenAI uyumlu uç, bu dağılmayı keser. vLLM 0.35.0 bu ucu belgeler. SGLang ve TensorRT-LLM de üretim adayı olabilir. Seçim, sizin ölçtüğünüz TTFT, TPOT ve token throughput ile yapılır.

## Kavram

vLLM, PagedAttention ve continuous batching ile bilinen üretim sunucusudur. Kurs 0.35.0 sürümünü pinler. SGLang, yapılandırılmış üretim ve hızlı çalıştırma için anılan bir alternatiftir. TensorRT-LLM, NVIDIA yığınında derlenmiş çekirdeklerle düşük gecikme hedefleyen yoldur. llama.cpp ve Ollama, yerel ve kenar denemeleri için pratiktir. Hugging Face TGI'nin durumu ürün duyurularıyla değişir. Güncel konumu resmi depoya bakarak doğrularsınız. Bu sayfa bir sunucuyu emekli ilan etmez.

Karşılaştırma aynı model, aynı nicemleme, aynı bağlam uzunluğu ve aynı eşzamanlılık ile yapılır. TTFT, TPOT ve saniyedeki çıktı tokeni yazılır. Hata oranı ve 429 sayısı da yazılır. Tek bir 'daha hızlı' cümlesi bu tablo olmadan karar olmaz. Ölçüm aracı Locust veya benzeri bir yük üreteci olabilir. Üreteç, destek asistanının gerçek bağlam boyuna yakın istek gönderir. On tokenlık selam, politika sorusunun prefill maliyetini gizler.

İstemci sözleşmesi `/v1/models` ve `/v1/chat/completions` uçlarıdır. Uygulama, sunucu markasını değil bu şemayı bilir. Marka değişince gateway arkasındaki hedef değişir, istemci kodu durur. Kimlik doğrulama gateway'dedir. Sunucunun kendi anahtarı ek bir iç ağ kontrolüdür ve tek başına kenar sayılmaz.

Model kimliği, imaj etiketi ve sunucu sürümü birlikte kaydedilir. vLLM 0.35.0 bugün pinlidir. Yarın pin sürüm tablosunda güncellenir. Sessiz `latest` etiketi, dünün ölçümünü bugünün ikilisine bağlar. Destek platformunda asistan bu kimliği iz span'ine yazar.

```mermaid
flowchart TB
  A["Ayni model"] --> B["Ayni baglam"]
  B --> C["vLLM"]
  B --> D["SGLang"]
  B --> E["TensorRT-LLM"]
  C --> F["TTFT TPOT throughput"]
  D --> F
  E --> F
```

Nasıl okunur? Üç sunucu aynı model ve aynı bağlamla ölçülür. Karar, üçünden gelen TTFT, TPOT ve throughput satırının birlikte okunmasıdır.

![Continuous batching zaman çizelgesi](../assets/svg/s18-1-batching.svg)

*Şekil. Üretim sunucusu, istekleri adım sınırında kabul eder. Dizüstü sohbet bu çizelgenin kanıtı değildir.*

## Uygulama

İstemci, taban adresi ve model listesini sunucu markasından bağımsız okur.

```python
from openai import OpenAI

def modeller(taban: str) -> list[str]:
    istemci = OpenAI(base_url=taban, api_key="EMPTY")
    return [m.id for m in istemci.models.list().data]
```

Yerel denemede taban `http://127.0.0.1:8000/v1` olur. `EMPTY` anahtar yalnızca bu yerel uç içindir. Üretim anahtarı kodda durmaz, gizli depodan gelir. Sunucuyu açan komut `vllm serve` ile model kimliğini sabitler. Aynı komutun SGLang veya TensorRT-LLM karşılığı ölçüm tablosuna kendi satırını yazar.

!!! warning "Sık yapılan hata"

    Ollama çıktısını küme SLO'su diye kaydetmek. Eşzamanlılık ve bağlam aynı değilse sayı taşınmaz.

    Sunucu imajını `latest` ile çekmek. Ölçtüğünüz ikili ile çalışan ikili ayrışır.

!!! tip "Bulutta yapmak"

    Üç büyük bulutun yönetilen çıkarım uçları da OpenAI uyumlu şema sunabilir. Ölçüm tablosu ve imaj pin'i sizin değişmez kaydınızdır.

## Kontrol

- [ ] Aynı modelle iki sunucu adayının TTFT ve TPOT satırı duruyor.
- [ ] İstemci kodu sunucu markasını değil taban adresi değiştiriyor.
- [ ] vLLM sürümü 0.35.0 olarak kayıtta ve sürüm tablosuna bağlı.

## Daha fazlası

Sürüm pinleri [sürüm tablosundadır](../ek/surum-tablosu.md).

- [vLLM OpenAI uyumlu sunucu](https://docs.vllm.ai/en/v0.35.0/getting_started/quickstart/)
- [vLLM 0.35.0](https://docs.vllm.ai/en/v0.35.0/)
