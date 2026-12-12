---
title: "Modül 16.7 — GPU izleme"
description: "GPU kullanımı, boşta kart ve DCGM sayaçlarıyla ayrılmış kapasitenin iş üretip üretmediğini okur."
tags: [dcgm, izleme, bos-kart]
level: ileri
duration: 25 dk
---

# Modül 16.7 — GPU izleme

!!! abstract "Bu bölümde"

- Kullanım, bellek, güç ve sıcaklığı aynı kart kimliğinde okursunuz.
- Boşta kart maliyetini tutar yazmadan operasyon sinyaline çevirirsiniz.
- Düşük kullanımı verimsiz iş ile boş havuz olarak ayırırsınız.

## Neden

Hafta sonu ısı haritası soluk kaldı. Cumartesi ve pazar dilimlerinde kartlar boş yazıyordu. Pazartesi fatura satırı ise düğümün bütün haftasını taşıyordu. Pod sayısı sıfırdı, düğüm havuzu ise açık kalmıştı. Ekip panoda kullanım grafiği olmadığı için havuzu kapatmayı düşünmedi. Boşta kapasite, iş bitince kendiliğinden kaybolmaz. Ölçek sıfıra inmedikçe ayrım sürer.

Hafta içi başka bir iş yüzde yüz pod sağlığıyla duruyordu. DCGM kullanım sayacı uzun pencerede düşüktü. Nöbetçi bunu da boş havuz sandı ve düğümü sildi. Silinen şey, veri yükleyicide tıkanmış bir eğitimdi. İki sinyal ayrı runbook, yani ayrı olay adımları, ister. Havuz boşsa ölçek küçülür. İş çalışıyor ve kullanım düşükse verimlilik sayfasına dönülür. Tutar bu ayrımın sonucudur, bu sayfanın içine yazılmaz.

## Kavram

GPU izlemenin çekirdeği DCGM sayaçlarıdır. DCGM_FI_DEV_GPU_UTIL hesap kullanımını, DCGM_FI_DEV_FB_USED çerçeve bellek doluluğunu, DCGM_FI_DEV_POWER_USAGE anlık gücü, sıcaklık sayacı ise ısıl durumu verir. Sayaç adı exporter'ın yayınladığı dizedir. Panoda kısaltma türetmeyin. Kart kimliği, düğüm ve GPU indeksi etiketlerinde durur. Etiket patlamasını önlemek için kullanıcı kimliği ve deneme kimliğini yüksek kardinaliteli etiket yapmayın. Onlar loga ve ara kaydın üst verisine yazılır.

Boşta GPU maliyeti, ayrılmış kapasitenin iş üretmeden açık kalmasıdır. Üretim, kullanım sayacının ve çalışan işin birlikte okunmasıdır. Pod yok, havuz açık, kullanım sıfırsa kapasite atıldır. Pod var, kullanım düşükse iş verimsizdir. İkisi de kart saati yazar. Kart saatini paraya çeviren tarife sağlayıcıdadır. Alarm eşiği bir politika seçimidir. Eşiği değişkende tutun, evrensel sabit diye bellemeyin. Pencere, kısa bir gürültüyü alarm etmesin diye birkaç örnek sürsün.

Isı haritası, gün ve saat diliminde doluluğu nitel gösterir. Gece ve hafta sonu boş şeritler, geliştirici işinin mesaiye sıkıştığını anlatır. Sürekli eğitim kuyruğu olan bir ekipte o şeritlerin dolu olması beklenir. Şerit boşsa kuyruk iş üretmiyordur ya da havuz mesai dışında kapanmalıdır. Şekil sentetik bir doluluktur. Kendi kümenizin ölçümü panoda ayrıca durur.

Alarm, sahip ve runbook ile tamamlanır. Boş havuz alarmı platform ekibine gider ve ölçek kararı ister. Düşük kullanımlı iş alarmı model sahibine gider ve profil ister. Susturma süresi işin içine yazılır. Süresiz susturma, hafta sonu boşluğunu kalıcı kılar. Metrik deposu olarak Prometheus, yani metrik toplama sistemi, kullanılıyorsa kazıma hedefi DCGM exporter hizmetidir. Hizmetin port adı kurulumdan okunur.

