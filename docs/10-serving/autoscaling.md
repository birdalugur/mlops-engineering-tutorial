---
title: "Modül 10.8 — Autoscaling"
description: "HPA, KEDA ve GPU düğümü ile replikayı kuyruk ve gecikmeye bağlar."
tags: ["hpa", "keda", "autoscaling"]
level: ileri
duration: "25 dk"
---

# Modül 10.8 — Autoscaling

!!! abstract "Bu bölümde"

    - CPU yüzdesine bakıp kuyruğu görmeyen bir ölçeği görürsünüz.
    - HPA, KEDA ve GPU node pool'un neyi ölçtüğünü ayırırsınız.
    - Sıfıra inmenin soğuk başlangıç bedelini SLO'ya yazarsınız.

## Neden

HPA, pod CPU'su yüzde 50'yi geçince replika ekler. Model GPU'da çalışır, CPU yüzde 10'dur, istek kuyruğu ise 2.000'dir. HPA sakin görünür, p95 SLO'yu aşar. Akşam kuyruk boşalır, replika inmez çünkü minimum üç yazılmıştır ve kimse güncellememiştir. GPU düğümü de boşta fatura yazar.

Ölçek, doluluk sinyaline bakmalıdır. CPU sinyali CPU işi içindir. Kuyruk derinliği, tüketici işi içindir. GPU bellek veya eşzamanlı istek, GPU servisi içindir. Sıfıra inmek Knative modunda mümkündür ve ilk istek soğuk başlangıç kadar bekler. Bu bekleme SLO'nun dışındaysa taban replika bir kalır.

## Kavram

HorizontalPodAutoscaler, bir metrikle replika sayısını değiştirir. Varsayılan metrik CPU veya bellek isteğine göredir. İstek yazılmamışsa yüzde anlamsızdır. Özel metrik, istek başı gecikme veya eşzamanlı istek olabilir. KEDA, kuyruk uzunluğu, konu birikimi veya cron gibi dış sinyalle aynı HPA'yı besler. Batch skor kuyruğu KEDA ile ölçeklenir. Çevrimiçi pod CPU ile ölçeklenir. İkisi aynı sinyalde birleşmez.

GPU ölçeği iki katmandır. Pod replikası bir GPU ister. Düğüm havuzu o GPU'yu açar. Pod hazır, düğüm yoksa pod pending kalır. Node pool'un açılması dakika sürer. Bu süre, canary analizinin içine girer. Aksi halde analiz, pending pod'u hata sanır veya tersine trafik vermeden yeşil sayar. Taban ve tavan replika yazılır. Tavan, maliyet kapağıdır. Taban, soğuk başlangıcı kabul edip etmediğinizin cevabıdır.

KServe Standard modda HTTP sıfır ölçek yoktur, HPA tavanı belirler. Knative modda sıfır mümkündür. Karar, [KServe](kserve.md) dersindeki modla aynı cümlede yazılır. Ölçek olayının kendisi bir yayın değildir. Yeni öz, ölçek artsa da canary ağırlığıyla gelir.

```mermaid
flowchart LR
  A["Kuyruk veya CPU"] --> B["KEDA veya HPA"]
  B --> C["Replika"]
  C --> D["GPU düğümü"]
  D --> E["SLO"]
```

Nasıl okunur? Sinyal ölçekleyiciye gider, ölçekleyici replika ister, GPU işinde düğüm de açılır. SLO en sondadır. Sinyal yanlışsa replika artsa da SLO tutmaz.

![Ölçek artınca verimin gecikmeyle ilişkisi](../assets/svg/s10-2-latency-throughput.svg)

*Şekil. Replika, pencere ve düğüm aynı gecikme eğrisini etkiler. Yalnızca CPU yüzdesi eğriyi açıklamaz.*

## Uygulama

Fonksiyon kuyruk derinliğine göre hedef replikayı söyler. Tavan aşılmaz. Kuyruk sıfır ve taban 1 ise 1 döner, sıfıra inmez. Sıfır ancak `sifira_izin` doğruysa döner.

```python
def replika(kuyruk: int, tavan: int, sifira_izin: bool) -> int:
    if kuyruk <= 0:
        return 0 if sifira_izin else 1
    hedef = max(1, kuyruk // 100)
    return min(hedef, tavan)
```

Kuyruk 0 ve sıfıra izin yoksa 1 döner. Kuyruk 450 ise hedef 4'tür, tavan 3 ise 3 döner. Bu sayı HPA veya KEDA'nın üst sınırı olarak manifestte durur. GPU düğümü bu sayı kadar kart açamayacaksa pod pending kalır ve olay ayrıca izlenir.

!!! warning "Sık yapılan hata"

    - GPU servisini CPU yüzdesiyle ölçeklemek. CPU sakin, kuyruk dolu kalır. Sinyal kuyruk, eşzamanlı istek veya GPU metriğidir.
    - Knative dışında sıfır replika yazmak. Standard modda taban birdir. Sıfır, Knative modunun ve SLO'nun birlikte verdiği karardır.

!!! tip "Bulutta yapmak"

    Bulutun düğüm otomatik ölçeği GPU havuzunu açar. Havuzun minimumu gece sıfırsa ilk istek düğüm süresini de bekler. Yönetilen uç nokta kendi ölçeğini sunuyorsa sinyalini kuyruğa bağlayın, sabit replika bırakmayın. Kart saati konsoldan okunur.

## Kontrol

- [ ] Çevrimiçi GPU servisinin ölçek sinyali CPU yüzdesi değildir.
- [ ] Tavan replika manifestte yazılıdır ve maliyet kapağı olarak durur.
- [ ] Sıfıra inen servis Knative modundadır ve soğuk başlangıç SLO notuna yazılmıştır.

## Daha fazlası

- [Horizontal Pod Autoscaler](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/)
- [KEDA](https://keda.sh/docs/latest/)
