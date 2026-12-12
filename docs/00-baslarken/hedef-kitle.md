---
title: "Modül 00.1 — Hedef kitle ve ön koşullar"
description: "Eğitimin kime göre yazıldığı, nelerin varsayıldığı ve nelerin kapsam dışı olduğu."
tags: [baslangic, onkosul]
level: giris
duration: 20 dk
---

# Hedef kitle ve ön koşullar

Bu kurs, modeli kâğıt üzerinde iyileştiren kişi için değil, o modeli başkasının nöbetinde ayakta tutacak kişi için yazıldı. Tipik okur üç ila beş yıldır yazılım yazan, Python ve Git ile rahat, Docker'ı en az bir serviste kullanmış bir mühendistir. Avrupa veya Kanada'daki MLOps, ML Platform ve AI Platform ilanları bu profili arar: Python, Kubernetes, bir bulut ve giderek LLM servisi.

!!! abstract "Bu bölümde"
    - Hangi becerinin baştan var sayıldığı
    - Data Scientist ve MLOps arasındaki iş bölümü
    - Kapsam dışı bırakılan teori

## Neden

İlan metinleri "ML bilgisi artıdır" der, sonra mülakatta bir feature pipeline'ının neden eğitimde doğru olup serviste yanlış olduğunu sorar. Aday, gradyan inişini anlatır ve soru açık kalır. Bu eğitim o sorunun mühendislik tarafını doldurur. İstatistik dersinin yerine geçmez.

Bir başka boşluk, "her şeyi bilen platformcu" beklentisidir. Küçük ekipte aynı kişi veri sözleşmesini, imajı ve alarmı yazar. Büyük ekipte bunlar üç role dağılır. Kurs iki ölçeği de gösterir. Tek kişilik lab, büyük ekipteki arayüzü taklit eder: sözleşme, registry ve runbook ayrı dosyalardır.

## Kavram

Ön koşullar dardır. Python fonksiyonu, sanal ortam, Git commit ve bir terminal yeter. Lineer cebir, backpropagation ve transformer mimarisi anlatılmaz. Model, bir artefakt ve bir sözleşmedir. Sözleşme bozulunca metrik de bozulur. Bunu görmek için AUC'nin türevini bilmek gerekmez. AUC'nin hangi dilimde düştüğünü kaydetmek gerekir.

Kapsam dışı kalan üç alan vardır. Birincisi, veri ambarının derin tasarımıdır. Spark ve Iceberg yalnızca eğitimin okuduğu tablo kadar girer. İkincisi, ön eğitim araştırmasıdır. Üçüncüsü, ürün yönetimi ve arayüzdür. Komşu roller [Modül 01](../01-giris/roller.md) içinde RACI ile ayrılır.

```mermaid
flowchart TD
  A["Yazılım mühendisi"] --> B["Bu kurs"]
  C["Veri bilimci"] --> D["Model keşfi"]
  D --> B
  B --> E["Çalışan sistem"]
```

Nasıl okunur? Veri bilimci modeli keşfeder. Kurs, keşfi tekrarlanabilir bir sisteme bağlar. Ok, devri gösterir.

![Ön koşul posterı](../assets/svg/s00-3-onkosullar.svg)

*Şekil. Doktorun baktığı araçlar. Python ve Git zorunlu, küme araçları ilgili modüle kadar isteğe bağlıdır.*

## Uygulama

Kendine üç soru sor:

```text
1. Bir Python paketini pyproject.toml ile kurabiliyor musun?
2. Bir pull request açıp CI'nın kırmızı satırını okuyabiliyor musun?
3. Bir konteynerin neden root ile çalışmaması gerektiğini bir cümleyle söyleyebiliyor musun?
```

Üçüne de evet diyorsan 02. modülü hızlı geç, labı yine çalıştır. Hayır dediğin satır, o modülün yavaş okunacağı yerdir.

!!! warning "Sık yapılan hata"
    Kubernetes bilmeden kursu "ileri" sanıp 00-03'ü atlamak. İkinci hata, kapsam dışındaki matematik için kursu eksik ilan etmektir. Eksik olan yer kasıtlıdır.

!!! tip "Bulutta yapmak"
    Şirket akademisi bu kursu iç eğitime bağlayabilir. Ön koşul sınavı `make doctor` ve küçük bir Git PR'sıdır. Bulut sertifikası ön koşul değildir.

## Kontrol

- [ ] Üç ön koşul sorusunu yanıtladım
- [ ] Kapsam dışı bıraktığım konuyu bir cümleyle söyleyebiliyorum
- [ ] Hedef rolümü (MLOps, platform veya LLMOps) seçtim

## Daha fazlası

- [Modül 01 roller](../01-giris/roller.md)
- [Kariyer modülü](../20-kariyer/index.md)
- [Google MLOps seviyeleri](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)
