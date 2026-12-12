---
title: "Modül 05.6 — Streaming özellikler"
description: "Olay akışından gelen pencereyi, aynı özellik tanımının çevrimiçi deposuna damgayla iter."
tags: [streaming, kafka, push]
level: orta
duration: "25 dk"
---

# Modül 05.6 — Streaming özellikler

!!! abstract "Bu bölümde"

    - Gece yarısı dolan bir önbelleğin öğlen kararını neden bayat bıraktığını görürsünüz.
    - Olay, pencere hesabı ve itme yolunun tek şemada birleştiğini yazarsınız.
    - Geç kalan olayı açık pencereye kuralsız sokmayan bir kapı kurarsınız.

## Neden

Ödeme kararı saniye tazeliği ister. Özellik ise her gece toplu iş ile dolar. Öğlen on iki, dünkü sayıyı okur. Akışa geçmek, olayı geldikçe pencereye eklemek ve aynı FeatureView'ın çevrimiçi satırını güncellemektir. Yeni bir sütun adı açmak, eğitimi eski adreste bırakır.

Akış, ikinci bir gerçeklik kurmaz. Kafka gibi bir günlük olayı taşır. Flink veya Spark Structured Streaming kısa bir hesap yapar. Sonuç, Feature Store tanımının itme kapısına yazılır. Eğitim, aynı olay günlüğünün geçmişini noktası zamanında okur. İki yolun şeması ve penceresi özdeştir.

## Kavram

Olay günlüğü, sıralı ve yeniden okunabilir bir kayıttır. Özellik işi, günlüğün bir tüketicisidir. Tüketici konumunu saklar. İş yeniden başlayınca aynı olayı ikinci kez eklememek veya eksik aralığı kapatmak bu konuma bağlıdır. Konumsuz bir tüketici, pencereyi şişirir.

Pencere, olay zamanına göre tanımlanır. İşleme zamanı, gecikme ve yeniden çalıştırmada kayar. Eğitim dürüstlüğü olay zamanını ister. Geç kalan olay için bir eşik yazılır. Eşik içindeki olay açık pencereye girer. Eşiğin dışındaki olay sonraki sürüme not düşer, açık pencerenin toplamını sessizce değiştirmez.

İtme, hesabın sonucunu çevrimiçi depoya yazar ve özellik zamanını da yazar. Yalnız sayıyı yazmak, servisin tazelik kapısını kör eder. Toplu materyalizasyon aynı anahtara yazıyorsa iki yazıcının önceliği ilan edilir. İlan yoksa gece işi, saniye penceresinin üstünü örter.

Bu sayfa bir akış motoru kursu değildir. Motorun penceresi, durum deposu ve teslim garantisi motorun belgesindedir. Burada kural, motorun çıktısının FeatureView şemasına ve olay zamanına bağlanmasıdır. Bağ yoksa akış, hızlı bir skew üretir.

```mermaid
flowchart LR
  A["Olay günlüğü"] --> B["Pencere hesabı"]
  B --> C["İtme"]
  C --> D["Çevrimiçi depo"]
  A --> E["Geçmiş okuma"]
  E --> F["Eğitim"]
```

**Nasıl okunur?** Olay günlüğü ikiye ayrılır. Canlı dal pencere hesabından itmeye ve çevrimiçi depoya gider. Geçmiş dal aynı günlüğü eğitim okumasına verir. İki dal aynı şemayı kullanır.

![Özellik yaşam döngüsü](../assets/svg/s05-3-feature-yasam.svg)

*Şekil. Akıştan gelen değer, yaşam döngüsünde materyalizasyonun hızlı halidir ve aynı sürümde kalır.*


Toplu girişin geç olay kuralı [ingestion](../04-veri/ingestion.md) sayfasındakiyle aynı dürüstlüktedir. Feast itme kapısı [Feast](feast.md) tanımının `online` yüzüdür. Tazelik reddi [kavram](kavram.md) sayfasındaki `taze_mi` fonksiyonuna bağlanır.

## Uygulama

İtme, zaman damgası yoksa çevrimiçi satırı yazmaz. Geç olay eşiği saniye cinsindendir.

=== "Yerel"

    ```python
    def itmeye_hazir(olay_ani: int, simdi: int, gec_esik_saniye: int) -> bool:
        if olay_ani > simdi:
            return False
        return simdi - olay_ani <= gec_esik_saniye
    ```

=== "Kayıt"

    ```yaml
    akis:
      gunluk: odeme-olaylari
      pencere: 1h
      olay_zamani: olay_zamani
      gec_esik_saniye: 120
      hedef: islem_ozellikleri
    ```

`itmeye_hazir` yanlışsa olay bir kenara alınır ve açık pencereye eklenmez. Hedef ad, toplu FeatureView ile aynıdır. Ayrı bir `islem_sayisi_canli` sütunu açılmaz.

!!! warning "Sık yapılan hata"

    Akış toplamına yeni bir özellik adı vermek, eğitimi toplu adreste bırakıp servisi canlı adrese bağlar.

    İşleme zamanına göre pencere kapatmak, yeniden çalıştırmada başka bir toplam üretir.

!!! tip "Bulutta yapmak"

    Yönetilen bir günlük ve bir akış işi aynı kaydı uygular. Çevrimiçi depo, bulutun anahtar-değer hizmeti olabilir. Tüketici konumu işin durumundadır, kodun içinde sabit bir ofset değildir. Bölge, olayın yerleşimiyle aynı soruyu taşır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Canlı itme ile eğitim okuması aynı özellik adını kullanıyor.
- [ ] Geç kalan olay ilan edilen eşiğin dışında açık pencereye girmiyor.
- [ ] Çevrimiçi satırda özellik zaman damgası var.

## Daha fazlası

- [Apache Kafka belgesi](https://kafka.apache.org/documentation/)
- [Feast belgesi](https://docs.feast.dev/)
