---
title: "Modül 05.8 — Embedding ve vektör"
description: "Gömme vektörünün sürümünü özellik kaydında tutar ve benzerlik aramasını vektör deposuna bırakır."
tags: [embedding, vektor, feature-store]
level: orta
duration: "25 dk"
---

# Modül 05.8 — Embedding ve vektör

!!! abstract "Bu bölümde"

    - Sorgu ile belgenin farklı ön işlemden geçmesinin neden aynı uzayı bozduğunu görürsünüz.
    - Gömme modelinin adı, boyutu ve sürümünü özellik tanımının parçası yaparsınız.
    - Yakın komşu aramasının görevini vektör deposuna, varlığın güncel vektörünü kayıtlı tanıma bağlarsınız.

## Neden

Arama ekibi belge gömmelerini bir dosyada, sorgu gömmelerini serviste üretir. İki kodun normalizasyonu farklıdır. Benzerlik skoru yüksek görünür, doğru belge ilk beşe girmez. Dosyanın hangi gömme modeliyle üretildiği de yazılmamıştır. Yeni model yayınınca eski vektörler yeni sorgularla aynı sütunda kalır.

Gömme bir özelliktir. Üreten modelin adı, boyutu ve ön işlem sürümü Feature Store kaydına girer. Varlığın güncel vektörü bu sürümle materyalize olur. Milyonlarca komşu arasında arama ise bir vektör deposunun işidir. Depo, özelliğin kendisi değildir. İkisi, sürüm dizesiyle konuşur.

## Kavram

Vektör, karar anındaki metnin bir fonksiyonudur. Fonksiyon değişince eski vektör yeni fonksiyonun uzayında değildir. Bu yüzden sütun adı `gommme` diye kalmaz, `gommme_model@7` gibi bir sürüm taşır. Eğitim ve servis aynı sürümü yükler. Yüklenemezse istek geri dönüşe gider, eski uzayda arama yapmaz.

Ön işlem, fonksiyonun parçasıdır. Küçük harf, dil, kesme ve en fazla token sayısı sürüm dosyasındadır. Sorgu yolu ile belge yolu aynı dosyayı okur. İki yolun 'küçük bir farkı', benzerliği başka bir uzaya taşır. Fark, ayrı bir deney olarak kayda geçer, sessiz bir yama olarak değil.

Feature Store, varlık için güncel vektörü ve sürümü tutar. Vektör deposu, bu vektörlerin üzerinde yakın komşu indeksi tutar. İndeks, sürüm değişince yeniden kurulur veya yeni bir koleksiyon açılır. Eski koleksiyon, eski modelin ömrü bitene kadar durur. Tek koleksiyona iki sürüm yazmak, komşuluğu anlamsızlaştırır.

Boyut ve mesafe ölçüsü de sözleşmedir. Kosinüs ile iç çarpım, normalizasyon varsayımı farklıysa başka sıralama üretir. Ölçü, indeks kurulurken seçilir ve kayıtta yazılır. Servis, ölçü parametresini istekten serbestçe değiştirmez.

```mermaid
flowchart LR
  A["Metin"] --> B["Ön işlem sürümü"]
  B --> C["Gömme modeli"]
  C --> D["Özellik kaydı"]
  D --> E["Vektör deposu"]
  E --> F["Yakın komşu"]
```

**Nasıl okunur?** Metin, ilan edilen ön işlemden ve gömme modelinden geçer. Vektör önce özellik kaydına, oradan aynı sürümle vektör deposuna gider. Yakın komşu, bu sürümün indeksinden okunur.

![Skew noktaları](../assets/svg/s05-2-skew.svg)

*Şekil. Sorgu ve belge farklı ön işlem kullanırsa skew, vektör uzayında oluşur.*


Metin deseninin üretim kuralı [özellik desenleri](feature-desenleri.md) sayfasındadır. Sürümün deney kaydına yazılması [sahiplik](sahiplik.md) ile aynı parametredir. Belge aramasının ürün metriği [vaka çalışmaları](../03-sistem-tasarimi/vakalar.md) içindeki belge satırındadır.

## Uygulama

Servis, kayıtlı sürümden başka bir vektörü indekse yazmaz. Boyut uyuşmazsa satır reddedilir.

=== "Yerel"

    ```python
    def vektor_uygun(boyut: int, beklenen: int, surum: str, kayitli: str) -> bool:
        if boyut != beklenen:
            return False
        return surum == kayitli
    ```

=== "Kayıt"

    ```yaml
    gomme:
      ad: belge_vektor
      model: gomme@7
      boyut: 768
      olcu: kosinus
      on_islem: metin@3
    indeks:
      koleksiyon: belge-gomme-7
    ```

`vektor_uygun` yanlışsa itme olmaz. Koleksiyon adı sürümü taşır. `gomme@8` yeni bir koleksiyon açar. Özellik kaydı, varlığın hangi koleksiyonda aranacağını söyler.

!!! warning "Sık yapılan hata"

    İki gömme modelinin vektörünü aynı koleksiyona yazmak, yakın komşuyu iki uzayın karışımından seçer.

    Sorgu normalizasyonunu serviste, belge normalizasyonunu gece işinde ayrı tutmak, aynı `on_islem` sürümünü yalanlar.

!!! tip "Bulutta yapmak"

    Yönetilen bir vektör hizmeti indeksi tutar. Özellik kaydı yine repoda veya Feature Store kaydındadır. Hizmetin koleksiyon adı, `gomme@7` dizesini içerir. Ad yalnız 'prod' ise sürüm kaybolur ve bu sayfanın kapısı kapanmaz.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Gömme modelinin sürümü, boyutu ve ölçü tipi kayıtta.
- [ ] Sorgu ve belge aynı ön işlem sürümünü okuyor.
- [ ] İki model sürümü aynı vektör koleksiyonuna yazılmıyor.

## Daha fazlası

- [Feast belgesi](https://docs.feast.dev/)
- [MLflow belgesi](https://mlflow.org/docs/latest/)
