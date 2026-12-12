---
title: "Ek-G — Sürüm tablosu"
description: "Kurs yazılırken doğrulanan araç sürümleri ve Zensical kararının gerekçesi."
tags: [ek]
level: giris
duration: 20 dk
---

# Sürüm tablosu

Bu tablo 12 Aralık 2026'da PyPI ve yayın notlarından kontrol edilmiştir. Çeyrekte bir güncellenmesi gerekir. Sabit sürüm, ekran görüntüsü kadar çabuk bayatlar. Bu yüzden dersler çizim kullanır, arayüz fotoğrafı kullanmaz.

!!! abstract "Bu bölümde"
    - Doğrulanan çekirdek sürümler
    - Site aracının neden Material for MkDocs olduğu
    - Lab imajlarını bu tabloya bağlama

## Neden

"En son Airflow" diye yazılan bir komut, bir ay sonra başka bir bayrağa taşınır. Okur hatayı kendinde arar. Tablo, hangi günde hangi sürümün doğru kabul edildiğini söyler. Ders metni sürüm uydurmaz. Emin değilse bu sayfaya yollar.

## Kavram

Doğrulama, `pip index` veya PyPI JSON ucu ve resmi sürüm notasıdır. Blog yazısı sürüm kanıtı değildir. Ön sürüm, kararlı diye yazılmaz. KServe 0.22.0-rc1 Aralık 2026'da ön sürümdür. Kararlı hat için bir önceki kararlı sürüm esas alınır.

Site aracı önce Zensical 0.1.6 ile denendi. Arayüz dili Türkçe geliyor ve Mermaid çiti çiziliyor. Arama ise `normalize("NFKD").toLowerCase()` kullanıyor. Bu katlama, Türkçe `I` harfini noktalı `i` yapıyor. `ığdır` ile `Iğdır` aynı jetona düşmüyor. `İstanbul` ile `istanbul` da ayrılıyor. Material for MkDocs 9.8.2, `lunr` Türkçe kök bulucusuyla bu ayrımı kapatıyor. Bu yüzden yayın hattı pinlenmiş Material'dır. Zensical haftalık uyumluluk işinde ayrıca derlenir. Material'ın bakım penceresi 5 Mayıs 2027'de daralır. O tarihten önce arama katlaması düzelirse geçiş `mkdocs.yml` ile mümkündür.

```mermaid
flowchart LR
  A["Zensical 0.1.6"] --> B{"Turkce I/İ aramasi"}
  B -->|Katlamada kopuk| C["Material 9.8.2"]
  B -->|Duzelirse| D["Yeniden degerlendir"]
```

Nasıl okunur? Karar, arayüz güzelliğine değil, arama deneyine bağlıdır. Kopuk dal bugün yayınlanan daldır.

![Araç manzarası](../assets/svg/s01-2-arac-manzarasi.svg)

*Şekil. Kategoriler durur. Sürümler bu tabloda yaşar.*

## 12 Aralık 2026

| Araç | Sürüm | Not |
| --- | --- | --- |
| Python (lab) | 3.12 | 3.11 ve üzeri kabul |
| mkdocs-material | 9.8.2 | Yayın hattı, pinli |
| Zensical | 0.1.6 | Uyumluluk işi, arama katlaması yetersiz |
| MLflow | 3.18.1 | 9 Aralık 2026 yaması |
| Feast | 0.69.0 | 4 Aralık 2026 |
| Apache Airflow | 3.4.1 | 11 Aralık 2026 |
| Dagster | 1.13.33 | PyPI |
| Prefect | 3.9.8 | PyPI |
| DVC | 3.67.1 | PyPI |
| Evidently | 0.7.23 | PyPI |
| BentoML | 1.4.40 | PyPI |
| vLLM | 0.35.0 | PyPI |
| KServe | 0.22.0-rc1 | Ön sürüm. Kararlı için önceki etiketi doğrula |

## Uygulama

Lab imajını bu tabloya bağla. Etiket değişince önce bu sayfa, sonra Compose değişir.

```yaml
image: ghcr.io/mlflow/mlflow:v3.18.1
```

İmajın gerçekten o etiketi taşıdığını çekmeden varsayma. Etiket yoksa tabloyu düzelt, dersi değil.

!!! warning "Sık yapılan hata"
    `latest` etiketini üretim Compose'una yazmak. İkinci hata, ön sürümü kararlı diye lab belgesine koymaktır.

!!! tip "Bulutta yapmak"
    Yönetilen hizmetin sürümü bu tabloyla aynı olmak zorunda değildir. Farkı design doc'a yaz. "Vertex, eşdeğer eğitim işi" gibi bir cümle yeter.

## Kontrol

- [ ] Yayın hattının Material olduğunu gerekçesiyle biliyorum
- [ ] Bir sürümü PyPI'den doğrulama yolunu biliyorum
- [ ] `latest` etiketini labda neden kullanmadığımı söyleyebiliyorum

## Daha fazlası

- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)
- [Zensical arama notu](https://zensical.org/docs/setup/search/)
- [MLflow sürümleri](https://github.com/mlflow/mlflow/releases)
