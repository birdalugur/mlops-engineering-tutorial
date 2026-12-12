---
title: "Modül 01.2 — ML yaşam döngüsü"
description: "Problemden izlemeye ve yeniden eğitime giden döngünün her halkası."
tags: [yasam-dongusu]
level: giris
duration: 30 dk
---

# ML yaşam döngüsü

Yaşam döngüsü düz bir şelale değildir. İzleme, veriye geri döner. Değerlendirme, problemi yeniden çerçeveler. Döngüyü düz çizgi diye anlatan plan, ilk drift'te şaşırır.

!!! abstract "Bu bölümde"
    - Halkaların sırası ve geri dönüşleri
    - Her halkanın ürettiği artefakt
    - Halkanın atlanmasıyla oluşan boşluk

## Neden

Bir ürün ekibi "modeli deploy ettik" diye döngüyü kapattığını sandı. Etiket iki hafta gecikmeyle geliyordu. İki hafta boyunca kimse modelin yeni kampanyada çöktüğünü ölçemedi. Eksik halka izleme değil, etiketin gecikmesini kabul eden bir vekil metrikti. Döngü, artefaktları kadar gerçektir.

## Kavram

Problem halkası, iş hedefini ML hedefine ve offline metriğe çevirir. Veri halkası, kaynağı, sözleşmeyi ve bölmeyi yazar. Özellik halkası, eğitim ve servisin aynı tanımı kullanmasını sağlar. Eğitim halkası, kod, veri sürümü ve parametreyi bir run'a bağlar. Değerlendirme, ortalamanın altında dilimlere bakar. Yayın, alias ve trafik stratejisidir. İzleme, hem servis sağlığını hem tahminin hâlâ işe yarayıp yaramadığını sorar. Yeniden eğitim, takvimle, olayla veya performansla tetiklenir.

Her halka bir artefakt bırakır. Problem design doc bırakır. Veri, sürüm ve kalite raporu bırakır. Eğitim, run kimliği bırakır. Yayın, imza ve trafik yüzdesi bırakır. Artefaktsız halka, toplantı notudur.

```mermaid
flowchart LR
  P["Problem"] --> V["Veri"]
  V --> O["Ozellik"]
  O --> E["Egitim"]
  E --> D["Degerlendirme"]
  D --> Y["Yayin"]
  Y --> I["Izleme"]
  I --> V
  I --> P
```

Nasıl okunur? İzlemeden hem veriye hem probleme ok çıkar. Her bozulma yeniden eğitim değildir. Bazen problem cümlesi yanlıştır.

![Konum](../assets/svg/s01-konum.svg)

*Şekil. Bu sayfa, döngünün tamamını tanıtır. Sonraki modüller halkaları derinleştirir.*

## Uygulama

Capstone için halkaları doldur:

```text
Problem: talebin onceligini dogru siraya koymak
Veri: data/tickets.csv, sentetik, PII yok
Ozellik: kanal kodu ve metin uzunlugu, simdilik
Egitim: kural tabanli baseline
Degerlendirme: acil sinifini kacirma
Yayin: tek replika, saglik ucu
Izleme: henuz yok, Modül 12
```

Baseline kasıtlı olarak zayıftır. Döngü, güçlü model gelmeden de kurulur. Güçlü model, döngüsü olmayan zayıf modelden daha tehlikelidir. Çünkü ona güvenilir.

!!! warning "Sık yapılan hata"
    Değerlendirmeyi tek sayıya indirmek. İkinci hata, izlemeyi yalnızca CPU grafiği sanmaktır. CPU, halkalardan birinin alt katmanıdır.

!!! tip "Bulutta yapmak"
    Yönetilen eğitim, eğitim halkasını kısaltır. Problem ve izleme halkaları hizmet olarak satın alınmaz. Onlar senin cümlendir.

## Kontrol

- [ ] Yedi halkayı sırayla sayabiliyorum
- [ ] Her halkanın artefaktını bir örnekle eşliyorum
- [ ] İzlemeden probleme giden oku bir sahneyle açıklıyorum

## Daha fazlası

- [Problem çerçeveleme](../03-sistem-tasarimi/problem-cerceveleme.md)
- [İzleme](../12-izleme/index.md)
- [MLOps Zoomcamp müfredatı](https://github.com/DataTalksClub/mlops-zoomcamp)