```mermaid
flowchart LR
  A["DCGM sayaçları"] --> B["Dışa aktarıcı"]
  B --> C["Metrik deposu"]
  C --> D["Kullanım panosu"]
  D --> E["Boşta kart alarmı"]
  E --> F["Kuyruk veya ölçek"]
```

Nasıl okunur? Soldan sağa ok, sayacın exporter üzerinden depoya ve panoya çıktığını, alarmın ise kuyruk ya da ölçek kararına bağlandığını gösterir. Son kutu, panodaki sayacı sahip ve runbook ile birlikte karara çevirir.

![Gün ve saat dilimine göre sentetik GPU doluluk](../assets/svg/s16-4-gpu-isi.svg)

*Şekil. Hafta sonu boş şerit, açık kalan havuzun iş üretmediğini nitel olarak gösterir.*

## Uygulama

Yerel fonksiyon, bir kullanım penceresinde eşiğin altında kalan örneklerin oranını hesaplar. Eşik, çağıranın politikasıdır. Kubernetes örneği, DCGM exporter hizmetini kazıyan bir ServiceMonitor'dur. Port adını servisten doğrulayın. Bulut örneği, düşük kullanım alarmını Prometheus kuralı olarak yazar. Eşik sayı olarak politikadır, fiyat olarak okunmaz.

=== "Yerel"

    ```python
    METRICS = {
        "util": "DCGM_FI_DEV_GPU_UTIL",
        "mem": "DCGM_FI_DEV_FB_USED",
        "power": "DCGM_FI_DEV_POWER_USAGE",
    }


    def idle_ratio(util_series, bound):
        if not util_series:
            raise ValueError("sayaç penceresi boş")
        quiet = sum(1 for value in util_series if value < bound)
        return quiet / len(util_series)
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: monitoring.coreos.com/v1
    kind: ServiceMonitor
    metadata:
      name: dcgm-exporter
      namespace: gpu-operator
    spec:
      selector:
        matchLabels:
          app: nvidia-dcgm-exporter
      namespaceSelector:
        matchNames:
          - gpu-operator
      endpoints:
        - port: gpu-metrics
          interval: 30s
          path: /metrics
    ```

=== "Bulut"

    ```yaml
    groups:
      - name: gpu.alerts
        rules:
          - alert: GpuIdleWhileRunning
            expr: "avg_over_time(DCGM_FI_DEV_GPU_UTIL[30m]) < 10"
            for: 30m
            labels:
              severity: ticket
              team: platform
            annotations:
              summary: Kart ayrılmış ve kullanım düşük
    ```


!!! warning "Sık yapılan hata"

- Yalnızca pod sayısına bakıp kartın dolu olduğunu ilan etmek. Kullanım sayacı ayrı bir zaman serisidir.
- Boş havuz ile verimsiz eğitimi aynı alarmda birleştirmek. Biri ölçek, diğeri profil runbook'una gider.

!!! tip "Bulutta yapmak"

Yönetilen izlemede DCGM exporter ile uygulama metriklerini aynı depoya, ayrı etiket ailesiyle yazın. Kart seri numarasını ve kullanıcı kimliğini etiket yapmayın. Bütçe alarmı kart saatine bağlanacaksa ekip etiketini bu sayaçların yanına, kayıt kuralıyla ekleyin. Tutarı tarife aracında bırakın.

## Kontrol

- [ ] Kullanım, bellek ve güç sayaçlarının gerçek DCGM adlarıyla aktığını gördüm.
- [ ] Boş havuz ile düşük kullanımlı iş için ayrı sahip ve ayrı runbook var.
- [ ] Alarm eşiğini politika olarak yazdım, fiyat olarak yazmadım.

## Daha fazlası

- [DCGM kullanıcı rehberi](https://docs.nvidia.com/datacenter/dcgm/latest/user-guide/index.html)
- [DCGM exporter](https://github.com/NVIDIA/dcgm-exporter)
- [Prometheus sorguları](https://prometheus.io/docs/prometheus/latest/querying/basics/)
- [FinOps](finops.md)
