---
title: "Modül 04.7 — Veri seti dokümantasyonu"
description: "Eğitim kümesinin kökenini, sınırını ve bakım sahibini Datasheets düzeninde yazıya döker."
tags: [datasheet, katalog, dokumantasyon]
level: temel
duration: "25 dk"
---

# Modül 04.7 — Veri seti dokümantasyonu

!!! abstract "Bu bölümde"

    - Altı ay sonra kümenin neden kurulduğunu kimsenin bilmediği bir devri görürsünüz.
    - Datasheets sorularını motivasyon, kompozisyon, toplama ve bakım başlıklarına ayırırsınız.
    - Katalog kaydını, dosyanın yerine değil, dosyanın vitrinine koyarsınız.

## Neden

Yeni gelen mühendis, üretimdeki churn kümesinin hangi ülkeleri ve hangi ayı kapsadığını sorar. Cevap, eski bir defterin silinmiş hücresindedir. Küme hâlâ her gece üretilmektedir. Kapsam yazılmadığı için yeni bir ülke sessizce içeri girer ve metrik kayar.

Veri seti dokümantasyonu, model kartının veri tarafıdır. Neden toplandı, kim var, kim yok, etiket nasıl üretildi, hangi amaç için kullanılmamalı, kim bakım yapar. Bu sorular dosyada durur. Katalog, dosyayı aranır kılar; dosyanın yerini almaz.

## Kavram

Datasheets for Datasets, bir küme için soru listesidir. Motivasyon, kümenin hangi karar için kurulduğunu yazar. Kompozisyon, satırın neyi temsil ettiğini, hangi zamanı ve hangi dışlama kuralını içerdiğini yazar. Toplama, kaynağı ve etiketi anlatır. Kullanım, önerilen ve kaçınılması gereken yerleri ayırır. Bakım, sahibin adını ve güncelleme sıklığını yazar.

Eksik kapsam, modelin genelleme iddiasını şişirir. Küme yalnız bir ülkeyi içeriyorsa doküman bunu ilk paragrafta söyler. 'Genel müşteri' ifadesi, kapsam yazılmadan kullanılmaz. Dışlanan grup, kompozisyon bölümündedir.

Katalog (DataHub veya OpenMetadata gibi bir envanter) sahip, etiket ve tablo konumunu aranır kılar. Envanter kaydı, anlatının kopyası olmak zorunda değildir. Kayıt, repodaki doküman dosyasına yol verir. İki yerde ayrı anlatı tutulursa altı ay sonra ikisi de eskir ve ikisi de birbirini yalanlar.

Doküman, küme sürümüyle birlikte güncellenir. Yeni bir ülke, yeni bir etiket yönergesi veya yeni bir kesim tarihi, dokümanın sürüm satırını değiştirir. Eski sürümün dokümanı silinmez. Denetçi, skorun üretildiği sürümün dokümanını ister.

```mermaid
mindmap
  root((Datasheet))
    Motivasyon
    Kompozisyon
    Toplama
    Kullanim
    Bakim
```

**Nasıl okunur?** Kök, veri seti dokümanının beş soru grubunu yan yana koyar. Her grup, küme sürümünün yanında duran dosyada bir başlıktır. Katalog bu dosyaya yol gösterir.

![Veri sorunları piramidi](../assets/svg/s04-3-veri-piramidi.svg)

*Şekil. Dokümantasyon eksikliği, piramidin üstündeki yanlış genellemenin zeminini hazırlar.*


Etiket yönergesi [etiketleme](etiketleme.md) sayfasındaki sürümle aynı numarayı taşır. Bölme tarihi [bölme](bolme.md) kaydından kopyalanır, yeniden uydurulmaz. Terimler [sözlüktedir](../ek/sozluk.md).

## Uygulama

Denetçi, beş başlık ve bir sürüm satırı arar. Biri yoksa küme yayına çıkmaz.

=== "Yerel"

    ```python
    from pathlib import Path

    BASLIKLAR = ["## Motivasyon", "## Kompozisyon", "## Toplama", "## Kullanım", "## Bakım"]


    def datasheet_eksik(yol: Path) -> list[str]:
        metin = yol.read_text(encoding="utf-8")
        eksik = [b for b in BASLIKLAR if b not in metin]
        if "surum:" not in metin:
            eksik.append("surum")
        return eksik
    ```

=== "Kayıt"

    ```yaml
    datasheet: musteriler@2026-10
    kapsam: TR perakende, 2025-01 ile 2026-09
    dislanan: kurumsal hesaplar
    sahip: crm-veri
    katalog_yolu: repo/docs-veri/musteriler.md
    ```

Kapsam cümlesi ülke ve tarihi birlikte söyler. Katalog yolu, repodaki dosyayı işaret eder. Envanterdeki serbest metin alanına ikinci bir kapsam yazılmaz.

!!! warning "Sık yapılan hata"

    Kapsamı 'tüm müşteriler' diye yazmak, dışlanan grubu ve ülkeyi gizler.

    Dokümanı yalnız katalogda tutup repo dosyasını silmek, küme sürümü ile anlatıyı iki yerde yaşatır.

!!! tip "Bulutta yapmak"

    Kurumsal katalog aynı dosyaya bağlantı verir. Tablo konumu katalogdadır, anlatı repodadır. Eğitim işi, çalıştırmaya doküman sürümünü de yazar. Sürüm yoksa iş, katalogdaki görünen adla yetinmez.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Datasheet beş başlığı ve sürüm satırını içeriyor.
- [ ] Kapsam ülke, zaman ve dışlanan grubu söylüyor.
- [ ] Katalog kaydı repo dosyasına yol veriyor, anlatıyı kopyalamıyor.

## Daha fazlası

- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
- [DataHub belgesi](https://datahubproject.io/docs/)
