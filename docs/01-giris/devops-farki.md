---
title: "Modül 01.3 — DevOps ve MLOps"
description: "Kod, veri ve model üçlüsünün CI/CD döngüsüne ne eklediği."
tags: [devops, cicd, ct]
level: giris
duration: 25 dk
---

# DevOps ve MLOps

DevOps, kodun test edilip yayınlanmasını ve hizmetin ölçülmesini öğretir. MLOps bu öğretiyi silmez. Üstüne iki artefakt ekler: veri ve model. İkisi de kod gibi sürümlenir, ikisi de kod gibi test edilir, ikisi de koddan daha sessiz bozulur.

!!! abstract "Bu bölümde"
    - Kod, veri, model üçlüsü
    - CI, CD, CT, CM
    - DevOps alışkanlığının yetmediği yer

## Neden

Aynı ekip, mikroservislerini günde birkaç kez yayınlıyordu. Model servisi ise "hazır olunca" çıkıyordu. Hazır olmak, birinin notebook'unda F1'in yükselmesiydi. Veri değişmiş, test yeşil kalmıştı. Çünkü test, kodu çalıştırıyor, verinin sözleşmesine bakmıyordu. DevOps disiplini vardı. ML disiplini yoktu.

## Kavram

Kod değişince CI çalışır. Bu, ML'de de doğrudur. Veri değişince de bir kapı çalışmalıdır. Model alias'ı değişince yayın çalışmalıdır. Üç tetikleyici, üç ayrı hat demektir. Hepsini tek workflow dosyasına tıkmak, ya çok yavaş bir CI ya da hiç çalışmayan bir eğitim üretir.

CT, Continuous Training, veriyi veya drift olayını görünce eğitimi başlatır. Her gece kör eğitim, CT değildir. Kapısı olmayan eğitim, registry'yi çöpler. CM, hem RED metriklerini (hız, hata, doygunluk) hem tahminin işe yarayıp yaramadığını izler. Servis yeşil, model kırmızı olabilir. Bu cümle DevOps panosunda yoktur. MLOps panosunda birinci satırdır.

```mermaid
flowchart TB
  K["Kod degisti"] --> CI["CI"]
  V["Veri degisti"] --> CT["CT"]
  M["Model alias"] --> CD["CD"]
  CI --> CD
  CT --> CD
  CD --> CM["CM"]
  CM --> CT
```

Nasıl okunur? Üç giriş, bir yayın, bir izleme. İzleme, eğitime geri dönebilir. Her sinyal eğitim değildir.

![Araç manzarası](../assets/svg/s01-2-arac-manzarasi.svg)

*Şekil. Döngülerin her biri bir araç kategorisine oturur. Kategori, üründen önce seçilir.*

## Uygulama

Üç tetikleyiciyi bir tabloda yaz:

```yaml
tetikleyiciler:
  kod: pull_request
  veri: dvc_veya_kalite_olayi
  model: registry_alias
izleme:
  servis: p95_ve_hata
  model: psi_veya_dilim_f1
```

Bu YAML çalıştırılmaz. Konuşmanın sözleşmesidir. [Modül 09](../09-cicd-ct/index.md) onu pipeline'a çevirir.

!!! warning "Sık yapılan hata"
    MLOps'u "DevOps artı MLflow" diye kurmak. İkinci hata, her veri gelişinde tam eğitimi CI'da çalıştırmaktır. CI'da duman testi vardır. Tam eğitim CT'dedir.

!!! tip "Bulutta yapmak"
    Bulutun CI ürünü kod tetikleyicisini iyi yapar. Veri tetikleyicisi genellikle nesne deposu olayı veya orkestratördedir. İkisini tek ürüne zorlama.

## Kontrol

- [ ] Üç tetikleyiciyi ayırabiliyorum
- [ ] Servis yeşilken modelin kırmızı olabileceğini örnekliyorum
- [ ] CI ile CT'nin neden ayrı hat olduğunu söylüyorum

## Daha fazlası

- [CI/CD/CT modülü](../09-cicd-ct/index.md)
- [DORA metrikleri](https://dora.dev/)
- [Sözlük](../ek/sozluk.md)
