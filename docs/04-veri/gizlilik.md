---
title: "Modül 04.8 — Gizlilik"
description: "Kimlik bilgisini eğitim kümesinden ayırır, maskeleme ve sentetik veriyi amaçla sınırlar. Bu sayfa hukuki tavsiye değildir."
tags: [gizlilik, pii, gdpr]
level: temel
duration: "30 dk"
---

# Modül 04.8 — Gizlilik

!!! abstract "Bu bölümde"

    - Doğrudan kimliğin özellik dosyasına kopyalanmasının neden bir olay olduğunu görürsünüz.
    - Maskeleme, anonimleştirme ve sentetik verinin farklı vaatlerini ayırırsınız.
    - Eğitim kümesinde kimlik sütunu arayan bir kapıyı çalıştırırsınız. Bu sayfa hukuki tavsiye değildir.

## Neden

Özellik dışa aktarımı, hata ayıklama için e-posta ve telefon sütununu da Parquet dosyasına koyar. Dosya deney kaydının artefakt kovasına düşer. Kova, model okuyan herkese açıktır. Kimlik, skor için gerekli değildir; yine de çoğaltılmıştır. Olay, modelin kötü skorundan önce gizlilik olaydır.

Bu sayfa hukuki tavsiye değildir. Teknik hedef dardır: eğitim ve skor artefaktı, kararı üretmek için gerekmeyen doğrudan kimliği taşımaz. Hukuki dayanak, işlenen ülkenin mevzuatı ve kurumun kendi hukuk ekibidir. GDPR gibi çerçeveler burada yalnız mühendisin kapıda arayacağı soruları hatırlatır.

## Kavram

Doğrudan kimlik, kişiyi tek başına gösteren değerdir: ad, e-posta, telefon, ulusal kimlik, cihazın ham reklam kimliği. Model çoğu zaman bu değeri değil, ondan türeyen ve geri çevrilemeyen bir grubu ister. Türetme, eğitim dosyası yazılmadan önce biter. Ham değer artefakta kopyalanmaz.

Maskeleme, değeri gösterimde gizler ama geri döndürülebilir bir eşleme tutabilir. Anonimleştirme, geri döndürmeyi makul biçimde kapatmayı hedefler. İkisi aynı vaat değildir. Küçük bir grupta maskelenmiş posta kodu hâlâ kişiyi gösterebilir. Bu yüzden 'maskelendi' cümlesi, dosyanın güvenli olduğu anlamına gelmez. Küme boyutu ve seyrek kombinasyon ayrıca yazılır.

Sentetik veri, gerçek satırın kopyası değil, dağılımdan üretilmiş bir örnektir. Üretim modeli sentetik kümede seçilmez. Sentetik küme, hat geliştirme ve demo içindir. Gerçek değerlendirme, yetkisi olan ortamda gerçek ve olgunlaşmış etiketle yapılır. Sentetik ile gerçeği aynı liderlik tablosunda karıştırmak, iki farklı dünyanın skorunu birleştirir.

Kapı, bilinen kimlik sütun adlarını ve basit desenleri reddeder. Kapı hukuk analizinin yerini tutmaz. Kapı, en sık kazayı, yani ham sütunun kopyalanmasını, eğitim başlamadan keser. Şüpheli bir sütun, hukuk ve veri ekibi bakmadan özellik listesine girmez.

```mermaid
flowchart LR
  A["Ham kayıt"] --> B["Gerekli alanlar"]
  B --> C["Kimlik kapısı"]
  C --> D["Eğitim kümesi"]
  A --> E["Yetkili kasa"]
```

**Nasıl okunur?** Ham kayıt ikiye ayrılır. Karar için gereken alanlar kimlik kapısından geçer ve eğitim kümesine girer. Doğrudan kimlik, yetkili kasada kalır ve artefakt kovasına kopyalanmaz.

![Veri sorunları piramidi](../assets/svg/s04-3-veri-piramidi.svg)

*Şekil. Ham kimliğin eğitim dosyasına sızması, piramidin tabanındaki önlenebilir bir olaydır.*


Sözleşmedeki sütun listesi [sözleşmeler](sozlesmeler.md) sayfasında kimlik içermemelidir. Özellik deposuna gidecek alanlar [Feature Store](../05-feature-store/index.md) modülünde aynı kapıdan geçer. Mevzuat ayrıntısı kurumun hukuk ekibine aittir. Bu sayfa hukuki tavsiye değildir.

## Uygulama

Kapı, yasak adları ve e-posta desenini reddeder. Liste eksik olabilir; amacı en sık kopyalama kazasını kesmektir.

=== "Yerel"

    ```python
    import re

    YASAK = {"email", "e_posta", "telefon", "tc_kimlik", "ad_soyad"}
    EPOSTA = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


    def kimlik_var_mi(sutunlar: list[str], ornek: str) -> bool:
        if any(s.casefold() in YASAK for s in sutunlar):
            return True
        return EPOSTA.match(ornek) is not None
    ```

=== "Kayıt"

    ```yaml
    gizlilik:
      hukuki_tavsiye: false
      ham_kimlik_artefakta: yasak
      sentetik_kullanim: yalniz-gelistirme
      degerlendirme: gercek-yetkili-ortam
    ```

`kimlik_var_mi` doğruysa eğitim dosyası yazılmaz. Sentetik kümenin kaydı `sentetik_kullanim` alanını taşır ve liderlik tablosuna üretim skoru olarak girmez. Değerlendirme kümesi yetkili ortamda kalır.

!!! warning "Sık yapılan hata"

    E-postayı özellik dosyasına 'sonra sileriz' diye koymak, ara artefaktı kimlik deposuna çevirir.

    Sentetik kümede seçilen modeli, gerçek kümede ölçmeden yayına almak, iki dağılımın skorunu bir sanır.

!!! tip "Bulutta yapmak"

    Ham kimlik, erişimi dar bir kasada kalır. Eğitim rolünün o kasaya okuma izni yoktur. İzin varsa bile dışa aktarım kapısı sütun listesini keser. Yönetilen bir maskeleme hizmeti kullanılıyorsa çıkan dosya aynı kapıdan bir kez daha geçer. Bu düzen hukuki tavsiye değildir.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Eğitim artefaktının sütun listesinde doğrudan kimlik adı yok.
- [ ] Sentetik küme üretim liderlik tablosuna yazılmıyor.
- [ ] Dokümanda sayfanın hukuki tavsiye olmadığı ve hukuk ekibinin sahibi olduğu yazıyor.

## Daha fazlası

- [GDPR metni](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
