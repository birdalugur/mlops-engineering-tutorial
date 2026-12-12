---
title: "Modül 16.8 — FinOps"
description: "Maliyet etiketi, bütçe alarmı, OpenCost, rezervasyon, spot ve ölçeği sıfıra indirmeyi nitel kurar."
tags: [finops, opencost, butce]
level: ileri
duration: 25 dk
---

# Modül 16.8 — FinOps

!!! abstract "Bu bölümde"

- Kart saatini ekip, proje ve kuyruk etiketine bölersiniz.
- Bütçe alarmını yüzde eşikle kurar, tutarı tarife aracında bırakırsınız.
- Rezervasyon, spot ve ölçeği sıfıra indirmeyi talep desenine bağlarsınız.

## Neden

Ay sonu fatura tek satır geldi. İçinde eğitim, not defteri ve unutulmuş bir deneme düğümü vardı. Etiket olmadığı için finans, tutarı eşit bölemeyeceğini söyledi ve tamamını platform ekibine yazdı. Araştırma ekibi kendi işinin küçük kaldığını iddia etti. Kanıt, podun üzerinde durmayan bir etiketti. Bölüşüm, iş bittikten sonra hatırlanarak yapılmaz. Etiket, pod doğarken yazılır.

Etiketler geldikten sonra ikinci boşluk göründü. Not defteri podları gece de kart tutuyordu. Kuyruk boştu. Rezervasyon ise yıl boyu açıktı ve deneme dalgası bitmişti. Taahhüt, dolu kuyruk için anlamlıdır. Dalga bitince ölçek sıfıra iner. Spot, ara kaydı olgun işin kesilebilir payıdır. Üç seçenek niteldir. Birim bedel, sağlayıcının güncel tarifesinden okunur. Bu sayfa tutar basmaz.

## Kavram

FinOps çerçevesi harcamayı görünür kılar, iyileştirir ve sürekli işletir. Görünürlük, etiketsiz satırın kaybolmasıyla başlar. Eğitim işinde asgari etiket kümesi ekip, proje, ortam ve kuyruk adıdır. Model adı da yarar. Kullanıcı kimliği etiket olmaz. Yüksek kardinalite hem metrik deposunu hem maliyet aracını şişirir. OpenCost, kümedeki kaynak talebini sizin sağladığınız fiyat modeliyle çarpıp bu etiketlere böler. Kubecost, benzer bölüşümü ürün olarak sunar. Fiyat modelini ders doldurmaz. Araç, modeli dışarıdan alır.

Bütçe alarmı, harcamanın anlaşılmış bütçeye oranıdır. Eşik yüzde olarak yazılır. Para birimi ve tavan, finans sistemindedir. Alarm düşünce sahip, kuyruğu mu kısacağını, not defterini mi kapatacağını, yoksa bütçeyi mi güncelleyeceğini runbook'tan, yani olay adımlarından, okur. Alarmın kendisi pod silmez. Otomatik silme, ara kaydı olmayan bir eğitimi de götürür. Önce bildirim, sonra insan kararı, sonra ölçek.

Rezervasyon, süresi konuşulmuş kapasite taahhüdüdür. Kuyruk yıl boyu doluysa taahhüt, peşin konuşulmuş yataktır. Kuyruk dalgalıysa taahhüt, boş günlerde atıl kapasite üretir. Spot, kesintiye açık havuzdur. Talep üzerine havuz, siz bırakana kadar kalır. Şekil bu üçü göreli çubuklarla anlatır. Çubuklar örnek katsayıdır. Satın alma kararı, ara kayıt olgunluğu ve talep şekliyle birlikte verilir. Bedel karşılaştırması tarife ekranında yapılır.

Scale-to-zero, ölçeği sıfıra indirme, talep yokken kopyanın ve düğüm havuzunun kapanmasıdır. Boş not defteri ve boş etkileşimli pod bu kapanmanın adayıdır. Bitmesi gereken eğitim işi kuyrukta bekler, havuz iş kabul edince açılır. Kuyruk kotası ile havuz ölçeği aynı cümlede yazılır. Kota dolu, havuz sıfırsa iş kabul edilir ama yerleşecek düğüm yoktur. O gecikme, runbook'ta ölçek süresidir.

