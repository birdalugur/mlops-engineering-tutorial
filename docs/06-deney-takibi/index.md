---
title: "Modül 06 — Deney Takibi"
description: "Kod, veri, parametre, metrik ve artefaktı tek bir çalıştırma kaydında izlenebilir kılar."
tags: [mlflow, deney, lineage, optuna]
level: orta
duration: "20 dk"
---

# Modül 06 — Deney Takibi

!!! abstract "Bu bölümde"

    - Kazanan skorun hangi commit ile üretildiğinin kaybolduğu günü görürsünüz.
    - Çalıştırma, deney, parametre, metrik ve artefaktın görevlerini ayırırsınız.
    - Modül sonunda kayıtlı bir modelin kökenine tek bakışta ineceksiniz.

## Neden

Cuma günü 0,84 F1 basan bir model pazartesi kimse tarafından bulunamaz. Defter silinmiş, dosya adı `model_final_v3` olmuştur, tohum ve veri özeti not edilmemiştir. Üretim, bu dosyayı ister. Ekip üç gün boyunca yakın skorlu başka bir dosyayı aday gösterir. Yakın skor, aynı model değildir.

Deney takibi, her çalıştırmayı bir kimlik yapar. Kimlik; kod commit'ini, veri sürümünü, özellik sürümünü, parametreleri, metrikleri ve artefakt adresini birlikte taşır. Aralık 2026 çizgisinde kayıt sunucusu MLflow 3.18.1 olabilir. Pin [sürüm tablosundadır](../ek/surum-tablosu.md). Amaç daha çok grafik değil, geri dönülebilir bir köken izidir.

## Kavram

Çalıştırma, bir eğitimin tek denemesidir. Deney, aynı soruya bakan çalıştırmaların grubudur. Parametre, denemeden önce seçilen değerdir. Metrik, denemeden sonra ölçülen sayıdır. Artefakt, model gövdesi, metrik dosyası veya çizimdir. Bu beşli karışınca 'skor' diye saklanan şey bir sohbet cümlesine döner.

Kayıt, iki depoya ayrılır. Metadatayı sorgulanabilir bir depo tutar. Ağır gövdeyi nesne deposu tutar. İstemci yalnız kayıt sunucusunun adresini bilir. Dizüstü diski, ekip kaydı değildir. Sunucu ayakta değilse çalıştırma açılmaz, skor yerel bir klasöre gizlice yazılmaz.

Karşılaştırma, aynı deneyin içindeki çalıştırmalar arasında yapılır. Farklı veri kesimleri veya farklı özellik sürümleri aynı liderlik tablosuna konmaz. Tablo, parametre ile metriği birlikte gösterir. Tek bir metrik sütunu, kötü bir dilimi gizler. Dilim metrikleri de çalıştırmaya yazılır.

Köken, çalıştırmayı veri ve model kaydına bağlar. Model Registry (model sürümlerinin yaşam döngüsü kaydı) sonraki modülün işidir. Bu modül, kayda girecek modelin hangi çalıştırmadan çıktığını sağlam bırakır. Kayıtsız bir dosya, kayıt defterine aday olmaz.

```mermaid
flowchart LR
  A["Kod ve veri"] --> B["Çalıştırma"]
  B --> C["Parametre"]
  B --> D["Metrik"]
  B --> E["Artefakt"]
  C --> F["Karşılaştırma"]
  D --> F
  E --> G["Model adayı"]
```

**Nasıl okunur?** Kod ve veri bir çalıştırma açar. Çalıştırma parametre, metrik ve artefaktı yazar. Karşılaştırma parametre ile metriğe, model adayı ise artefakta bakar.

![Modül 06 kapak görseli](../assets/svg/s06-banner.svg)

*Şekil. Deney takibi, çalıştırmayı parametre, metrik ve artefakt olarak üçe ayırır.*

![Modülün kurstaki yeri](../assets/svg/s06-konum.svg)

*Şekil. Modül 06, Feature Store sonrasında ve orkestrasyondan önce durur.*

![Paralel koordinat karşılaştırması](../assets/svg/s06-1-paralel-koordinat.svg)

*Şekil. Her çizgi bir çalıştırmadır; parametre eksenleri ile metrik ekseni aynı bakışta okunur.*


Gerekçe [neden deney takibi](neden.md), sunucu [MLflow Tracking](mlflow-tracking.md), model merkezli kayıt [MLflow 3](mlflow-3.md) sayfalarındadır. Arama [hiperparametre](hpo.md), köken [lineage](lineage.md) dosyasındadır. Terimler [sözlüktedir](../ek/sozluk.md).

## Uygulama

Çalıştırma, commit ve özellik sürümü yoksa metrik yazmaz. Adres ortamdan gelir.

=== "Yerel"

    ```python
    import os


    def calistirma_baglami() -> dict[str, str]:
        zorunlu = ("GIT_COMMIT", "VERI_SURUMU", "FEATURE_SURUMU", "MLFLOW_TRACKING_URI")
        eksik = [ad for ad in zorunlu if not os.environ.get(ad)]
        if eksik:
            raise RuntimeError("eksik " + ",".join(eksik))
        return {ad: os.environ[ad] for ad in zorunlu}
    ```

=== "Kayıt"

    ```yaml
    deney: dolandiricilik
    zorunlu_parametreler:
      - commit
      - veri_surumu
      - feature_surumu
      - tohum
    ```

Dört alan dolmadan `start_run` çağrısı açılmaz. Yerel `./mlruns` klasörü ekip kaydı sayılmaz. URI, [Compose](../02-temeller/compose.md) yığınındaki sunucuyu gösterir.

!!! warning "Sık yapılan hata"

    Skoru bir hesap tablosuna yapıştırmak, artefakt ile parametreyi iki hafta içinde birbirinden koparır.

    Farklı veri kesimlerini aynı deney tablosunda sıralamak, şanslı bir bölmeyi daha iyi bir model gibi gösterir.

!!! tip "Bulutta yapmak"

    Yönetilen bir deney hizmeti aynı beşliyi tutar. İstemcideki adres değişir, zorunlu parametreler değişmez. Nesne kovası kurumun bölgesindedir. Dizüstü diski yedek kabul edilmez.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Her skorun commit, veri sürümü ve özellik sürümü parametre olarak duruyor.
- [ ] Metadatayı ile artefakt ayrı depolarda ve sunucu adresi ortamdan geliyor.
- [ ] Farklı kesimler aynı liderlik tablosunda karışmıyor.

## Daha fazlası

- [MLflow belgesi](https://mlflow.org/docs/latest/)
- [MLflow 3 geçiş notu](https://mlflow.org/docs/latest/ml/mlflow-3/)
