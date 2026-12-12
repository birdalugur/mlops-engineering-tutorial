---
title: "Modül 01 — MLOps'a Giriş"
description: "Yaşam döngüsü, olgunluk seviyeleri ve MLOps'un komşu rollerden farkı."
tags: [mlops, olgunluk, yasam-dongusu]
level: giris
duration: 35 dk
---

# Modül 01 — MLOps'a Giriş

MLOps, makine öğrenmesi sistemini prototipten üretime taşıyıp orada tekrarlanabilir, izlenebilir ve maliyetine değecek şekilde işletme pratiğidir. Çıktı "iyi model" değil, modeli sürekli ve güvenle üreten sistemdir. Bu modül o cümleyi parçalara ayırır: borç, döngü, rol, olgunluk, araç ve ölçü.

!!! abstract "Bu bölümde"
    - Notebook'tan üretime geçerken biriken gizli borç
    - CI, CD, CT ve CM döngüleri
    - Kendi sisteminin olgunluk seviyesini gerekçeyle söylemek

## Neden

Bir ekip, deneme ortamında 0.91 F1 gören modeli cuma günü servise aldı. Pazartesi, gece vardiyasının oranı değişmişti ve model hâlâ cuma verisine göre konuşuyordu. Alarm yoktu, çünkü izlenen tek şey sürecin ayakta olmasıydı. Model "çalışıyordu" ve yanlıştı. Bu modül, o sessiz hatayı daha araç seçmeden tarif eder.

## Kavram

Üç döngü birlikte anılır. CI, kodu, veri sözleşmesini ve küçük bir eğitimi test eder. CD, kabul edilen sürümü servise alır. CT (Continuous Training, sürekli eğitim) yeni veri veya bozulan performans gelince modeli yeniden üretir. CM (Continuous Monitoring, sürekli izleme) bu üçüne "hâlâ doğru mu" sorusunu ekler. Döngülerden biri eksikse olgunluk Level 0'da kalır: notebook, elle kopyalanan dosya, sessiz üretim.

Olgunluk burada Google'ın Level 0, 1 ve 2 ayrımıdır. Level 1 eğitim hattını otomatikleştirir. Level 2 test, yayın ve izlemeyi birbirine bağlar. Platform ve LLM için dördüncü basamak, self-service ve eval kapısıdır. Ayrıntı [olgunluk](olgunluk.md) sayfasındadır.

```mermaid
flowchart LR
  A["Problem"] --> B["Veri"]
  B --> C["Ozellik"]
  C --> D["Egitim"]
  D --> E["Degerlendirme"]
  E --> F["Yayin"]
  F --> G["Izleme"]
  G --> B
```

Nasıl okunur? İzleme, veriye geri ok atar. Ok yoksa yeniden eğitim bir dilektir, sistem değildir.

![Olgunluk merdiveni](../assets/svg/s01-3-olgunluk.svg)

*Şekil. Dört basamak. Araç kurmak, basamak atlatmaz. Döngüyü kapatmak atlatır.*

![Modül konumu](../assets/svg/s01-konum.svg)

*Şekil. Giriş modülü temel bloktadır. Veri hattı sonraki duraktır.*

![Kapak](../assets/svg/s01-banner.svg)

*Şekil. Modül yaklaşık dört saattir.*

## Uygulama

Elindeki bir projeyi dört soruyla işaretle:

```text
Egitim tek komutla tekrar ediyor mu?
Uretimdeki surum registry'de mi?
Veri degisince hat duruyor mu?
Model kotulesince bir insan mi fark ediyor, bir alarm mi?
```

Dört hayır, Level 0'dır. Bu bir ahlak notu değildir. Yapılacaklar listesinin başlangıcıdır. Lab sayfası bu listeyi yazar.

!!! warning "Sık yapılan hata"
    Olgunluğu kurulu araç sayısıyla ölçmek. MLflow ayakta olup alias yoksa Level 1 değilsin. İkinci hata, LLM projesinin klasik döngüden muaf sanılmasıdır. Eval kapısı, metrik eşiğinin yerini alır. Döngü kalır.

!!! tip "Bulutta yapmak"
    Yönetilen bir eğitim servisi Level 1'i hızlandırabilir. İzleme ve geri alma yine senin SLO'ndadır. Bulut paneli, runbook'un yerine geçmez.

## Kontrol

- [ ] Dört döngüyü örnekle ayırabiliyorum
- [ ] Kendi veya örnek projenin seviyesini gerekçeyle söylüyorum
- [ ] Sessiz hatanın ne olduğunu bir sahneyle anlatabiliyorum

## Daha fazlası

- [Yaşam döngüsü](yasam-dongusu.md)
- [Olgunluk](olgunluk.md)
- [Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems)
