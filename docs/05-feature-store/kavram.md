---
title: "Modül 05.3 — Feature Store kavramı"
description: "Çevrimdışı depo, çevrimiçi depo, kayıt ve materyalizasyonu araçtan bağımsız bir düzen olarak kurar."
tags: [feature-store, registry, materialization]
level: orta
duration: "25 dk"
---

# Modül 05.3 — Feature Store kavramı

!!! abstract "Bu bölümde"

    - Önbellek ile özellik deposunun aynı şey sanılmasının nerede kırıldığını görürsünüz.
    - Dört parçanın görevini, veri akışındaki yerine göre ayırırsınız.
    - Materyalizasyonun taze olmayan değeri nasıl görünür kıldığını yazarsınız.

## Neden

Ekip çevrimiçi skor için bir anahtar-değer tablosu açar ve buna özellik deposu der. Tabloda tanım yoktur, sahip yoktur, eğitim o tabloyu hiç okumamıştır. Anahtarler gece doldurulur. Depo adı, iki yüzeyli bir sözleşmenin yerine geçmiştir. Altı ay sonra anahtarın penceresini bilen kimse kalmaz.

Kavramsal depo dört parçadır. Çevrimdışı depo geçmişi tutar. Çevrimiçi depo karar anının okumasını tutar. Kayıt, tanımın sürümünü ve sahibini tutar. Materyalizasyon, birinci parçadan ikinciye zaman damgalı taşımayı yapar. Biri eksikse elde kalan, adsız bir önbellektir.

## Kavram

Çevrimdışı depo, nokta birleştirmesinin okuduğu yerdir. Satırlar varlık, özellik zamanı ve değer taşır. Eğitim işi buradan bir küme materyalize eder ve kümenin özetini deney kaydına yazar. Depo, 'son tablo' görünümüyle eğitim vermez.

Çevrimiçi depo, istek yolunun gecikme payına sığan okumadır. Değer kısadır, anahtar varlıktır, yanında özellik zamanı durur. SLO payı bu okumayı sınırlar. Okuma, tanımı yeniden hesaplamaz. Hesap, materyalizasyon anında veya istek anında açıkça seçilmiş bir yolda yapılır. İkisi birden sessizce karışmaz.

Kayıt, kodun çalışmayan halidir. Ad, varlık, şema, pencere, sahip, sürüm. Servis ve eğitim, kayıttaki kimliği yükler. Kayıtta olmayan bir sütun üretime çıkmaz. Kayıt, model kaydından ayrıdır ama ikisi birbirine bağlanır: hangi model hangi özellik sürümünü görmüştür.

Materyalizasyon bir iştir ve başarısız olabilir. Başarısız iş, çevrimiçi depoda eski damgayı bırakır. Servis, damga ilan edilen tazelikten eskiyse skoru basmak yerine geri dönüş yoluna gider. Geri dönüş, [gereksinimlerde](../03-sistem-tasarimi/gereksinimler.md) yazılan davranıştır. Eski değeri taze diye sunmak, materyalizasyonu görünmez kılar.

```mermaid
flowchart LR
  A["Kayıt"] --> B["Tanım"]
  B --> C["Çevrimdışı depo"]
  C --> D["Materyalizasyon"]
  D --> E["Çevrimiçi depo"]
  C --> F["Eğitim kümesi"]
  E --> G["İstek"]
```

**Nasıl okunur?** Kayıt tanımı ilan eder. Çevrimdışı depo hem eğitim kümesini hem materyalizasyonu besler. Çevrimiçi depo, materyalizasyonun taşıdığı değeri isteğe verir.

![Skew noktaları](../assets/svg/s05-2-skew.svg)

*Şekil. Dört parçadan biri eksikse eğitim ve servis aynı tanımı paylaşamaz.*


Feast bu dört parçayı proje dosyasında adlandırır: [Feast](feast.md). Tazelik SLO payı [gecikme bütçesinden](../03-sistem-tasarimi/gecikme-slo.md) gelir. Sahip alanı [sahiplik](sahiplik.md) sayfasında genişler.

## Uygulama

İstek, damga tazelik penceresinin dışındaysa skor üretmez. Pencere, kayıttaki tazelikle aynı sayıdır.

=== "Yerel"

    ```python
    def taze_mi(simdi: int, damga: int, tazelik_saniye: int) -> bool:
        if damga > simdi:
            raise ValueError("gelecek damga")
        return simdi - damga <= tazelik_saniye
    ```

=== "Kayıt"

    ```yaml
    kayit:
      ad: islem_sayisi_1s
      surum: 4
      sahip: odeme-ml
    depo:
      cevrimdisi: dosya
      cevrimici: anahtar-deger
      tazelik_saniye: 300
    ```

`taze_mi` yanlışsa servis geri dönüş yoluna gider. Gelecek damga, saat kayması veya hatalı yazma olarak reddedilir. Eğitim kümesi de aynı `surum: 4` dizesini manifestosuna yazar.

!!! warning "Sık yapılan hata"

    Yalnız çevrimiçi tablo açıp buna depo demek, eğitimin hangi tanımı okuduğunu kayıtsız bırakır.

    Materyalizasyon gecikince eski damgayı taze saymak, SLO içindeki isteğe bayat özellik basar.

!!! tip "Bulutta yapmak"

    Yönetilen depo aynı dört adı kullanır. İsimler ürünle değişir, görevler değişmez. İş yükü, kayıt kimliğini ve damgayı izleme kaydına yazar. Pano, tazelik eşiğini bu sayfadaki `tazelik_saniye` alanından alır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Kayıtta ad, sürüm, sahip ve tazelik birlikte duruyor.
- [ ] Eğitim kümesi çevrimdışı depodan ve sürüm kimliğiyle üretiliyor.
- [ ] Bayat damga istek yolunda geri dönüşe gidiyor.

## Daha fazlası

- [Feast kavramları](https://docs.feast.dev/getting-started/concepts)
- [Feast mimarisi](https://docs.feast.dev/getting-started/architecture)
