---
title: "Modül 10.7 — Trafik yönetimi"
description: "Gateway API, Istio veya Envoy ağırlığı ile canary'yi ve otomatik geri almayı uygular."
tags: ["gateway-api", "istio", "argo-rollouts"]
level: ileri
duration: "25 dk"
---

# Modül 10.7 — Trafik yönetimi

!!! abstract "Bu bölümde"

    - İki Service arasında ağırlık olmayan bir canary'nin neden çalışmadığını görürsünüz.
    - Gateway API ve servis ağının ağırlık nesnesini yazarsınız.
    - Argo Rollouts analizinin eşiği aşınca geri aldığını okursunuz.

## Neden

İki Deployment ayaktadır, canary pod'ları hazırdır, kullanıcı hâlâ yalnızca champion cevabını alır. Service seçicisi her iki pod'u da aynı havuza koymuştur. Ağırlık yoktur, yüzde tesadüfe kalmıştır. Başka bir kurulumda ağırlık vardır ama analiz yoktur. Hata oranı artar, yüzde on yerinde kalır, runbook nöbetçiden elle sıfırlamasını ister. Nöbetçi uyanana kadar dilim hatalı sürümü görür.

Trafik yönetimi, pod'u çoğaltmak değildir. Kapı, isteğin yüzde kaçının hangi Service'e gideceğini söyler. Analiz, o yüzdenin metrik yeşilken artacağını ve kırmızıysa sıfıra ineceğini söyler. İkisi de küme nesnesidir, birinin terminalindedir.

## Kavram

Gateway API, HTTPRoute üzerinde backend ağırlığı yazar. Istio VirtualService ve Envoy route de aynı işi farklı adlarla yapar. Kümede hangisi kuruluysa o kullanılır. İkisini birden aynı hosta bağlamak iki kapı üretir. Ağırlık toplamı 100'dür. Champion 90, canary 10 ise her on istekten biri yeni özü görür. Oturum yapışkanlığı, A/B'de kullanıcıyı aynı sürüme sabitler. Canary'de yapışkanlık şart değildir, istek bazlı yüzde yeter.

Argo Rollouts `Rollout` nesnesi Deployment'ın yerine geçer ve adımları, analizi ve geri almayı tutar. Flagger, birincil Deployment'ın yanında canary nesnelerini üretir ve Prometheus metriğine bakar. İkisi de hata oranı ve p95 sorgusu tanımlar. Sorgu kırmızıysa ağırlık sıfıra iner. Sorgu yoksa araç yüzdeyi artırır ve kör bir yayın yapar. Bu yüzden metrik, analiz yazılmadan canary açılmaz.

Geri alma, champion Service'inin pod'larını silmez. Ağırlık champion'a döner, canary pod'u küçülür. Alias hâlâ yeni numaradaysa bir sonraki pod da yeni özü çeker. Bu yüzden trafik geri alması ile registry alias geri alması aynı runbook'ta yan yanadır. Biri isteği, diğeri bir sonraki açılışı düzeltir.

```mermaid
sequenceDiagram
  participant Istek as "İstek"
  participant Kapı as "Gateway"
  participant Canary as "Canary"
  participant Analiz as "Analiz"
  Istek->>Kapı: "yüzde 10 yeni öz"
  Kapı->>Canary: "dilim"
  Analiz-->>Kapı: "hata yüksek, ağırlık 0"
```

Nasıl okunur? İstek kapıya gelir, kapı yüzde onunu canary'ye verir. Analiz hata görünce kapıya ağırlığı sıfırlamasını söyler. Analiz oku yoksa yüzde yerinde kalır.

![Ağırlıklı yayının strateji şemasındaki yeri](../assets/svg/s10-1-deploy-stratejileri.svg)

*Şekil. Canary paneli, kapının böldüğü trafik dilimidir. Geri alma aynı panelde champion'a döner.*

## Uygulama

Fonksiyon yüzdeyi ve hata oranını alır. Eşik aşılırsa canary ağırlığı 0, champion 100 olur. Aşılmazsa verilen yüzde korunur.

```python
def agirlik(canary_yuzde: int, hata: float) -> dict:
    if hata > 0.01:
        return {"champion": 100, "canary": 0}
    kalan = 100 - canary_yuzde
    return {"champion": kalan, "canary": canary_yuzde}
```

Hata 0,02 ise dönüş champion 100 ve canary 0 olur. Hata 0,001 ve yüzde 10 ise champion 90, canary 10 olur. Gateway veya VirtualService bu sözlüğü uygular. Analiz sorgusu Prometheus'taki hata oranını bu fonksiyona taşır. Sorgusuz Rollout labda kabul edilmez.

!!! warning "Sık yapılan hata"

    - İki Deployment'ı aynı Service seçicisine koymak. Yüzde tesadüfe kalır. Ağırlık ayrı backend'ler ister.
    - Analiz sorgusu olmadan Rollout adımı yazmak. Yüzde artar, hata artsa da artmaya devam eder.

!!! tip "Bulutta yapmak"

    Bulut yük dengeleyicisinin ağırlık alanı aynı sözlüğü tutabilir. Alan, GitOps manifestindedir, konsolda elle kaydırılmaz. Elle kaydırma bir sonraki senkron turunda geri gelir. L7 kapının ücreti konsoldan okunur.

## Kontrol

- [ ] Canary yüzdesi bir HTTPRoute, VirtualService veya Rollout nesnesinde okunur.
- [ ] Hata oranı eşiği aşılınca canary ağırlığı 0 olur.
- [ ] Trafik geri alması ile registry alias geri alması aynı runbook maddesindedir.

## Daha fazlası

- [Gateway API](https://gateway-api.sigs.k8s.io/)
- [Argo Rollouts analiz](https://argo-rollouts.readthedocs.io/en/stable/features/analysis/)
