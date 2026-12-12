---
title: "Modül 05 — Feature Store"
description: "Eğitim ile servisin aynı özellik tanımını paylaşması için Feature Store sözleşmesini kurar."
tags: [feature-store, feast, skew, point-in-time]
level: orta
duration: "20 dk"
---

# Modül 05 — Feature Store

!!! abstract "Bu bölümde"

    - Aynı adlı özelliğin eğitimde ve serviste iki farklı sayı olmasının bedelini görürsünüz.
    - Çevrimdışı depo, çevrimiçi depo, kayıt ve materyalizasyon kavramlarını ayırırsınız.
    - Modül sonunda aynı tanımın iki yerde de kullanıldığını bir testle göstereceksiniz.

## Neden

Dolandırıcılık modeli eğitimde son bir saatin işlem sayısını olay günlüğünden hesaplar. Servis aynı adı Redis benzeri bir önbellekten okur ama önbelleği gece yarısı toplu iş doldurmuştur. İki sayı aynı sütun adını taşır, farklı pencereleri anlatır. Çevrimdışı F1 yüksek, çevrimiçi kaçırma artar. Training-serving skew, yani eğitim ile servisin gördüğü özelliğin ayrışması, burada bir kod kopyasının ikiye bölünmesidir.

Feature Store (eğitim ile servisin paylaştığı özellik deposu) bu kopyayı tek tanıma indirger. Tanım bir kez yazılır. Eğitim, tanımı noktası zamanında birleştirerek geçmişi okur. Servis, aynı tanımın materyalize edilmiş son değerini okur. Modül, depoyu her probleme zorunlu kılmaz. Depo, birden fazla tüketici aynı tanımı paylaşacaksa veya iki çalışma zamanı varsa değer üretir.

## Kavram

Özellik, bir varlığın bir andaki ölçüsüdür. Varlık müşteri, kart veya mağaza olabilir. Ölçü, o andan sonra bilinen bilgiyi taşımaz. Bu kural, hem eğitim satırında hem istek anında geçerlidir. Depo, kuralı hatırlayan yerdir; kuralı her model kendi SQL'inde yeniden yazarsa kural unutulur.

İki okuma yüzeyi vardır. Çevrimdışı yüzey, geçmişi tarar ve eğitim kümesi üretir. Çevrimiçi yüzey, karar anında bir varlığın son değerini kısa sürede verir. İkisi aynı tanımın iki fiziksel halidir. Tanım tek, depolama iki olabilir. SLO (hizmet düzeyi hedefi) çevrimiçi yüzeyin süresini sınırlar.

Materyalizasyon, çevrimdışı hesabın çevrimiçi yüzeye taşınmasıdır. Taşıma bir zaman damgası bırakır. Damga, servisin okuduğu değerin hangi olay anına ait olduğunu söyler. Damgasız bir önbellek, taze görünen eski bir sayıdır. Kayıt, tanımın sürümünü ve sahibini tutar. Sürüm değişmeden anlam değişmez.

Depo bir ürün satın almak zorunda değildir. Tek model, tek toplu iş ve eğitim ile skor aynı fonksiyonu çağırıyorsa fonksiyonun kendisi depodur. Ayrı bir sistem, tanım paylaşılacaksa, çevrimiçi okuma ayrı bir süreçse veya noktası zamanında birleştirme elle bozuluyorsa açılır. Seçim, [alternatifler](alternatifler.md) sayfasında gerekçeye bağlanır.

```mermaid
flowchart LR
  A["Olay"] --> B["Özellik tanımı"]
  B --> C["Çevrimdışı depo"]
  B --> D["Çevrimiçi depo"]
  C --> E["Eğitim kümesi"]
  D --> F["Skor isteği"]
  G["Kayıt"] --> B
```

**Nasıl okunur?** Olay tek bir özellik tanımına girer. Tanım hem çevrimdışı eğitim kümesini hem çevrimiçi skor isteğini besler. Kayıt, tanımın sürümünü iki okumanın da üstünde tutar.

![Modül 05 kapak görseli](../assets/svg/s05-banner.svg)

*Şekil. Feature Store, tek tanımı çevrimdışı ve çevrimiçi okumaya böler.*

![Modülün kurstaki yeri](../assets/svg/s05-konum.svg)

*Şekil. Modül 05, veri yönetiminden sonra ve deney takibinden önce durur.*

![Point-in-time birleştirme](../assets/svg/s05-1-point-in-time.svg)

*Şekil. Eğitim satırı, olay anından sonraki özellik güncellemesini göremez.*


Desenler [özellik mühendisliği](feature-desenleri.md), zaman kuralı [point-in-time](point-in-time.md), depo parçaları [kavram](kavram.md) sayfalarındadır. Uygulama aracı Feast 0.69.0 çizgisidir; pin [sürüm tablosunda](../ek/surum-tablosu.md). Terimler [sözlüktedir](../ek/sozluk.md).

## Uygulama

Tanım kimliği olmadan eğitim satırı üretilmez. Aynı kimlik servis isteğine de yazılır.

=== "Yerel"

    ```python
    def ayni_tanim(egitim_kimlik: str, servis_kimlik: str) -> None:
        if not egitim_kimlik or egitim_kimlik != servis_kimlik:
            raise RuntimeError("tanim ayristi")
    ```

=== "Kayıt"

    ```yaml
    feature_view: islem_sayisi_1s@4
    varlik: musteri_id
    pencere: 1h
    cevrimdisi: parquet
    cevrimici: bellek-depo
    ```

`ayni_tanim` eğitim manifestosu ile servis günlüğünü karşılaştırır. Sürüm `@4` değişmeden pencere değişmez. Pencere değişecekse yeni numara açılır ve eski model eski numarada kalır.

!!! warning "Sık yapılan hata"

    Aynı sütun adını iki kod yolunda ayrı pencerelerle hesaplamak, çevrimdışı skoru çevrimiçi karardan koparır.

    Çevrimiçi önbelleği zaman damgasız doldurmak, gece yarısı değerini öğlen taze sanır.

!!! tip "Bulutta yapmak"

    Yönetilen bir özellik deposu aynı iki yüzeyi sunar. Eğitim işi anlık görüntü kimliğini, servis ise çevrimiçi okumayı kullanır. İkisi de tanım sürümünü loglar. Bulut ürünü, sürüm yazılmıyorsa depo değil, adsız bir önbellektir.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Eğitim ve servis aynı özellik tanım kimliğini yazıyor.
- [ ] Çevrimiçi değerin zaman damgası istek günlüğünde görünüyor.
- [ ] Tek tüketici ve tek fonksiyon varsa ayrı depo açılmama gerekçesi yazılmış.

## Daha fazlası

- [Feast belgesi](https://docs.feast.dev/)
- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
