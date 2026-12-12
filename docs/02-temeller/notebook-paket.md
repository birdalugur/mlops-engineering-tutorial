---
title: "Modül 02.3 — Notebook'tan pakete"
description: "Keşif defterindeki gizli durumu saf fonksiyon, yapılandırma ve tek komutlu eğitim paketine ayırır."
tags: [notebook, refactor, hydra, yapilandirma]
level: temel
duration: "30 dk"
---

# Modül 02.3 — Notebook'tan pakete

!!! abstract "Bu bölümde"

    - Hücre sırasına ve bellekte kalan değişkene bağlı bir skorun neden denetlenemediğini görürsünüz.
    - Keşif yüzeyi ile üretim yolunu ayıran refactor adımlarını sırayla uygularsınız.
    - Yapılandırmayı kodun içinden çıkarıp dosya ve komut satırı katmanına alırsınız.

## Neden

Veri bilimci, özellik denemesini bir defterde bitirir. Son hücre 0,91 F1 basar. Üretim mühendisi aynı defteri yukarıdan aşağı çalıştırınca ara hücre bir kez elle atlandığı için özellik listesi eski kalır ve skor 0,86'ya düşer. Grafik, ölçekleme ve filtre hücrelerinin arasında gizlidir. Hangi satırın eğitimin parçası olduğu defterin dışından okunamaz.

Geçiş, defteri çöpe atmaz. Keşif defteri soru sormaya devam eder. Üretim yolu ise defterden çıkarılan saf fonksiyonları kurulu paketin içinde çağırır. Yapılandırma, hücreye gömülü sabitlerden çıkar. Böylece aynı fonksiyon hem defterde hem gece işinde çalışır ve ikisi de aynı yapılandırma dosyasını okur.

## Kavram

Defter, sırası değişebilen ve durumu bellekte biriken bir yüzeydir. Paket, çağrıldıkça aynı sözleşmeyi tutan fonksiyonlar kümesidir. Geçişte önce yan etkisiz dönüşümler ayrılır: okuma, temizleme, özellik, bölme, eğitim, yazma. Her dönüşüm girdi nesnesini alır, çıktı nesnesini verir, küresel değişkene yazmaz.

Yapılandırma ikinci ayrımıdır. Pencere uzunluğu, eşik, tohum ve dosya yolu kodun içinde sabit durmaz. Bir dosya varsayılanı tutar, komut satırı o varsayılanın üstüne yazar, ortam değişkeni dağıtıma özel değeri taşır. Katmanlar açıktır: dosya, sonra komut, sonra ortam. Hangisinin kazandığı belgelenir.

Defter, paket kurulduktan sonra ince bir istemciye döner. Hücre, paketi içe aktarır, yapılandırmayı yükler, bir fonksiyonu çağırır ve grafiği çizer. Eğitim hesabı hücrede kopyalanmaz. Böylece defterdeki görsel deneme ile gece işi aynı fonksiyonun iki çağrısı olur.

Çıkarma sırası da bir sözleşmedir. Önce saf fonksiyon testi yazılır, sonra defter o fonksiyonu çağıracak şekilde inceltilir, en son giriş noktası komut satırına bağlanır. Ters sıra, davranışı kopyalayıp iki yerde ayrı ayrı bozar.

```mermaid
stateDiagram-v2
  [*] --> Kesif
  Kesif --> SafFonksiyon: "test yazıldı"
  SafFonksiyon --> Yapilandirma: "sabitler çıktı"
  Yapilandirma --> Komut: "giriş noktası bağlandı"
  Komut --> InceDefter: "defter istemci oldu"
  InceDefter --> [*]
```

**Nasıl okunur?** Durumlar yukarıdan aşağı, keşif defterinden saf fonksiyona, oradan yapılandırma ve komuta ilerler. Son durum, defterin hesabı kopyalamadan paketi çağıran bir istemciye indiğini gösterir.

![Notebooktan pakete dönüşüm](../assets/svg/s02-2-notebook-paket.svg)

*Şekil. Defterdeki dağınık hücreler, pakette okuma, özellik, eğitim ve yazma fonksiyonlarına ayrılır.*


Yapılandırma katmanı için Hydra veya OmegaConf kullanılabilir. İkisi de dosya ile komut satırını üst üste bindirir. Paket iskeleti [proje yapısı](python-proje.md) sayfasındaki `src` düzenine oturur. Eğitim komutunun tohum sözleşmesi [tekrarlanabilirlik](tekrarlanabilirlik.md) sayfasında bağlanır.

## Uygulama

Aşağıdaki fonksiyon, defterdeki gizli eşiği argüman yapar. Komut satırı aynı alanı dosyanın üstüne yazar.

=== "Yerel"

    ```python
    from dataclasses import dataclass


    @dataclass(frozen=True)
    class OzellikAyar:
        pencere: int
        esik: float


    def dusuk_tutar(tutar: float, ayar: OzellikAyar) -> int:
        if ayar.pencere < 1:
            raise ValueError("pencere")
        return int(tutar < ayar.esik)
    ```

=== "Yapılandırma"

    ```yaml
    ozellik:
      pencere: 7
      esik: 25.0
    egitim:
      tohum: 42
      test_orani: 0.2
    ```

Dosyadaki `esik` değeri, `egit ozellik.esik=40` gibi bir komut satırı bağlama ile o çalıştırmaya özel değişir. Defter hücresi de aynı dosyayı yükler; eşiği hücre içinde yeniden tanımlamaz. İki yüzeyin ürettiği özellik sütunu özdeş olur.

!!! warning "Sık yapılan hata"

    Defterdeki hesabı pakete kopyalayıp defteri eski haliyle bırakmak, iki uygulama üretir. Bir sonraki özellik denemesi yalnız birini günceller.

    Yapılandırmayı hem dosyada hem ortam değişkeninde hem hücre sabitinde tutup önceliği yazmamak, kümede hangi değerin yürüdüğünü gizler.

!!! tip "Bulutta yapmak"

    Gece işi aynı yapılandırma dosyasını imaja veya bir nesne deposuna koyar. İş tanımı yalnız o çalıştırmaya özel alanları komut satırında ezer. Defter, etkileşimli bir düğümde paketi kurulu halde açılır ve aynı dosyayı okur. Skor farkı görürseniz önce bağlanan yapılandırmanın çözülmüş halini günlüğe yazdırın.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Eğitim hesabı tek bir pakette duruyor ve defter o paketi içe aktarıyor.
- [ ] Eşik, pencere ve tohum kod sabitinden çıkıp yapılandırma dosyasında duruyor.
- [ ] Aynı dosya ile çalışan defter ve komut, özellik sütununda aynı değerleri üretiyor.

## Daha fazlası

- [Hydra giriş](https://hydra.cc/docs/intro/)
- [OmegaConf](https://omegaconf.readthedocs.io/)
