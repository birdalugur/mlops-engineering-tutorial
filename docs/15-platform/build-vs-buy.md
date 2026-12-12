---
title: "Modül 15.7 — Build, buy, yönetilen"
description: "Kendin kur, açık birleşim, yönetilen hizmet ve uçtan uca üründe toplam sahip olma kalemlerini sayar."
tags: [tco, yönetilen, açık-birleşim]
level: ileri
duration: 25 dk
---

# Modül 15.7 — Build, buy, yönetilen

!!! abstract "Bu bölümde"

- Dört kurulum biçimini kontrol, süre ve işin türüne göre okursunuz.
- Databricks, SageMaker, Vertex AI, Kubeflow ve Domino kavramlarını yerine koyarsınız.
- Toplam sahip olma maliyetini on kalem olarak sayar, fiyat yazmazsınız.

## Neden

Bir ekip not defteri sunucusunu baştan yazmaya karar verdi. Çeyrek, kimlik, imaj ve boşta kapanma işiyle geçti. Altın yolun şablonu bekledi. Çekirdek yetkinlik, skorun özellik sözleşmesi ve değerlendirme kapısıydı. Not defteri sunucusu emtia işti. Emtia, piyasada hazır bulunan ve fark yaratmayan parçadır. Çeyrek sonunda sunucu açıldı, benimseme ölçüsü yerinde kaldı.

Karar dört seçenekte okunur. Kendin kur, kontrolü yüksek tutar ve süresi uzundur. Ayırt edici çekirdek için uygundur. Açık birleşim, açık parçaları sözleşmeyle yan yana koyar. Kontrol yüksektir, süre ortadır. Bu kursun duruşu budur. Yönetilen hizmet, işletmeyi devreder, süreyi kısaltır, sınırı sözleşmede görünür kılar. Uçtan uca ürün, standart işi kısa sürede alır, kontrol düşer.

## Kavram

Databricks, veri ve model işlerini ortak bir çalışma alanında toplayan yönetilen ortamdır. SageMaker, AWS üzerindeki eğitim ve yayın hizmetleri ailesidir. Vertex AI, Google Cloud üzerindeki eğitim, kayıt ve yayın yüzeyidir. Kubeflow, Kubernetes üstünde hat, not defteri ve yayını açık bileşenlerle kurar. Domino, araştırma işlerini kurumsal denetime bağlayan veri bilimi platformudur. Her ad, kontrol, süre ve çıkış yükü taşır.

Toplam sahip olma maliyeti, kısa adıyla TCO, satın alma anının ötesindeki kalemlerin toplamıdır. Bu sayfa on kalem sayar. Lisans. Eğitim hesabı. Yayın hesabı. Depolama. Ağ. İşletme emeği. Yükseltme emeği. Geçiş. Çıkış. Destek. On kalem vardır. Birim fiyat yazılmaz. Satıcının güncel sayfası lisans kalemini doldurur. Karşılaştırma, hangi kalemin sizde kaldığını göstermek içindir.

Çekirdek sizde kalır. Özellik sözleşmesi, değerlendirme ve sahiplik evde tutulur. Not defteri sunucusu ve nesne deposu yönetilen olabilir. Açık birleşim, bu ayrımı araç değiştirerek korur. Uçtan uca ürün, standart bir raporlama işinde hız kazandırır. Ayırt edici skor hizmetinde kontrolü daraltır. Seçim bir slogan olarak kalmaz. On kalemin kaçı iç ekibe yazılmış, tablo onu gösterir.

Çıkış kalemi karar anında yazılır. Veri dışa aktarımı, model artefaktının taşınması, kimliklerin çözülmesi ve şablonun yeniden kurulması ayrı satırlardır. Çıkış yazılmamış yönetilen hizmet, sonraki yılın zorunluluğu gibi durur. Açık kayıt defteri formatı, çıkış satırını kısaltır. Format seçimi sürüm tablosundaki pinlerle yapılır.

```mermaid
flowchart TD
  A["Çekirdek yetkinlik"] --> B["Kendin kur"]
  C["Emtia iş"] --> D["Yönetilen hizmet"]
  E["Açık birleşim"] --> F["On kalem"]
  B --> F
  D --> F
  G["Uçtan uca ürün"] --> F
```

Nasıl okunur? Çekirdek yetkinlik kendin kur seçeneğine, emtia iş yönetilen hizmete gider. Dört seçenek de on kalemlik dökümde buluşur. Döküm fiyat taşımaz, kalem taşır.

![Kendin kur, açık birleşim, yönetilen ve uçtan uca ürün karşılaştırması](../assets/svg/s15-2-build-buy.svg)

*Şekil. Sütunlar kontrol, süre ve ne zaman sorusunu yan yana koyar. Açık birleşim bu kursun duruşudur.*

## Uygulama

Yerel fonksiyon on kalemi sayar ve sayıyı döndürür. Liste lisans, iki hesap, depolama, ağ, iki emek, geçiş, çıkış ve destektir. Kubernetes kaydı seçenek adlarını tutar. Bulut belgesi evde kalan sözleşmeyi ve yönetilebilecek emtiayı ayırır. Fiyat alanı yoktur.

=== "Yerel"

    ```python
    KALEMLER = (
        "lisans",
        "egitim_hesabi",
        "yayin_hesabi",
        "depolama",
        "ag",
        "isletme_emegi",
        "yukseltme_emegi",
        "gecis",
        "cikis",
        "destek",
    )


    def kalem_sayisi() -> int:
        return len(KALEMLER)
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: kurulum-karari
      namespace: platform
    data:
      secenekler: |
        kendin-kur
        acik-birlesim
        yonetilen
        uctan-uca
      evde_kalan: ozellik-sozlesmesi
    ```

=== "Bulut"

    ```yaml
    secim: acik-birlesim
    evde:
      - ozellik-sozlesmesi
      - degerlendirme
      - sahiplik
    yonetilen_olabilir:
      - not-defteri-sunucusu
      - nesne-deposu
    kalem_sayisi: 10
    fiyat_yok: true
    ```


!!! warning "Sık yapılan hata"

- TCO hesabına yalnızca lisans satırı yazmak. Emek, çıkış ve boşta kalan kapasite görünmez.
- Bu sayfadaki kalemlere birim fiyat uydurmak. Fiyat güncel satıcı belgesinde durur.

!!! tip "Bulutta yapmak"

Yönetilen hizmette bölgeyi veri yerleşimine göre seçin. Artefaktı açık formatta dışa yazın. Kota ve sahip etiketini yereldeki şemayla aynı tutun. Saatlik ücret tablosunu bu depoya kopyalamayın, satıcı sayfasına bakın.

## Kontrol

- [ ] Dört seçeneği kontrol, süre ve ne zaman sorusuyla yazdım.
- [ ] On kalemi saydım ve fiyat hücresini boş bıraktım.
- [ ] Özellik sözleşmesi, değerlendirme ve sahipliği evde kalan çekirdek olarak işaretledim.

## Daha fazlası

- [Databricks makine öğrenimi](https://docs.databricks.com/en/machine-learning/index.html)
- [Amazon SageMaker nedir](https://docs.aws.amazon.com/sagemaker/latest/dg/whatis.html)
- [Vertex AI belgesi](https://cloud.google.com/vertex-ai/docs)
- [Kubeflow tanıtımı](https://www.kubeflow.org/docs/started/introduction/)
- [Domino belgesi](https://docs.dominodatalab.com/)
- [Güvenilirlik](guvenilirlik.md)
