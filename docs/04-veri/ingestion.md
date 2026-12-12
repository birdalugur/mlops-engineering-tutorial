---
title: "Modül 04.1 — Ingestion ve tablo formatları"
description: "Toplu, değişiklik yakalama ve akış girişini ML açısından sütunlu tablo formatına bağlar."
tags: [ingestion, parquet, iceberg, delta]
level: temel
duration: "30 dk"
---

# Modül 04.1 — Ingestion ve tablo formatları

!!! abstract "Bu bölümde"

    - Her gece baştan kopyalanan bir tablonun neden hem geç hem pahalı kaldığını görürsünüz.
    - Toplu çekim, değişiklik yakalama ve akışın eğitim kümesine nasıl oturduğunu ayırırsınız.
    - Parquet, Delta ve Iceberg seçimini ML okuma desenine göre yazarsınız.

## Neden

Özellik işi her gece üretim tablosunun tamamını çeker. Tablo büyüyünce iş sabah eğitiminden sonraya sarkar. Geç gelen düzeltme satırı ise ertesi geceye kalır ve bugünün skoru eski bakiyeyle hesaplanır. Ekip formatı değiştirmeden pencereyi kısaltınca bu kez geçmiş kaybolur.

Giriş deseni, tazelik ile maliyetin birlikte seçilmesidir. Tam çekim basit ve pahalıdır. Değişiklik yakalama, yalnız değişen satırı taşır. Akış, olayı karar anına yaklaştırır. Tablo formatı, bu desenlerden hangisinin geri alınabilir okuma verdiğini belirler. Model kodu formatın tamircisi değildir.

## Kavram

Toplu giriş, bir pencerenin fotoğrafıdır. Fotoğrafın zamanı ve kaynağın anlık görüntü kimliği yazılır. Eğitim, bu fotoğrafa bağlanır. Ertesi günkü fotoğraf yeni bir sürümdür. Aynı ada yazmak, eski fotoğrafı siler.

Değişiklik yakalama, ekleme, güncelleme ve silmeyi olay olarak taşır. Eğitim kümesi olayların son halini değil, karar anındaki hali ister. Bu yüzden olay günlüğü, anlık görüntüden daha zengin olabilir. Silinen satır, geçmiş eğitimde hâlâ var olabilir. Günlük bu ayrımı korur.

Akış, olayın saniye düzeyinde içeri girmesidir. Pencere ve geç kalan olay kuralı yazılır. Geç kalan olay, açık pencereye mi düşer, yoksa sonraki sürüme mi kalır. Cevap, etiket olgunlaşmasıyla aynı dürüstlüktedir. Kural yazılmazsa her tüketici başka bir pencere kurar.

Sütunlu format, modelin okuma desenine uyar. Sık okunan sütunlar birlikte durur, seyrek okunanlar atlanır. Parquet bu dosya düzenidir. Delta ve Iceberg, Parquet'in üstüne anlık görüntü, şema değişimi ve zaman yolculuğu ekler. Zaman yolculuğu, 'şu andaki tablo' yerine 'şu sürüm' okumayı sağlar. ML için asıl kazanç budur.

```mermaid
flowchart LR
  A["Kaynak tablo"] --> B["Toplu fotoğraf"]
  A --> C["Değişiklik günlüğü"]
  A --> D["Akış penceresi"]
  B --> E["Sürümlü tablo"]
  C --> E
  D --> E
  E --> F["Eğitim okuması"]
```

**Nasıl okunur?** Kaynak üç girişten biriyle sürümlü tabloya iner. Eğitim okuması tablonun son adını değil, seçilmiş sürümü açar. Üç giriş aynı sürüm kimliğinde buluşur.

![Tablo formatları](../assets/svg/s04-2-tablo-formatlari.svg)

*Şekil. Parquet dosya düzenini, Delta ve Iceberg ise anlık görüntü ve zaman yolculuğunu üstüne ekler.*


Sürüm kimliğinin araca bağlanması [versiyonlama](versiyonlama.md) sayfasındadır. Şema değişiminin kapıda durması [kalite](kalite.md) ve [sözleşme](sozlesmeler.md) sayfalarına gider. Zamanlanmış işin kendisi orkestrasyonun konusudur. Aralık 2026 çizgisinde Airflow 3.4.1 bu işi taşıyabilir; pin [sürüm tablosunda](../ek/surum-tablosu.md) durur.

## Uygulama

Okuma, sürüm kimliği olmadan açılmaz. Parquet yazımı sütun türlerini manifestoya koyar.

=== "Yerel"

    ```python
    from pathlib import Path


    def egitim_yolu(kok: Path, surum: str) -> Path:
        if not surum or surum == "son":
            raise ValueError("somut surum gerekli")
        yol = kok / surum / "egitim.parquet"
        if not yol.is_file():
            raise FileNotFoundError(yol)
        return yol
    ```

=== "Kayıt"

    ```yaml
    giris:
      desen: degisiklik-yakalama
      format: iceberg
      anlik_goruntu: karar-ani
      gec_olay: sonraki-surum
    ```

`son` değeri bilinçli olarak reddedilir. Iceberg veya Delta anlık görüntüsünün kimliği `surum` alanına yazılır. Geç kalan olay, açık pencereye gizlice girmez; sonraki sürümün parçası olur.

!!! warning "Sık yapılan hata"

    Her gece tam tabloyu 'son.parquet' adıyla ezmek, dünkü eğitimin dosyasını yok eder.

    Geç kalan olayı açık pencereye kuralsız eklemek, aynı sürüm kimliğinin iki farklı içeriği taşımasına yol açar.

!!! tip "Bulutta yapmak"

    Nesne deposundaki bir lakehouse aynı üç deseni taşır. Eğitim işi, katalogdaki anlık görüntü kimliğini parametre alır. Kovadaki en yeni dosyayı listeleyip okumak, bu sayfanın reddettiği 'son' değerinin uzak halidir.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Eğitim yolu somut bir sürüm kimliği olmadan açılmıyor.
- [ ] Giriş deseni toplu, değişiklik yakalama veya akış olarak yazıyor.
- [ ] Geç kalan olayın hangi sürüme düşeceği kayıtta.

## Daha fazlası

- [Apache Iceberg belgesi](https://iceberg.apache.org/docs/latest/)
- [Delta Lake belgesi](https://docs.delta.io/)
