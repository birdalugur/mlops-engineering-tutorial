---
title: "Modül 11.8 — Ölçekleme"
description: "Karpenter veya Cluster Autoscaler, node pool, spot ve PriorityClass ile kümeyi büyütür."
tags: ["karpenter", "spot", "node-pool"]
level: ileri
duration: "25 dk"
---

# Modül 11.8 — Ölçekleme

!!! abstract "Bu bölümde"

    - GPU pod'unun saatlerce Pending kalmasının düğüm tarafını görürsünüz.
    - Eğitim ve servis havuzlarını ayırırsınız.
    - Spot kesintisinin idempotent işte nasıl örtüldüğünü yazarsınız.

## Neden

HPA replika ister, GPU isteği pod'da yazılır, düğüm havuzunun maksimumu sıfır GPU'dır. Pod `Pending` kalır, olay `Insufficient nvidia.com/gpu` der. Ekip servisi suçlar. Eksik olan, pod ölçeği ile düğüm ölçeğinin ayrı katman olmasıdır. Servis havuzu CPU düğümündedir. Eğitim havuzu GPU düğümündedir. İkisi aynı pool'da karışınca skor pod'u pahalı karta, eğitim de anlık kesintiye oturur.

Spot düğüm ucuzdur ve geri alınır. Geri alma, checkpoint'i olmayan bir eğitimi baştan başlatır. Idempotent iş ve checkpoint varsa kesinti yeniden denemedir. Yoksa spot, ucuz bir veri kaybıdır.

## Kavram

Cluster Autoscaler, pending pod'un isteğine göre düğüm grubunu büyütür ve boş düğümü küçültür. Karpenter, grup kısıtını daha esnek bir NodePool ile karşılar ve uygun örneği kendisi seçer. İkisi birden aynı etiketi yönetirse düğüm iki kez açılır veya birbiriyle yarışır. Biri seçilir. Seçim, kümenin zaten kullandığı araçtır.

Node pool ikiye ayrılır. Servis havuzu sabit veya az değişen CPU ve bellek düğümüdür, kesinti bütçesi dardır. Eğitim havuzu GPU ister, spot olabilir, önceliği düşüktür. PriorityClass, küme dolunca hangi pod'un önce atılacağını söyler. Eğitim, servisin önüne geçmez. Servis preemption yemez.

Spot, eğitim havuzunun maliyet koludur. İş, bölünebilir ve aynı girdiyle aynı çıktıyı yazıyorsa spot uygundur. Kesinti sinyali gelince checkpoint yazılır. Checkpoint yoksa havuz on-demand kalır. Bu bir fiyat tablosu değildir. Karar, kesintinin işi bozup bozmadığıdır. Sayı konsoldan okunur. Tavan, hem pod replikasındadır hem düğüm havuzundadır. İkisi de kodda durur.

```mermaid
flowchart LR
  A["Pending pod"] --> B["Düğüm ölçekleyici"]
  B --> C["Servis havuzu"]
  B --> D["Eğitim havuzu"]
  D --> E["Spot veya on-demand"]
```

Nasıl okunur? Pending pod ölçekleyiciyi uyandırır. Servis isteği servis havuzuna, GPU isteği eğitim havuzuna gider. Spot yalnızca eğitim havuzunun koludur.

![Havuzların iş nesneleriyle eşlemesi](../assets/svg/s11-1-k8s-nesneleri.svg)

*Şekil. Deployment servis havuzuna, Job eğitim havuzuna gider. İkisi aynı node selector'ı paylaşmaz.*

## Uygulama

Fonksiyon GPU isteyen işi eğitim havuzuna, diğerini servis havuzuna yollar. Spot, ancak iş bölünebiliyorsa eğitim havuzunda açılır.

```python
def havuz(gpu: bool, bolunebilir: bool) -> str:
    if gpu and bolunebilir:
        return "egitim-spot"
    if gpu:
        return "egitim-on-demand"
    return "servis"
```

GPU ve bölünebilir iş `egitim-spot` döner. GPU iş checkpoint yazamıyorsa `egitim-on-demand` döner. GPU'suz servis `servis` havuzuna gider. Node selector veya Karpenter requirement bu dizeyi taşır. İki ölçekleyici aynı etikete bakmaz.

!!! warning "Sık yapılan hata"

    - Yalnızca HPA büyütüp GPU düğüm tavanını sıfır bırakmak. Pod pending kalır. Düğüm havuzunun tavanı da kodda artar.
    - Kesintisiz servisi spot düğüme almak. Skor pod'u geri alınca SLO bozulur. Spot, bölünebilir eğitim içindir.

!!! tip "Bulutta yapmak"

    Bulutun düğüm grubu veya Karpenter, GPU ailesini bölge kotasına göre seçer. Kota yoksa plan başka bölgeye kaçmaz, [yerleşim](avrupa-kanada.md) dersindeki bölge dizesi sabit kalır. Kartın saatlik ücreti konsoldan okunur.

## Kontrol

- [ ] Servis ve eğitim farklı düğüm havuzlarındadır.
- [ ] Spot yalnızca checkpoint'li veya idempotent eğitimde açıktır.
- [ ] Kümede tek bir düğüm ölçekleyici aynı etiketi yönetir.

## Daha fazlası

- [Cluster Autoscaler](https://github.com/kubernetes/autoscaler/blob/master/cluster-autoscaler/README.md)
- [Karpenter](https://karpenter.sh/docs/)