```mermaid
flowchart LR
  A["Ekip etiketi"] --> B["Kullanım kaydı"]
  B --> C["OpenCost bölüşümü"]
  C --> D["Bütçe alarmı"]
  D --> E["Rezervasyon veya spot"]
  E --> F["Ölçek sıfır"]
```

Nasıl okunur? Soldan sağa ok, etiketin kullanım kaydına, kaydın bölüşüme ve alarmın kapasite seçimine bağlandığını gösterir. Son kutu, talep bitince kopyanın ve havuzun kapanmasını anlatır.

![Rezervasyon ve spot için göreli örnek katsayı](../assets/svg/s16-3-spot-maliyet.svg)

*Şekil. Çubuklar tarife listesi olarak okunmaz. Kesinti ve taahhüt aynı grafikte durur.*

## Uygulama

Yerel fonksiyon, ekip ve proje anahtarına kart-saat biriktirir. Çarpım para birimi taşımaz. Paraya çevirme tarife modelindedir. Kubernetes örneği, ad alanı etiketini ve gece kapanacak bir not defterinin sıfır kopyasını yazar. Bulut örneği, bütçe alarmını yüzde eşikle kurar. Tavan tutarı bu dosyada durmaz.

=== "Yerel"

    ```python
    def kart_saat(rows):
        total = {}
        for row in rows:
            key = (row["team"], row["project"])
            used = row["gpu"] * row["hours"]
            total[key] = total.get(key, 0) + used
        return total


    rows = [
        {"team": "arastirma", "project": "ranker", "gpu": 2, "hours": 3},
        {"team": "sirama", "project": "ranker", "gpu": 1, "hours": 5},
    ]
    print(kart_saat(rows))
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Namespace
    metadata:
      name: ml-train
      labels:
        team: arastirma
        project: ranker
        env: prod
    ---
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: gpu-notebook
      namespace: ml-train
    spec:
      replicas: 0
      selector:
        matchLabels:
          app: gpu-notebook
      template:
        metadata:
          labels:
            app: gpu-notebook
            team: arastirma
            project: ranker
        spec:
          containers:
            - name: notebook
              image: notebook:local
              resources:
                limits:
                  nvidia.com/gpu: "1"
    ```

=== "Bulut"

    ```yaml
    alerts:
      - name: egitim-butce
        window: monthly
        basis: percent
        threshold: 80
        group_by:
          - team
          - project
        notify: finops-kanal
    tariff: external
    ```


!!! warning "Sık yapılan hata"

- Etiketi fatura geldikten sonra pod günlüğünden türetmek. Bölüşüm, iş doğarken yazılan etikete bakar.
- Bütçe alarmına para tutarı gömüp eşiği depoda sabitlemek. Tavan finans sisteminde, depoda yüzde ve sahip durur.

!!! tip "Bulutta yapmak"

Yönetilen kümede OpenCost fiyat modelini sağlayıcının liste tarifesine bağlayın ve modeli depoda sayı olarak tekrar etmeyin. Kubecost kullanıyorsanız aynı etiket kümesini geçirin. Not defteri dağıtımının kopya sayısı, kuyruk boşken sıfır olacak şekilde bir ölçek kuralına bağlansın.

## Kontrol

- [ ] Ekip, proje, ortam ve kuyruk etiketleri iş manifestosunda duruyor.
- [ ] Bütçe alarmı yüzde eşik taşıyor ve tutar yazmıyor.
- [ ] Boş not defteri ile bitmesi gereken eğitim işinin ölçek kuralını ayırdım.

## Daha fazlası

- [FinOps çerçevesi](https://www.finops.org/framework/)
- [OpenCost belgesi](https://www.opencost.io/docs/)
- [OpenCost API](https://opencost.io/docs/integrations/api/)
- [Sürdürülebilirlik](surdurulebilirlik.md)
