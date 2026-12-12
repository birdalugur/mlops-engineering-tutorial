---
title: "Modül 18.9 — Çok modelli topoloji"
description: "Gömme, yeniden sıralama ve üretim modellerini aynı GPU'da boğmadan yerleştirmek."
tags: [llmops, topoloji, embedding]
level: ileri
duration: 30 dk
---

# Modül 18.9 — Çok modelli topoloji

!!! abstract "Bu bölümde"

    - Üç modeli üç ayrı hizmet olarak çizersiniz.
    - Kaynak havuzunu SLO'ya göre ayırırsınız.
    - Sürümleri aynı istek izinde birleştirirsiniz.

## Neden

Gömme işi gece yeniden indeks için aynı GPU'ya alındı. Sabah asistanın TPOT'u yükseldi. Üretim modeli değişmemişti. Komşu iş KV bütçesini yemişti. Tek 'AI kutusu' üç işi üst üste bindirince öncelik kayboldu.

İz de tek model adı yazıyordu. Faithfulness düşünce gömme modeli mi, yeniden sıralama mı, üretim mü değişmiş, ayırt edilemedi. Çok modelli topoloji, her modeli kendi sürümü ve kendi havuzuyla görünür kılar.

## Kavram

Destek asistanında üç çağrı vardır. Gömme, parçayı ve soruyu vektöre çevirir. Yeniden sıralama, adayları daraltır. Üretim, bağlamdan cümle kurar. Gecikme bütçesi üçüne bölünür. Üretim genellikle en büyük payı alır. Gömme, indeks işinde yığılır ve sorgu anında da çalışır. İkisini aynı süreci paylaştırmak, gece işinin gündüz SLO'sunu delmesidir.

Topoloji, süreç ve havuz çizimidir. Küçük gömme modeli CPU'da veya küçük bir GPU diliminde durabilir. Üretim modeli kendi havuzundadır. Yeniden sıralama çoğu zaman ikisinin arasındadır. Havuza ayırmak, her iş için ayrı kart satın almak zorunda bırakmaz. Zorunlu olan, bir işin bellek tavanının diğerinin tavanını sessizce düşürmemesidir. Kaynak isteği bunu manifestoda sabitler.

İstek izi üç sürüm birden taşır: gömme digest'i, sıralayıcı sürümü, üretim modeli ve varsa adaptör. Eval kapısı bu üçlüyü birlikte etiketler. Yalnızca üretim promptu değişmiş gibi raporlamak, gömme değişiminin recall etkisini gizler. Gateway, üç hizmeti de kendi iç adıyla çağırır. İstemci tek uç görür.

Klasik öncelik modeli bu topolojinin dışındadır. O servis CPU'da, Feature Store özellikleriyle çalışır. Onu LLM havuzuna 'hepsi AI' diye koymak kapasite planını bozar. Gösterge panelinde iki servisin gecikmesi ayrı grafiktir. Birinin p95'i diğerinin SLO'su değildir.

```mermaid
flowchart LR
  A["Sorgu"] --> B["Gomme"]
  B --> C["Indeks"]
  C --> D["Yeniden siralama"]
  D --> E["Uretim"]
  E --> F["Uc surumlu iz"]
```

Nasıl okunur? Sorgu gömmeden indekse, oradan yeniden sıralamaya ve üretime gider. İz, üç model sürümünü sonda birleştirir.

![LoRA, üretim havuzundaki adaptördür](../assets/svg/s18-5-lora.svg)

*Şekil. Adaptör üretim modeline aittir. Gömme modeli ayrı bir hizmet olarak kalır.*

## Uygulama

İz sözleşmesi üç kimliği zorunlu kılar.

```python
def coklu_iz(gomme: str, siralama: str, uretim: str) -> dict:
    for ad, deger in (("gomme", gomme), ("siralama", siralama), ("uretim", uretim)):
        if not deger:
            raise ValueError(ad)
    return {"gomme": gomme, "siralama": siralama, "uretim": uretim}
```

Boş kimlik, isteğin kayda geçmesini engeller. Böylece 'bilinmeyen model' ile düşen faithfulness araştırılabilir kalır. Kaynak limitleri her Deployment'ta ayrı yazılır. Gece indeks işi, üretim havuzunun dışındaki bir kuyruğa gider.

!!! warning "Sık yapılan hata"

    Gece indeks işini üretim GPU'suna almak. Gündüz TPOT, o işin artık belleğiyle yükselir.

    İze yalnızca üretim modelinin adını yazmak. Gömme değişimi recall'u bozar ve raporda görünmez.

!!! tip "Bulutta yapmak"

    Yönetilen üç uç da kullanılabilir. Hangi uçların aynı havuzu paylaştığı ve hangi sürümlerin izde zorunlu olduğu sizin topoloji kaydınızdadır.

## Kontrol

- [ ] Gömme, sıralama ve üretim için ayrı kaynak tavanı var.
- [ ] Örnek bir istek izi üç sürümü birden taşıyor.
- [ ] Gece indeks işi üretim havuzunun dışında.

## Daha fazlası

RAG işletimindeki damga ile bu üç sürüm aynı eval raporunda buluşur.

- [vLLM 0.35.0](https://docs.vllm.ai/en/v0.35.0/)
- [KServe](https://kserve.github.io/website/latest/)
