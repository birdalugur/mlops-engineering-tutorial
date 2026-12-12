---
title: "Modül 10.5 — Performans"
description: "Dinamik batch, eşzamanlılık ve yük testi ile p95 gecikmesini SLO'ya yaklaştırır."
tags: ["performans", "batching", "locust", "slo"]
level: ileri
duration: "25 dk"
---

# Modül 10.5 — Performans

!!! abstract "Bu bölümde"

    - Tekil istekle hızlı, yük altında yavaş kalan bir servisi görürsünüz.
    - Dinamik batch'in gecikme ve verim takasını okursunuz.
    - Locust veya k6 raporunu SLO ile karşılaştırırsınız.

## Neden

Geliştirici tek istekte 12 ms ölçer ve SLO'nun tuttuğunu yazar. Öğle yükünde p95 400 ms'dir. İstekler tek tek GPU'ya gider, GPU çekirdeği dolmaz, kuyruk büyür. Dinamik batch kapalıdır. Eşzamanlılık 1'dir. Ölçüm, boş bir makinede yapılmıştır. Yük testi yoktur.

Performans, tek isteğin süresi değildir. Verim, saniyede biten istek sayısıdır. İkisi birlikte hareket etmez. Batch penceresi verimi artırır, pencere kadar da gecikme ekler. Görsel bu takası gösterir. Karar, SLO'nun p95 sınırının içinde en yüksek verimi seçmektir.

## Kavram

Dinamik batch, kısa bir süre gelen istekleri tek bir tensör yapar. Pencere uzadıkça GPU verimi artar, her isteğin bekleyişi de artar. Pencere SLO'dan küçük seçilir. Eşzamanlılık, aynı model kopyasının kaç istek kabul edeceğidir. CPU'da çekirdek sayısı, GPU'da bellek sınırı bu sayıyı keser. Sayıyı bellek taşana kadar artırmak, çökme ile verimi değiştirir.

Nicemleme (quantization), ağırlığı daha dar sayıya indirir ve bazı modellerde gecikmeyi düşürür. Skor farkı, format dersindeki karşılaştırma gibi ölçülür. Fark eşiği aşılırsa hız kazanımı alias'ı taşımaz. Profil, hangi katmanın süreyi yediğini gösterir. Profil olmadan replika artırmak, yavaş katmanı çoğaltır.

Yük testi Locust veya k6 ile yapılır. Senaryo, beklenen geliş oranını ve gövde boyutunu kullanır. Rapor p50, p95, p99 ve hata oranını yazar. Karşılaştırma SLO cümlesiyledir. Tek kullanıcılı `curl` süresi rapora girmez. Test, stage alias'ına gider, prod champion'a yük bindirmez. Soğuk başlangıç ayrı bir ölçüdür ve Knative sıfır ölçeğinde ilk isteğin süresidir.

```mermaid
flowchart LR
  A["İstekler"] --> B["Batch penceresi"]
  B --> C["Runtime"]
  C --> D["p95"]
  D --> E["SLO karşılaştırması"]
```

Nasıl okunur? İstekler pencere kutusunda birleşir, runtime tek çağrı yapar, p95 ölçülür. SLO karşılaştırması en sondadır. Pencere atlanırsa her istek runtime'a ayrı ok olur ve verim düşer.

![Dinamik batch'in gecikme ve verim etkisi](../assets/svg/s10-2-latency-throughput.svg)

*Şekil. Pencere büyüdükçe verim artar, gecikme de artar. Seçim, SLO çizgisinin altındaki en yüksek verimdir.*

## Uygulama

Fonksiyon pencereyi SLO'nun altında tutar ve p95 ölçümünü sınırla karşılaştırır. Pencere, SLO'nun kendisi kadar büyükse kuyruk daha ilk istekte bütçeyi yer.

```python
def batch_uygun(pencere_ms: float, p95_ms: float, slo_ms: float) -> bool:
    if pencere_ms >= slo_ms:
        return False
    if p95_ms > slo_ms:
        return False
    return True
```

Pencere 100 ms ve SLO 80 ms ise fonksiyon `False` döner. p95 40, pencere 10, SLO 80 ise `True` döner. Locust raporu bu üç sayıyı üretir. `curl` ile ölçülen tek süre bu fonksiyona girmez. Test stage alias'ına gider.

!!! warning "Sık yapılan hata"

    - Tek kullanıcılı süreyi SLO kanıtı saymak. Kanıt, hedef geliş oranındaki p95 raporudur.
    - Batch penceresini SLO'dan büyük seçmek. İstek, model çalışmadan bütçeyi bekleyerek yer.

!!! tip "Bulutta yapmak"

    Bulutun yük testi aracı aynı raporu üretebilir. GPU profili, bulutun izleme ajanıyla veya runtime'ın kendi metriğiyle alınır. Test trafiğini prod alias'ına bindirmek SLO'yu ölçerken bozar. Stage kopyası aynı imaj özünü kullanır. Ücret, test süresince ayakta kalan replikadır.

## Kontrol

- [ ] Yük raporu p95 ve hata oranını SLO cümlesiyle yan yana yazar.
- [ ] Batch penceresi SLO'dan kısadır.
- [ ] Nicemleme varsa skor farkı kayda yazılmıştır ve eşik altındadır.

## Daha fazlası

- [Locust](https://docs.locust.io/)
- [k6](https://grafana.com/docs/k6/latest/)
