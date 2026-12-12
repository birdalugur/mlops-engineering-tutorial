---
title: "Modül 10 — Model Serving"
description: "Modeli batch, çevrimiçi veya akış deseninde servis eder ve yayın stratejisini SLO'ya bağlar."
tags: ["serving", "kserve", "fastapi", "canary"]
level: ileri
duration: "20 dk"
---

# Modül 10 — Model Serving

!!! abstract "Bu bölümde"

    - Modülün registry ile izleme arasındaki yerini görürsünüz.
    - Desen, sunucu ve yayın stratejisinin hangi soruyu kapattığını seçersiniz.
    - Kursun KServe pin'inin 0.21 olduğunu okursunuz.

## Neden

Champion alias doğrudur, imza doğrulanır, pod ayaktadır. Öğle trafiği p95 gecikmeyi 400 ms'ye çıkarır, SLO (hizmet düzeyi hedefi) 80 ms yazıyordu. Model tek tek istekte hızlıdır, dinamik batch yoktur, replika sayısı sabittir. Biri `kubectl scale` ile üçe çıkarır. Akşam trafik düşünce üç replika boşta fatura yazar. Gece bir canary (küçük bir trafik dilimine yeni sürümü verme) açılır ve hata oranı artar, otomatik geri alma yoktur. Nöbetçi yüzdeyi elle sıfıra çeker, o sırada hatalı sürüm cevap üretmeye devam eder.

Serving, dosyayı bir porta koymak değildir. Desen, isteğin ne zaman skorlanacağını seçer. Sunucu, sözleşmeyi ve önbelleği tutar. Yayın stratejisi, yeni özün trafiğe nasıl gireceğini ve metriğin bozulunca nasıl çıkacağını yazar. Ölçek, kuyruk veya gecikmeye bakar, sabit replikaya değil. Bu modül o dört kararı ayırır.

## Kavram

Beş desen vardır: toplu skor (batch), çevrimiçi istek, akan skor, gömülü kütüphane ve kenar cihaz. Çevrimiçi yol bu modülün omurgasıdır çünkü SLO orada ölçülür. Toplu yol gecikmeyi saatlik işe bırakır. Akan yol pencereyle skorlar. Gömülü ve kenar, ağın olmadığı yerde aynı sözleşmeyi taşır. Yanlış desen, en iyi modeli de yavaş veya pahalı yapar.

Sunucu seçimi ikinci karardır. FastAPI ince bir sözleşmedir. BentoML, MLServer, Triton ve ONNX Runtime modeli yükler, dinamik batch ve eşzamanlılık sunar. KServe bu runtime'ları Kubernetes'te `InferenceService` olarak açar. Kurs kararlı çizgiyi KServe 0.21'de tutar. 0.22 bir release candidate'tir, üretim örneği rc etiketine kaymaz. Ayrıntı [sürüm tablosu](../ek/surum-tablosu.md) içindedir.

Yayın üçüncü karardır. Rolling, blue-green, canary, shadow ve A/B aynı özü farklı risk ile açar. Trafik, Gateway API veya servis ağı ile ağırlık alır. Hata oranı bozulunca Argo Rollouts veya Flagger ağırlığı geri alır. Ölçek, HPA veya KEDA ile gelir. Batch skor kendi idempotent yazmasını taşır. API sözleşmesi sürüm ve şema evrimini kilitler.

Dersler: [desenler](desenler.md), [FastAPI](fastapi.md), [model sunucuları](model-sunuculari.md), [KServe](kserve.md), [performans](performans.md), [yayın stratejileri](deployment-stratejileri.md), [trafik](trafik.md), [ölçek](autoscaling.md), [batch skor](batch.md), [sözleşmeler](sozlesmeler.md). [Lab](lab.md) aynı modeli üç yolla açar ve canary geri almasını gösterir. [Kontrol listesi](kontrol-listesi.md) SLO ile yük raporunu yan yana ister. Alias [registry](../08-registry-paketleme/index.md) modülünden gelir.

```mermaid
flowchart LR
  A["Alias"] --> B["Sunucu"]
  B --> C["Trafik"]
  C --> D["SLO"]
  D --> E["Geri alma"]
```

Nasıl okunur? Alias sunucuya iner, sunucu trafiğe cevap verir, SLO ölçülür. Ölçü bozulursa geri alma oku çalışır. SLO kutusunu atlayan bir yayın oku yoktur.

![Modül 10 model serving kapak şeridi](../assets/svg/s10-banner.svg)

*Şekil. Modül, desen, KServe ve yayın stratejisini aynı şeritte toplar.*

![Modül 10'un kurs haritasındaki yeri](../assets/svg/s10-konum.svg)

*Şekil. Serving, hat bandından sonra ve izlemeden önce durur.*

![Yayın stratejilerinin yan yana şeması](../assets/svg/s10-1-deploy-stratejileri.svg)

*Şekil. Canary metrik bozulursa otomatik geri alınır. Diğer paneller riski farklı dağıtır.*

## Uygulama

Kapı, p95 ve hata oranına bakar. Biri bozulursa canary ağırlığı artmaz. Sayılar örnektir, ürün SLO'nuzla değişir.

```python
def canary_devam(p95_ms: float, hata_orani: float) -> bool:
    if p95_ms > 80 or hata_orani > 0.01:
        return False
    return True
```

p95 400 ms ise fonksiyon `False` döner ve ağırlık artmaz. İkisi de sınırın içindeyse `True` döner. Lab bu kararı Locust raporu ile karşılaştırır: https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/10-serving

!!! warning "Sık yapılan hata"

    - Model dosyası doğru diye servisi bitmiş saymak. SLO, yayın stratejisi ve ölçek ayrı kararlardır.
    - Canary yüzdesini elle artırıp hata alarmını kapamak. Ağırlık, hata oranı eşiğine bağlı otomatik adımla gider.

!!! tip "Bulutta yapmak"

    Bulutun yönetilen uç noktası aynı dört kararı kendi kaynak adlarıyla sunar. Uç nokta, registry alias'ınızla aynı numarayı göstermelidir. Ölçek ve canary bulutta da metrik eşiğine bağlanır. Saatlik ücret konsoldan okunur, bu sayfa tarife yazmaz.

## Kontrol

- [ ] Çevrimiçi servisin p95 SLO'su yazılıdır ve yük testi raporu onunla karşılaştırılır.
- [ ] Hata oranı artınca canary ağırlığı kendiliğinden düşer.
- [ ] Prod runtime KServe 0.21 çizgisindedir, rc etiketi pin değildir.

## Daha fazlası

- [KServe kurulumu](https://kserve.github.io/website/docs/install/kserve-install)
- [FastAPI](https://fastapi.tiangolo.com/)
