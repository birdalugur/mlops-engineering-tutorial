---
title: "Modül 07.4 — Dagster"
description: "Yazılım tanımlı varlık, asset check ve sensör ile eğitim çıktısını sahiplendirir."
tags: ["dagster", "asset", "asset-check"]
level: orta
duration: "25 dk"
---

# Modül 07.4 — Dagster

!!! abstract "Bu bölümde"

    - Görev yerine varlık yazmanın eğitim hattında neyi değiştirdiğini görürsünüz.
    - Asset check ile metrik eşiğini maddileştirmenin parçası yaparsınız.
    - Sensörün yeni varlık olayında yayını nasıl uyandırdığını okursunuz.

## Neden

Üç takım her gece aynı müşteri tablosunu yeniden hesaplar. Biri notebook, biri SQL işi, biri de eğitim öncesi geçici bir csv kullanır. Sabah AUC oynaktır çünkü üç tablonun satır sayıları farklıdır. Kimse tablonun sahibini, tazelik süresini ve hangi kodun ürettiğini gösteremez. Dagster arayüzünde bu tablo bir varlık olarak yoktur; bu yüzden varlık grafı da yoktur.

İkinci gün biri varlığı tanımlar ama kontrol yazmaz. Varlık her gece maddileşir, AUC 0,62 olsa da yeşil kalır. Yayın işi varlığın güncellendiğini görünce modeli champion alias'ına taşır. Varlık vardır, kalite sözleşmesi yoktur. Asset check tam bu boşluğu kapatır: maddileşme ile geçiş ayrı olaylardır.

## Kavram

Software-defined asset, bir tablonun, modelin veya raporun kodla tanımlanmış halidir. `@asset` fonksiyonu hem hesaplamayı hem kimliği taşır. Bağımlılık, argüman adıyla kurulur: `model_kaydi(egitim_satiri)` önce `egitim_satiri` varlığını ister. Graf, görev listesinden çok veri ürünlerinin haritasıdır. Aynı tabloyu ikinci kez tanımlamak, grafda iki düğüm açar; sahiplik dağılır. Tek düğüm, tek sahip, tek tazelik beklentisi.

Asset check, varlığın yanında duran bir doğrulamadır. AUC eşiği, satır sayısı, şema veya boş bölüm kontrolü burada yaşar. Kontrol başarısızsa maddileşme duruma göre yine yazılmış olabilir; yayın otomasyonu kontrol geçmeden alias taşımaz. Bu ayrımı runbook'da açık yazın. Sensör, bir varlık olayını dinler ve başka bir iş için `RunRequest` üretir. Sensör, olayın kendisini kalite saymaz. Kalite, check sonucudur.

Dagster'da tanım `Definitions` nesnesinde toplanır: varlıklar, kontroller, işler, sensörler ve kaynaklar. Kaynak, nesne deposu veya ambar bağlantısıdır ve ortamla değişir. Kod aynı kalır, kaynak tanımı dev, stage ve prod için ayrılır. Bu sayfa [test ve ortam](test-ortam.md) ile aynı ilkeyi paylaşır. Airflow Asset'i bir olay adı taşır. Dagster varlığı, olayın yanında hesaplayan fonksiyonu ve kontrolü de grafda gösterir.

```mermaid
flowchart LR
  A["Eğitim satırı"] --> B["Model kaydı"]
  B --> C["AUC kontrolü"]
  C --> D["Yayın sensörü"]
  D --> E["Champion alias"]
```

Nasıl okunur? Ok, satır varlığından model kaydına, oradan kontrole ve ancak kontrolden sonra sensöre gider. Champion alias, kontrol kutusunun ardından gelir.

![Dagster varlık grafı çizimi](../assets/svg/s07-2-asset-graph.svg)

*Şekil. Düğümler tablolar ve modeldir; oklar fonksiyon argümanındaki bağımlılıktır.*

## Uygulama

İki varlık ve bir kontrol aynı `Definitions` içindedir. Kontrol 0,80 altındaki AUC'de `passed=False` döner. Yayın kodu bu bayrağı okumadan alias değiştirmez.

```python
import dagster as dg


@dg.asset
def egitim_satiri() -> int:
    return 2400


@dg.asset
def model_kaydi(egitim_satiri: int) -> str:
    if egitim_satiri < 1000:
        raise ValueError("satir sayisi esik altinda")
    return "churn"


@dg.asset_check(asset=model_kaydi)
def auc_kapisi() -> dg.AssetCheckResult:
    auc = 0.86
    return dg.AssetCheckResult(
        passed=auc >= 0.80,
        metadata={"auc": dg.MetadataValue.float(auc)},
    )


defs = dg.Definitions(
    assets=[egitim_satiri, model_kaydi],
    asset_checks=[auc_kapisi],
)
```

`dg.Definitions` yüklenince grafda iki varlık ve bir kontrol görünür. Satır 400 olsaydı `model_kaydi` istisna ile durur, kontrol hiç çalışmaz. AUC 0,70 iken kontrol kırmızı olur ve sensör yayın işini açmaz. Görsel karşılık bu sayfadaki varlık grafıdır.

!!! warning "Sık yapılan hata"

    - Aynı tabloyu üç kod yolunda yeniden hesaplamak. Grafda tek varlık kalır, diğer işler onu bağımlılık olarak alır.
    - Kontrol kırmızı iken sensörü alias taşımakla görevlendirmek. Sensör `RunRequest` üretir, alias kararı kontrolün `passed` alanına bakar.

!!! tip "Bulutta yapmak"

    Dagster Cloud veya kendi kümenizdeki dagster-webserver ve daemon aynı `Definitions` paketini çalıştırır. Kullanıcı kodu bir imajdır, daemon o imajı iş olarak başlatır. Meta veri tabanı kontrol sonuçlarını saklar. Bölge seçimini veri kovasıyla aynı tutun. Fiyatı sağlayıcı sayfasından okuyun.

## Kontrol

- [ ] Müşteri tablosu grafda tek varlıktır ve sahibi kod incelemesinde görünür.
- [ ] AUC 0,80 altında asset check başarısız olur, champion alias hareket etmez.
- [ ] Ortam kaynağı kodun içinde sabit kova adı taşımaz; kaynak tanımı ortamla değişir.

## Daha fazlası

- [Dagster software-defined assets](https://docs.dagster.io/guides/build/assets)
- [Dagster asset checks](https://docs.dagster.io/guides/test/asset-checks)
