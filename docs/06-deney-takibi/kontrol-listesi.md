---
title: "Modül 06 — Kontrol listesi"
description: "Modülün bittiğini, kayıtlı modelin commit, veri ve parametreyle tek bakışta bulunmasıyla kabul eder."
tags: [kontrol, mlflow, lineage]
level: orta
duration: "15 dk"
---

# Modül 06 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Tamamlanmayı, model kimliğinden üç köken alanına yürüyerek tanımlarsınız.
    - Sunucu, arama, değerlendirme ve ekip akışı maddelerini tek listede birleştirirsiniz.
    - Kırmızı maddeyi laboratuvar sorgusuna geri bağlarsınız.

## Neden

Arayüz açılıyor diye modül kapanmış sayılır. Model dosyası durur, commit boştur, veri özeti boştur, elli denemenin kırk dokuzu silinmiştir. Kontrol listesi arayüzün ayakta olmasını değil, geri yürüyüşün cevap vermesini arar.

Kapanış cümlesi şudur. Herhangi bir kayıtlı modelin hangi commit, veri ve parametreyle üretildiği tek bakışta bulunur. Özellik sürümü bu bakışın üçüncü kimliğidir.

Arayüzün açılması bu bakışı kanıtlamaz. Kanıt, model kimliğinden okunan commit, veri özeti, özellik sürümü ve tohumun dolu olmasıdır. Budanan denemeler aynı deneyde durur. Not, bir sonraki kişinin aynı sorguyu uzak adreste de çalıştıracağı kadar somut olmalıdır.

## Kavram

Gözlem, bir sorgunun üç dolu alan basmasıdır. Alanlar commit, veri sürümü ve özellik sürümüdür. Tohum ve kesim aynı bakışta durur. Biri boşsa madde kırmızıdır.

Sunucu maddesi, kaydın dizüstü klasöründe olmadığını söyler. Arama maddesi, elli denemenin ve budananların durduğunu söyler. Değerlendirme maddesi, taban run ve dilim metriğinin yazıldığını söyler. Akış maddesi, deney adının kişisel olmadığını söyler.

Kırmızı madde [lab](lab.md) sorgusunun yeniden çalıştırılmasıdır. Yeni bir görselleştirme aracı eklemek maddeyi kapatmaz. Sarmalayıcı, boş alanı zaten reddetmelidir. Reddetmiyorsa önce sarmalayıcı düzeltilir.

Kapanış notu model kimliğini ve üç dizeyi taşır. Not, sonraki kayıt defteri modülünün girdisidir. Not olmadan model, üretim adayı etiketi almaz.

```mermaid
gantt
  title Modul 06 kapanis sirasi
  dateFormat YYYY-MM-DD
  section Kapilar
  Sunucu saglik :a1, 2026-12-01, 1d
  Elli deneme :a2, 2026-12-02, 1d
  Koken sorgusu :a3, 2026-12-03, 1d
  Aday etiketi :a4, 2026-12-04, 1d
```

**Nasıl okunur?** Şerit sunucu sağlığından elli denemeye, oradan köken sorgusuna ve aday etiketine gider. Aday etiketi, sorgu üç alanı basmadan yazılmaz.

![Modül 06 kapak görseli](../assets/svg/s06-banner.svg)

*Şekil. Kontrol listesi, kapaktaki çalıştırma kaydını tek bir geri yürüyüşte kapatır.*


Sorgu [lab](lab.md) sayfasındadır. Alanların anlamı [lineage](lineage.md), [değerlendirme](degerlendirme.md) ve [iş akışı](is-akisi.md) dosyalarındadır. Sunucu [Tracking](mlflow-tracking.md) bölümündeki iki depodur.

## Uygulama

Kapanış fonksiyonu, model kimliği ve üç alan olmadan modülü bitmiş saymaz.

=== "Yerel"

    ```python
    def modul_bitti(model_id: str, koken: dict[str, str]) -> bool:
        if not model_id:
            return False
        for alan in ("commit", "veri_surumu", "feature_surumu", "tohum"):
            if not koken.get(alan):
                return False
        return True
    ```

=== "Komut"

    ```bash
    curl -fsS http://127.0.0.1:5000/health
    MLFLOW_TRACKING_URI=http://127.0.0.1:5000 python labs/06-mlflow/koken.py --deney dolandiricilik
    ```

`modul_bitti` yanlışsa laboratuvar komutları tekrarlanır. Sağlık ucu dönmüyorsa önce Compose yığını kontrol edilir. Komutlar repo kökünden çalışır.

!!! warning "Sık yapılan hata"

    Arayüzde bir grafik göründü diye köken alanlarını okumadan modülü kapatmak, kapanış cümlesini ölçmeden geçmektir.

    Budanan denemeleri temizleyip elli denemeyi tamamlandı saymak, arama geçmişini eksiltir.

!!! tip "Bulutta yapmak"

    Aynı sorgu uzak URI ile de çalışır. Üç alan uzak kayıtta boşsa modül açıktır. Yönetilen arayüzün gösterdiği dosya adı, commit alanının yerine geçmez.

## Kontrol

Modül, aşağıdaki maddelerin hepsi gözlemlenince tamamlanmış sayılır.

- [ ] Kayıt sunucusu sağlık dönüyor ve artefakt nesne deposunda.
- [ ] Bir model kimliğinden commit, veri sürümü, özellik sürümü ve tohum okunuyor.
- [ ] Elli deneme ve budananlar aynı deneyde duruyor.
- [ ] Deney adı kişisel değil, aday etiketi kapıdan geçmiş çalıştırmaya ait.

## Daha fazlası

- [MLflow belgesi](https://mlflow.org/docs/latest/)
- [MLflow 3 geçiş notu](https://mlflow.org/docs/latest/ml/mlflow-3/)
