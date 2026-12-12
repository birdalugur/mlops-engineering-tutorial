---
title: "Modül 21.8 — RAG ve gateway"
description: "Bilgi tabanı asistanını eval kapısı, guardrails ve gateway ile platforma bağlamak."
tags: [capstone, rag, gateway]
level: ileri
duration: 35 dk
---

# Modül 21.8 — RAG ve gateway

!!! abstract "Bu bölümde"

    - Asistanı öncelik modelinden ayrı bir servis yaparsınız.
    - Eval geçmeden prompt takma adını çevirmezsiniz.
    - Bölge içi kiracıyı yerel uca kilitlersiniz.

## Neden

Asistan, öncelik servisinin içine gömüldü. Eval kırmızı yanınca skor yolu da yayınlanamadı. Ayrı servis olsaydı klasik canary yürür, asistan eski takma adında kalırdı. M5, M4'ü rehin almaz.

Token da ortak anahtardaydı. Bir yük denemesi asistan bütçesini bitirdi. Gateway'de ayrı anahtar ve tavan, destek cevabını ayakta tutar. vLLM 0.35.0 yerel uç, MLflow 3.18.1 prompt kaydı bu taşın pinleridir.

## Kavram

Servis, soruyu indeksten geçirir, kaynak kimliği yoksa sabit ret döner, varsa şema ile doğrular. Guardrails, belge kanalını talimattan ayırır ve yan etkiyi bu servise koymaz. İade başlatmak asistanın aracı değildir. O iş, varsa agent ADR'sine aittir.

Eval, labs/17-rag sözleşmesidir. Faithfulness ve context recall eşiğin altındaysa prompt takma adı değişmez. İz, prompt sürümü, indeks damgası ve tokenı yazar. Kişisel veri maskelidir. Sunucu labs/18-vllm sözleşmesidir. Uç, gateway arkasındadır. API anahtarı tek başına kenar sayılmaz.

Gateway, ekip anahtarı ve bütçe uygular. Bölge içi kiracı yerel vLLM hedefine gider. Bu kural hukuki tavsiye değildir. İşletim karşılığı rota testidir. Agent eklenecekse labs/19-agent sözleşmesi ayrı Deployment'tır ve asistan onsuz da cevap verir.

M5 tamamı, yeşil bir eval raporu, bir ret örneği ve bütçe sayacının panelde görünmesidir. Demo, bayat indekste yanlış süre, taze damgada kaynaklı cümle diye iki adım gösterir.

Demo senaryosu iki damga kullanır. Eski damgada iade süresi eski sayıdır ve asistan ya eski kaynağı açıkça gösterir ya da siz damgayı üretimden düşürürsünüz. Yeni damgada sayı günceldir ve kaynak kimliği cevapla birlikte döner. İki damgayı aynı anda üretim takma adında bırakmak, temsilcinin hangi sayıyı göreceğini şansa bırakır. Gateway sayacı bu demo sırasında artar ve artışı panelde görürsünüz. Artış yoksa istek yerel bir sahte uca gitmiş olabilir. Sahte uç demo için kabul edilir, üretim takma adı almaz. Ayrım, M5 notunda bir cümledir.

```mermaid
sequenceDiagram
  participant Api as "Bilet API"
  participant Gw as "Gateway"
  participant Rag as "RAG"
  participant Ev as "Eval kapisi"
  Api->>Gw: "Politika sorusu"
  Gw->>Rag: "Bolge ici rota"
  Rag-->>Api: "Kaynak veya ret"
  Ev-->>Gw: "Takma ad izni"
```

Nasıl okunur? Bilet API gateway'e sorar, gateway bölge içi rotayla RAG'e gider. Cevap kaynak veya rettir. Eval kapısı, takma ad değişimine ayrı izin verir.

![Asistan, mimarideki bilgi tabanı ve gateway kutularıdır](../assets/svg/s21-1-referans-mimari.svg)

*Şekil. pgvector ve gateway, sınıflandırma kutusundan ayrıdır.*

## Uygulama

Takma ad, eval ve rota birlikte doğrulanır.

```python
def asistan_yayin(faithfulness: float, recall: float, bolge_ici: bool, esik: float = 0.80) -> bool:
    return faithfulness >= esik and recall >= esik and bolge_ici
```

`bolge_ici` yanlışsa bu işlev yerel ucu yayınlamaz. Dış rota ayrı bir ADR ister. Pinler: vLLM 0.35.0 ve MLflow 3.18.1. Ayrıntı [sürüm tablosundadır](../ek/surum-tablosu.md).

!!! warning "Sık yapılan hata"

    Asistan eval'i kırmızı diye klasik modeli de durdurmak. Kapılar ayrıdır.

    Bölge içi kiracıyı varsayılan dış uca bırakmak. Boş rota, yazılı bir allowlist değildir.

!!! tip "Bulutta yapmak"

    Gateway ve vektör deposu yönetilen olabilir. Eşik, ret metni ve rota testi sizin M5 kaydınızdadır.

## Kontrol

- [ ] Kaynaksız soru sabit ret dönüyor.
- [ ] Eval eşiği altındayken prompt takma adı değişmiyor.
- [ ] Token sayacı asistan anahtarında ayrı görünüyor.

## Daha fazlası

Üç laboratuvar ağacı bu taşın kaynaklarıdır.

- [labs/17-rag](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/17-rag)
- [labs/18-vllm](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/18-vllm)
