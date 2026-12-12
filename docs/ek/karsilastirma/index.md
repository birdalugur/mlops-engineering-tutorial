---
title: "Ek-C — Karşılaştırma matrisleri"
description: "Deney, orkestrasyon, serving, feature store, vektör deposu ve LLM izi."
tags: [ek]
level: giris
duration: 20 dk
---

# Karşılaştırma matrisleri

Matris, satın alma tutanağı değildir. Seçim eksenlerini aynı dilde tutar. Her sayfa bir kategoridir. Kategoriler arasında "en iyi araç" yarışı yoktur.

!!! abstract "Bu bölümde"
    - Altı kategori
    - Eksenlerin neden aynı olduğu
    - ADR'ye nasıl yapıştığı

## Neden

Araç tartışması slides üzerinde özellik sayısına döner. Özellik sayısı, nöbeti ve veri bölgesini söylemez. Matris bu ikisini eksenin içine koyar. Böylece "X'in şu düğmesi var" cümlesi, "veri AB bölgesinden çıkamaz" cümlesinin önüne geçemez.

## Kavram

Altı kategori kursun omurgasını izler. Deney ve orkestrasyon veri-model hattındadır. Serving ve feature store online yolundadır. Vektör deposu ve LLM izi, 17 ve 18. modüllerde aynı disiplini yeni artefakta uygular. Hepsinde birincil bir açık kaynak araç, bir alternatif ve bir yönetilen karşılık düşünülür.

```mermaid
flowchart LR
  A["Deney"] --> B["Orkestrasyon"]
  B --> C["Serving"]
  C --> D["LLM iz"]
```

Nasıl okunur? Soldan sağa artefakt değişir. Karar yöntemi değişmez.

![Build ve buy](../../assets/svg/s15-2-build-buy.svg)

*Şekil. Kontrol, süre ve ne zaman. Matrislerin ortak ekseni budur.*

## Sayfalar

- [Deney takibi](deney-takibi.md) — MLflow, W&B, Neptune, Comet, ClearML.
- [Orkestrasyon](orkestrasyon.md) — Airflow, Prefect, Dagster, Kubeflow, Flyte.
- [Serving](serving.md) — FastAPI, BentoML, KServe, Triton, Ray Serve.
- [Feature Store](feature-store.md) — Feast, Tecton, Hopsworks ve yönetilen mağazalar.
- [Vektör veritabanı](vektor-db.md) — pgvector, Qdrant, Milvus, Weaviate.
- [LLM gözlemlenebilirliği](llm-observability.md) — MLflow tracing, Langfuse, LangSmith, Phoenix.

## Uygulama

Bir kategori seçip ADR aç. Karar cümlesi tek olsun. Alternatifler bölümü en az iki satır olsun.

```text
Karar: deney kaydi MLflow'da durur.
```

!!! warning "Sık yapılan hata"
    Altı kategoriyi tek ürüne zorlamak. İkinci hata, matrisi okuyup hiç ADR yazmamaktır.

!!! tip "Bulutta yapmak"
    Bulutun paket ürünü birkaç kategoriyi bir araya getirir. Yine de kayıt kimliği ve bölge ayrı satır olarak yazılır.

## Kontrol

- [ ] Altı kategoriyi sayabiliyorum
- [ ] Bir kategori için ADR cümlesi yazdım
- [ ] Veri bölgesinin özellik sayısından önce geldiğini biliyorum

## Daha fazlası

- [Araç manzarası](../../01-giris/arac-manzarasi.md)
- [Sözlük](../sozluk.md)
- [Platform build ve buy](../../15-platform/build-vs-buy.md)
