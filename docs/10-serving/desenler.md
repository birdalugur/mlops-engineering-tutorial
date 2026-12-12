---
title: "Modül 10.1 — Serving desenleri"
description: "Batch, çevrimiçi, akış, gömülü ve kenar skorun hangi gecikmeye uyduğunu seçer."
tags: ["serving", "batch", "online", "streaming"]
level: ileri
duration: "25 dk"
---

# Modül 10.1 — Serving desenleri

!!! abstract "Bu bölümde"

    - Gece dosyası yeten bir işin neden API'ye zorlandığını görürsünüz.
    - Beş desenin gecikme, tazelik ve işletme yükünü yazarsınız.
    - Deseni SLO cümlesinden seçen bir fonksiyon kullanırsınız.

## Neden

Pazarlama, müşteri listesini her sabah ister. Ekip buna bir REST servisi kurar, gece gündüz replika tutar, kimse öğlen istek atmaz. Liste aslında 06:00'da bir dosyadır. Çevrimiçi desen, saatte bir dosyanın maliyetini yirmi dört saate yaymıştır. Tersi de olur: dolandırıcılık skoru bir dosyada birikir, karar ise kart işleminin içinde 50 ms ister. Desen, modelin doğruluğundan önce gelen üründür.

Kenar cihaz ve gömülü kütüphane ayrı bir kısıt ekler. Ağ kesikse skor yerelde üretilir. Modelin küçük olması ve sözleşmenin cihazdaki sürümle aynı olması gerekir. Buluta her istek atan bir kenar uygulaması, ağ yokken kararı da kaybeder.

## Kavram

Toplu skor, bir bölümü okur ve bir bölüm yazar. Gecikme saat veya gece işidir. Maliyet, tek bir işin süresidir, boşta duran replika değildir. Çevrimiçi skor, isteğe cevap verir. Gecikme p95 ile ölçülür, tazelik alias'ın değiştiği andır. Akan skor, olay penceresinde özellik biriktirir ve pencere kapanınca yazar. Pencere, toplu işin küçük ve sürekli halidir. Yanlış pencere, eğitimdeki özellik ile servisteki özelliği ayırır.

Gömülü desen, modeli bir kütüphane olarak sürece koyar. Sürüm, uygulamanın sürümüyle birlikte gider. Ayrı bir model pod'u yoktur. Kenar desen, aynı kütüphaneyi cihazda çalıştırır. Güncelleme bir paket dağıtımıdır, bir Kubernetes rollout'u değildir. İkisinde de özellik kodu model ile birlikte paketlenir. Cihaz, eğitimdeki dönüşümün sürümünü taşır. Sürüm ayrılırsa skor, ağ olmasa bile sessizce kayar.

Seçim cümlesi SLO'dur. İnsan beklemiyorsa toplu veya akan yeter. İnsan veya işlem 100 ms içinde skor istiyorsa çevrimiçi gerekir. Ağ yoksa kenar veya gömülü gerekir. Birden fazla desen aynı modele bağlanabilir: çevrimiçi karar, gece de toplu denetim dosyası. İkisi aynı alias'ı okur, iki farklı önişleme yazmaz.

```mermaid
flowchart LR
  A["İnsan bekliyor mu"] --> B["Çevrimiçi"]
  A --> C["Toplu veya akış"]
  D["Ağ var mı"] --> E["Kenar veya gömülü"]
  D --> B
```

Nasıl okunur? İnsan beklemiyorsa ok toplu veya akışa gider. İnsan bekliyorsa çevrimiçi kutu açılır. Ağ yoksa kenar veya gömülü kutu, bulut isteğinin yerine geçer.

![Serving araçlarının kolaylık ve ölçek haritası](../assets/svg/s10-3-serving-harita.svg)

*Şekil. Desen seçildikten sonra araç haritası okunur. Desen, aracın önündedir.*

## Uygulama

Fonksiyon iki soruya bakar. Ağ yoksa kenar döner. İnsan beklemiyorsa toplu döner. Aksi halde çevrimiçi döner. Akış, pencere ihtiyacı ayrıca söylenirse seçilir.

```python
def desen_sec(insan_bekler: bool, ag_var: bool, pencere: bool) -> str:
    if not ag_var:
        return "kenar"
    if pencere and not insan_bekler:
        return "akis"
    if not insan_bekler:
        return "toplu"
    return "cevrimici"
```

Ağ yokken fonksiyon `kenar` döner, insan beklemiyor ve pencere yoksa `toplu` döner. İnsan bekliyorsa `cevrimici` döner. Bu dönüş, bir Deployment açmadan önce tasarım notuna yazılır. Araç seçimi dönüşten sonra gelir.

!!! warning "Sık yapılan hata"

    - Sabahki dosya işi için gece gündüz REST replikası tutmak. İnsan beklemiyorsa desen topludur.
    - Kenar cihazda buluttaki önişlemenin eski sürümünü bırakmak. Cihaz paketi, eğitimdeki dönüşüm sürümünü taşır.

!!! tip "Bulutta yapmak"

    Bulutun batch transform işi toplu desenin yönetilen halidir. Çevrimiçi uç nokta ayrı bir kaynaktır ve gece liste için açık tutulmaz. Kenar modeli bir nesne olarak iner, cihaz kimliği ile imzalı paketi doğrular. Ücret, boşta duran uç noktada oluşur, dosya işinde oluşmaz.

## Kontrol

- [ ] Her prod modelin deseni bir cümle SLO ile yazılmıştır.
- [ ] İnsan beklemiyen liste işi gece gündüz replika tutmaz.
- [ ] Kenar paketi, eğitimdeki önişleme sürümünü içerir.

## Daha fazlası

- [Kubernetes üzerinde batch iş](https://kubernetes.io/docs/concepts/workloads/controllers/job/)
- [KServe InferenceService](https://kserve.github.io/website/docs/concepts/architecture/)
