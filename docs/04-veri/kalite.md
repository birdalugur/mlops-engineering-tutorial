---
title: "Modül 04.3 — Veri kalitesi"
description: "Şema, aralık ve dağılım kurallarını eğitim başlamadan duran bir kalite kapısına çevirir."
tags: [kalite, pandera, great-expectations]
level: temel
duration: "30 dk"
---

# Modül 04.3 — Veri kalitesi

!!! abstract "Bu bölümde"

    - Boşluk oranı sessizce artan bir sütunun skoru nasıl kaydırdığını görürsünüz.
    - Şema doğrulaması ile istatistiksel kuralın farklı kapılar olduğunu ayırırsınız.
    - Kırmızı kapının eğitim sürecini çıkış koduyla durdurmasını sağlarsınız.

## Neden

Müşteri yaşı sütunu bir süredir yüzde yirmi boş gelmektedir. Eğitim, boşları ortanca ile doldurur ve F1 düşüşünü modele yorar. Şema hâlâ 'float' göründüğü için iş yeşildir. Dağılım kuralı yoktur. Doldurma, hatayı nazik bir sayıya çevirmiştir.

Kalite kapısı iki katmandır. Birincisi şemadır: tür, zorunluluk, kabul edilen kategori. İkincisi istatistiktir: boşluk oranı, uç değer, satır sayısı, kategorinin ani kaybı. İkisi de kırmızıysa eğitim süreci açılmaz ve olay kaydı hangi kuralın kırıldığını yazar.

## Kavram

Şema, satırın şeklidir. Sütun var mı, türü doğru mu, anahtar boş mu. Şema kırılması genellikle üretici tarafta bir yayın veya yanlış bir dönüşümdür. Bu sınıf hızlıdır ve örneksiz de yakalanabilir. Pandera veya Pydantic bu katmanı satır üzerinde sınar.

İstatistiksel kural, şekli doğru olan verinin davranışıdır. Boşluk oranı eşiği, değer aralığı, satır sayısının beklenen banda sığması, yeni bir kategorinin oranı. Great Expectations ve Soda bu katmanın yaygın ifadeleridir. Araç adı değişse de kuralın kendisi eşik ve ölçüdür.

Kapı, uyarı ile hata ayırır. Uyarı kayda geçer, eğitim sürebilir. Hata süreci durdurur. Ayrım önceden yazılır. Her kuralı hata yapmak geceyi sürekli kırmızıya düşürür. Her kuralı uyarı yapmak kapıyı süs yapar. Boş anahtar hatadır. Yüzde birlik boşluk artışı uyarı olabilir.

Kapı sonucu bir artefakttır. Hangi sürüm, hangi kural, hangi ölçülen değer. Sonuç, deney kaydının yanına yazılır. Yeşil bir skor, yeşil bir kapının çocuğudur. Kapı dosyası yoksa skor köksüzdür.

```mermaid
flowchart TD
  A["Sürüm"] --> B["Şema"]
  B --> C["İstatistik"]
  C --> D{"Kural sınıfı"}
  D -->|hata| E["Eğitimi durdur"]
  D -->|uyarı| F["Kayda yaz ve devam et"]
```

**Nasıl okunur?** Sürüm önce şemadan, sonra istatistikten geçer. Kural hata sınıfındaysa eğitim durur. Uyarı sınıfındaysa ölçülen değer kayda yazılır ve süreç devam eder.

![Veri sorunları piramidi](../assets/svg/s04-3-veri-piramidi.svg)

*Şekil. Şema kırılması piramidin tabanındadır; dağılım kayması daha yukarıda ve daha geç fark edilir.*


Sözleşmedeki eşikler [sözleşmeler](sozlesmeler.md) sayfasından gelir. Araç sürümü uydurulmaz; Great Expectations, Soda ve Pandera pin'i [sürüm tablosundadır](../ek/surum-tablosu.md). Kapının deney kaydına yazılması [deney takibi](../06-deney-takibi/lineage.md) ile birleşir.

## Uygulama

Kapı, boş anahtarı hata, boşluk oranını eşikle karşılar. Eşik aşılırsa süreç çıkar.

=== "Yerel"

    ```python
    def kalite_kapisi(satir_sayisi: int, bos_anahtar: int, bos_oran: float) -> None:
        if satir_sayisi < 1:
            raise RuntimeError("bos kume")
        if bos_anahtar > 0:
            raise RuntimeError("bos anahtar")
        if bos_oran > 0.05:
            raise RuntimeError("bosluk orani")
    ```

=== "Kayıt"

    ```yaml
    kurallar:
      - ad: musteri_id
        sinif: hata
        kural: bos-olamaz
      - ad: yas
        sinif: hata
        kural: bosluk-orani
        tavan: 0.05
      - ad: yeni_kategori
        sinif: uyari
        kural: oran
        tavan: 0.02
    ```

`kalite_kapisi` hata sınıfını süreç çıkışı yapar. Uyarı sınıfı bu fonksiyona girmez, ayrı bir kayıt satırı olarak yazılır. Eğitim komutu, fonksiyon istisna kaldırırsa skor dosyası üretmez.

!!! warning "Sık yapılan hata"

    Boş değerleri ortanca ile doldurup kapıyı atlamak, şema yeşil görünürken dağılımı değiştirir.

    Tüm kuralları uyarı yapmak, kırmızı bir sütunun eğitimi durdurmamasına yol açar.

!!! tip "Bulutta yapmak"

    Aynı kurallar, uzak bir veri kalite hizmetinde de çalışabilir. Eğitim işi, hizmetin koşu kimliğini beklemeden başlamaz. Hizmet yoksa bu sayfadaki fonksiyon işin ilk adımı olarak yerinde durur. Eşik her iki yerde de sözleşmeden okunur.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Boş anahtar eğitim sürecini sıfırdan farklı çıkış koduyla durduruyor.
- [ ] Boşluk oranı eşiği sözleşmede yazıyor ve ölçülen değer kayda geçiyor.
- [ ] Uyarı ile hata sınıfları ayrı ve kapı sonucu dosyada duruyor.

## Daha fazlası

- [Pandera belgesi](https://pandera.readthedocs.io/)
- [Great Expectations belgesi](https://docs.greatexpectations.io/)
