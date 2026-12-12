---
title: "Modül 01.7 — Başarı metrikleri"
description: "DORA metriklerinin ML'e uyarlanması ve model SLO'ları."
tags: [dora, slo, metrik]
level: giris
duration: 25 dk
---

# Başarı metrikleri

Model F1'i bir sistem metriği değildir. Sistemin başarısı, değişikliği ne sıklıkla güvenle çıkardığın, bozulunca ne kadar sürede döndüğün ve modelin iş hedefini hâlâ tutup tutmadığıdır. DORA metrikleri bu cümlenin yazılım tarafını ölçer. ML tarafına model SLO'ları eklenir.

!!! abstract "Bu bölümde"
    - Yayın sıklığı, değişiklik süresi, hata oranı, toparlanma
    - Model için tazelik, kalite ve gecikme SLO'ları
    - Guardrail metrik

## Neden

Bir ekip modeli üç ayda bir çıkarıyordu ve her çıkış bir hafta sürüyordu. F1 yüksekti. Kampanya değişince üç ay yanlış öncelik üretildi. Başarı metriği yalnızca F1 olsaydı ekip ödül alırdı. Müşteri kuyruğu büyüdü. Eksik ölçü, lead time ve tazelikti.

## Kavram

DORA dört sayı söyler. Yayın sıklığı, değişiklik için geçen süre, değişikliğin başarısızlık oranı ve toparlanma süresi (MTTR). ML'de yayın, kod kadar model alias'ıdır. Lead time, commit'ten veya veri sürümünden canlı alias'a kadardır. Başarısızlık, hata sayfası kadar sessiz kalite düşüşüdür. MTTR, önceki alias'a dönüş süresidir.

Model SLO'ları üç ailede toplanır. Gecikme ve kullanılabilirlik, servis SLO'sudur. Kalite, dilim bazlı bir offline veya online ölçüdür. Tazelik, modelin veya özelliğin ne kadar eski olabileceğidir. Guardrail, iyileştirmek istemediğin ama bozmamam gereken sayıdır: maliyet, adalet farkı, iptal oranı. Asıl metrik yükselirken guardrail kırılırsa yayın durur.

```mermaid
flowchart LR
  A["Yayin sikligi"] --> B["Lead time"]
  B --> C["Basarisizlik orani"]
  C --> D["MTTR"]
  D --> E["Model SLO"]
```

Nasıl okunur? Soldaki dört kutu teslimat sağlığıdır. Sağdaki kutu, teslim ettiğin şeyin hâlâ işe yarayıp yaramadığıdır.

![Metrik hunisi](../assets/svg/s03-2-metrik-hunisi.svg)

*Şekil. Offline skor, guardrail ve iş metriğinden geçer. Huninin dibi tek sayı değildir.*

## Uygulama

Capstone için taslak SLO:

```yaml
servis:
  p95_ms: 80
  hata_orani: 0.01
model:
  acil_sinif_yakalama: 0.9
  tazelik_saat: 24
guardrail:
  dusuk_oncelik_kacirma: 0.05
```

Sayılar örnektir. Ürün sahibiyle yazılır. Yazılmadan "iyileştirdik" denmez.

!!! warning "Sık yapılan hata"
    Yalnızca ortalama gecikmeyi SLO yapmak. Kuyruk p95'te birikir. İkinci hata, online metriği olmadan offline F1'i başarı ilan etmektir.

!!! tip "Bulutta yapmak"
    Bulut panosu DORA sayısını vermez. Yayın kaydından ve olay kaydından sen hesaplarsın. Yönetilen A/B aracı, online metriği hızlandırır. Tanımı yine sen yazarsın.

## Kontrol

- [ ] Dört DORA sayısını ML alias'ına çevirdim
- [ ] Bir kalite, bir gecikme, bir guardrail yazdım
- [ ] Ortalama ile kuyruk gecikmesinin farkını söyleyebiliyorum

## Daha fazlası

- [DORA](https://dora.dev/)
- [Gecikme bütçesi](../03-sistem-tasarimi/gecikme-slo.md)
- [Alarm](../12-izleme/alarm.md)
