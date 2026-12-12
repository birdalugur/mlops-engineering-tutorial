---
title: "Modül 01.5 — Olgunluk modelleri"
description: "Google Level 0/1/2, Microsoft olgunluğu ve kısa bir öz değerlendirme."
tags: [olgunluk, level]
level: giris
duration: 30 dk
---

# Olgunluk modelleri

Olgunluk, kurulu logo sayısı değildir. Bir değişikliğin teste girip yayına çıkıp izlenmesi ve gerekirse geri alınmasıdır. Google'ın Level 0, 1 ve 2 ayrımı bu kursun omurgasıdır. Microsoft'un takım ve yönetişim vurgusu, seviye atlayınca durulması gereken yerleri hatırlatır.

!!! abstract "Bu bölümde"
    - Level 0, 1, 2 ve platform basamağı
    - Öz değerlendirme soruları
    - Seviye atlamadan satın alınan aracın neden boş kaldığı

## Neden

Bir şirket, feature store lisansını Level 0 bir ekibe verdi. Ekip hâlâ notebook'tan CSV üretiyordu. Mağaza boş kaldı, fatura doluydu. Olgunluk sorusu "hangi ürün" değil, "hangi döngü elle" sorusudur.

## Kavram

Level 0 manueldir. Eğitim etkileşimlidir. Yayın, dosya kopyasıdır. İzleme, kullanıcı şikâyetidir. Level 1, eğitim hattını otomatikleştirir. Özellik ve registry vardır. Yayın hâlâ yarı elle olabilir. Level 2, CI/CD/CT'yi ve izlemeden eğitime giden tetiği kapatır. Bu kursun eklediği dördüncü basamak, self-service platform ve eval ile yönetilen LLM işidir. O basamak, Level 2 oturmadan kurulursa portal bir wiki olur.

Microsoft tarafındaki olgunluk, strateji, veri, model ve operasyonu ayrı skorlar. Pratik sonuç aynıdır: en zayıf halka, ilan ettiğin seviyedir.

```mermaid
flowchart TB
  L0["Level 0 manuel"] --> L1["Level 1 egitim hatti"]
  L1 --> L2["Level 2 CI/CD/CT"]
  L2 --> L3["Platform ve eval"]
```

Nasıl okunur? Ok atlamak yok. Level 1'in registry'si yoksa Level 2'nin GitOps'u modeli bulamaz.

![Olgunluk merdiveni](../assets/svg/s01-3-olgunluk.svg)

*Şekil. Basamaklar araç değil, döngü kapatır.*

## Uygulama

Öz değerlendirme:

```text
1. Egitim tek komut veya zamanlanmis is mi? (hayir ise Level 0)
2. Uretim surumu alias ile mi aniliyor?
3. Veri testi kirilinca hat duruyor mu?
4. Model kotulesince otomatik sinyal var mi?
5. Baska ekip yolu dokunmadan proje acabiliyor mu?
```

İlk hayır, bulunduğun seviyedir. Capstone'un hedefi, en azından 1, 2 ve 3'e evet demektir. 5, tam yolun işidir.

!!! warning "Sık yapılan hata"
    Seviyeyi ekibin özgüveniyle ilan etmek. İkinci hata, Level 2'yi "Kubernetes'e geçtik" sanmaktır. Küme, seviye değildir.

!!! tip "Bulutta yapmak"
    SageMaker, Vertex veya Azure ML, Level 1'i hızlandırabilir. Seviye, senin kapılarının çalışmasıyla ölçülür. Hizmetin varlığıyla değil.

## Kontrol

- [ ] Dört soruluk testi bir projeye uyguladım
- [ ] Bulunduğum seviyeyi ilk hayırla gerekçelendim
- [ ] Atlanan basamağın neden boş ürün doğurduğunu anlatabiliyorum

## Daha fazlası

- [Google MLOps mimarisi](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)
- [Lab](lab.md)
- [Platform](../15-platform/index.md)
