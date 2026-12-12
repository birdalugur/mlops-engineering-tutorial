---
title: "Modül 01.6 — Araç manzarası"
description: "Kategori önce, ürün sonra. Build, buy ve açık kaynak kararı."
tags: [arac, secim]
level: giris
duration: 30 dk
---

# Araç manzarası

2026'da MLOps araçları bir fuar gibidir. Fuarı kategoriyle gezmezsen her standda bir lisansla çıkarsın. Bu sayfa ürün önermeden önce kategoriyi yerleştirir. Birincil araç ve bir alternatif yeter. Üçüncüsü, ekibin dikkatini böler.

!!! abstract "Bu bölümde"
    - Kategoriler ve bu kurstaki birincil araçlar
    - Build, buy, yönetilen
    - Açık kaynağın işletme bedeli

## Neden

Bir ekip deney için üç ürün açtı. Run'ların yarısı birinde, modelleri diğerinde, grafikleri üçüncüsündeydi. Denetçi "bu tahmin hangi commit" diye sorduğunda cevap toplantı oldu. Kategori başına tek kayıt yeri olsaydı cevap bir linkti.

## Kavram

Deney izi için birincil araç MLflow'tur. Özellik için Feast. Orkestrasyon için Airflow, varlık merkezli alternatif Dagster. Servis için başlangıç FastAPI, küme standardı KServe. İzleme için Prometheus ve Evidently. LLM izi için MLflow tracing veya Langfuse. Bu liste dogmadır demek değildir. Listedeki her araç değiştirilebilir. Değişince kayıt yeri tek kalır.

Build, ayırt edici yolu kendin yazmaktır. Buy, hazır ürün almaktır. Yönetilen, kontrolün bir kısmını buluta vermektir. Açık kaynak bedavadır ve işletmesi bedava değildir. Yükseltme, yedek ve nöbet senin satırındadır. Yönetilen hizmet bu satırları kısaltır, veri yerleşimi ve çıkış maliyetini uzatır. Avrupa ve Kanada'da bölge seçimi, ürün seçiminden önce gelir.

```mermaid
flowchart TD
  A["Kategori"] --> B["Tek kayit yeri"]
  B --> C{"Ayirt edici mi?"}
  C -->|Evet| D["Kendin kur"]
  C -->|Hayir| E["Yonetilen veya acik"]
```

Nasıl okunur? Karar, kategoriden sonra gelir. Ayırt edici olmayan parçayı işletmek kahramanlık değildir.

![Araç manzarası](../assets/svg/s01-2-arac-manzarasi.svg)

*Şekil. Kategori, birincil, alternatif ve ne zaman.*

## Uygulama

Kendi haritanı beş satırla yaz:

```text
deney: MLflow
veri surumu: DVC
orkestrasyon: Airflow
servis: FastAPI, sonra KServe
izleme: Prometheus
```

Alternatif sütununu boş bırakma. Boş alternatif, kilitlenmiş satıcıdır. Karşılaştırma matrisleri [Ek-C](../ek/karsilastirma/index.md) içindedir. Sürümler [Ek-G](../ek/surum-tablosu.md) içindedir.

!!! warning "Sık yapılan hata"
    Kategoriye üç araç koyup "entegrasyon yazarak" birleştirmek. Entegrasyon, dördüncü üründür. İkinci hata, açık kaynağı işletme maliyetsiz sanmaktır.

!!! tip "Bulutta yapmak"
    Aynı kategorinin yönetilen karşılığı vardır. Geçişte kayıt biçimini (run, alias, metrik adı) sabit tut. Ürün değişince isim değişmesin.

## Kontrol

- [ ] Beş kategori için tek kayıt yeri seçtim
- [ ] Her biri için bir alternatif adlandırdım
- [ ] Build ve yönetilen arasındaki bedeli bir örnekle söylüyorum

## Daha fazlası

- [Karşılaştırma](../ek/karsilastirma/index.md)
- [Sürüm tablosu](../ek/surum-tablosu.md)
- [Build ve buy](../15-platform/build-vs-buy.md)
