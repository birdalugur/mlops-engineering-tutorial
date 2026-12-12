---
title: "Modül 04.6 — Bölme stratejileri"
description: "Zaman, grup ve sızıntı kurallarıyla eğitim ile değerlendirme kümelerini birbirinden ayırır."
tags: [bolme, leakage, dogrulama]
level: temel
duration: "30 dk"
---

# Modül 04.6 — Bölme stratejileri

!!! abstract "Bu bölümde"

    - Rastgele satır bölmesinin zaman serisinde geleceği nasıl eğitime sızdırdığını görürsünüz.
    - Zaman, grup ve çapraz doğrulama seçimini karar birimine göre yazarsınız.
    - Sızıntı testini, özellik listesi dondurulduktan sonra bir kapı olarak çalıştırırsınız.

## Neden

Churn modeli rastgele yüzde seksen yirmi bölünür ve AUC çok yüksek çıkar. Üretimde aynı müşterinin gelecek ayki satırı, eğitimde geçmiş ayın yanında durmuştur. Model, müşterinin geleceğini görmüştür. Skor laboratuvarda parlaktır, ay sonunda çöker. Sızıntı, hatalı bir algoritma değil, hatalı bir bölmedir.

Bölme, karar birimine göre seçilir. Karar müşteri-ay ise aynı müşterinin geleceği testte kalır. Karar işlem ise aynı cihazın bütün işlemleri tek tarafta durur. Zaman ileri akıyorsa kesim bir tarihtir. Kural manifestoya yazılır ve küme kimliğinin parçası olur.

## Kavram

Sızıntı, karar anında bilinmeyen bir bilginin eğitim satırına girmesidir. Gelecek etiket, hedefle aynı anda oluşan bir sütun veya aynı varlığın sonraki olayı bu bilgiye örnektir. Bölme, bu bilgiyi test tarafında tutarak modeli dürüst ölçer. Özellik mühendisliği de aynı anda kesilir: hedeften türetilen sütun eğitime girmez.

Zaman kesimi, eğitim penceresinin bitişinden sonra testi başlatır. Arada bir boşluk, etiketin olgunlaşması için bırakılabilir. Boşluk yoksa, sınırdaki satır her iki tarafa da sızabilir. Kesim tarihi sürümle birlikte saklanır. Tarihi 'bugün' diye okumak, her koşuda başka bir test üretir.

Grup bölmesi, aynı varlığı iki tarafa koymaz. Müşteri, mağaza, cihaz veya belge bir gruptur. Rastgele satır, grubu parçalar. Çapraz doğrulama kullanılacaksa katlar da grup bütünlüğünü korur. Zaman varsa katlar ileri kayan pencerelerdir. Bağımsız ve özdeş dağılım varsayan kat, zaman serisinde bu bütünlüğü bozar.

Bölme bir kez seçilip birçok denemede sabit kalır. Her deneme yeni bir rastgele kesim üretirse metrikler karşılaştırılamaz. Sabit kesim, deney kaydındaki parametredir. Yeni bir kesim, yeni bir veri sürümüdür ve eski skorlarla yan yana konmaz.

```mermaid
flowchart LR
  A["Olay zamanı"] --> B["Kesim tarihi"]
  B --> C["Eğitim penceresi"]
  B --> D["Boşluk"]
  D --> E["Test penceresi"]
  F["Grup anahtarı"] --> C
  F --> E
```

**Nasıl okunur?** Kesim tarihi olayları eğitim ve test pencerelerine ayırır. Aradaki boşluk, sınır sızıntısını keser. Grup anahtarı aynı varlığın iki pencereye birden düşmesini engeller.

![Veri sızıntısı zaman çizelgesi](../assets/svg/s04-1-leakage.svg)

*Şekil. Karar anından sonraki olay eğitim penceresine girerse ölçüm, geleceği görmüş bir skor olur.*


Karar anı tanımı [veri akışı](../03-sistem-tasarimi/veri-akisi.md) sayfasındadır. Özellik birleştirmenin zamanda doğru hali [point-in-time](../05-feature-store/point-in-time.md) konusudur. Kesim tarihi deney parametresidir: [değerlendirme](../06-deney-takibi/degerlendirme.md).

## Uygulama

Kesim, aynı grup anahtarını iki tarafa bırakmaz. Tarih, çağırandan gelir.

=== "Yerel"

    ```python
    def taraflar(satirlar: list[dict[str, str]], kesim: str) -> tuple[list[str], list[str]]:
        egitim: list[str] = []
        test: list[str] = []
        for satir in satirlar:
            anahtar = satir["grup"]
            if satir["gun"] < kesim:
                egitim.append(anahtar)
            elif satir["gun"] > kesim:
                test.append(anahtar)
        if set(egitim) & set(test):
            raise RuntimeError("grup sizintisi")
        return egitim, test
    ```

=== "Kayıt"

    ```yaml
    bolme:
      tur: zaman-ve-grup
      kesim: "2026-10-01"
      bosluk_gun: 7
      grup: musteri_id
    ```

`gun == kesim` satırı iki tarafa da girmez; boşluk penceresidir. Kesim dizesi `bugun` olamaz. Grup kesişimi istisna kaldırır ve eğitim dosyası yazılmaz.

!!! warning "Sık yapılan hata"

    Zaman serisinde satırları rastgele karıştırmak, aynı varlığın geleceğini eğitime sokar.

    Her denemede yeni bir rastgele kesim üretmek, metrik farkını bölme şansına bağlar.

!!! tip "Bulutta yapmak"

    Uzak bir özellik tablosu da aynı kesim tarihini sorgu parametresi olarak alır. Sorgu 'en yeni anlık görüntü' ise bölme kaydıyla çelişir. İş, manifestodaki tarihi sorgunun tek zaman süzgeci yapar.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Kesim tarihi manifestoda sabit ve `bugun` ifadesi yok.
- [ ] Aynı grup anahtarı eğitim ve testte birlikte görünmüyor.
- [ ] Sınırda bir boşluk penceresi, olgunlaşmamış etiketi dışarıda bırakıyor.

## Daha fazlası

- [scikit-learn tuzaklar](https://scikit-learn.org/stable/common_pitfalls.html)
- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
