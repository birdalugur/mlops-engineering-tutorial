---
title: "Modül 01.1 — Gizli teknik borç"
description: "Sculley ve arkadaşlarının çerçevesiyle ML sisteminde kodun neden küçük kaldığı."
tags: [borc, sculley]
level: giris
duration: 30 dk
---

# Gizli teknik borç

Sculley ve arkadaşlarının 2015 tarihli makalesi, ML kodunun üretim sisteminin küçük bir kutusu olduğunu söyler. Kutunun etrafında veri toplama, özellik üretimi, doğrulama, servis, izleme ve yapılandırma durur. Borç, bu halkalar birbirine gizli sözleşmelerle bağlandığında birikir. Geleneksel yazılım borcu gibi refactor ile tek başına erimez.

!!! abstract "Bu bölümde"
    - Neden model kodu sistemin küçük parçasıdır
    - Yapıştırıcı kod, boru hattı ormanı ve ölü özellik
    - Borcu görünür kılan kayıtlar

## Neden

Bir notebook, iki yüz satırda modeli eğitir. Üretimde aynı tahmin için özellik işi başka bir depoda, eşik başka bir config dosyasında, geri alma ise kimsenin bilmediği bir betiktedir. Altı ay sonra özelliği üreten kişi ayrılır. Model durmaz. Model yavaşça yanlışlaşır. Borç, faizini metrik olarak değil, gece olayı olarak öder.

## Kavram

Yapıştırıcı kod, genel bir kütüphaneyi tek bir modele uydurmak için yazılan ince katmandır. Katman çoğalınca yükseltme yapılamaz. Boru hattı ormanı, aynı veriyi üç ayrı işte yeniden temizler. Ölü deneysel kod yolu, bayrak arkasında unutulur ve bir gün açılır. Veri bağımlılığı, derleyicinin görmediği bağdır. Şema değişince test değil, tahmin bozulur.

Bu borç ahlaki bir eleştiri değildir. Görünür kılınırsa yönetilir. Görünür kılan şeyler şunlardır: veri sözleşmesi, özellik tanımının tek yerde durması, model kartı, sürüm alias'ı ve alarm. Kursun sonraki modülleri bu kayıtların her birini ayrı ayrı kurar.

```mermaid
flowchart TB
  A["Model kodu"] --- B["Ozellik hattı"]
  A --- C["Yapilandirma"]
  A --- D["Servis"]
  A --- E["Izleme"]
  A --- F["Veri toplama"]
```

Nasıl okunur? Ortadaki kutu kasıtlı olarak küçüktür. Etrafındaki kutular olmadan ortadaki kutu üretim değildir.

![ML kodu sistemin küçük parçası](../assets/svg/s01-1-sculley.svg)

*Şekil. Solda notebook'ta görünen iş, sağda üretimde duran iş.*

## Uygulama

Bir sistemi tararken şu başlıkları say:

```text
veri toplama
ozellik uretimi
dogrulama
egitim
degerlendirme
servis
izleme
yapilandirma
```

Her başlık için sahip ve depo yolu yaz. Sahipsiz başlık, borcun faiz işlediği yerdir. Bu liste design doc'un "operasyon" bölümüne yapışır. Şablon `templates/ml-design-doc.md` içindedir.

!!! warning "Sık yapılan hata"
    Borcu "daha temiz model kodu" ile kapatmaya çalışmak. İkinci hata, makaleyi araç reklamı gibi okumaktır. Makale araç önermez. Kayıt önerir.

!!! tip "Bulutta yapmak"
    Yönetilen feature store yapıştırıcı kodun bir kısmını siler. Silinen kısmın sözleşmesi yine yazılır. Yönetilen servis, sahibi ortadan kaldırmaz.

## Kontrol

- [ ] Sekiz başlıktan hangisinin sahipsiz olduğunu söyleyebiliyorum
- [ ] Yapıştırıcı kodu bir örnekle tarif edebiliyorum
- [ ] Model kodunun neden küçük kutu olduğunu çizmeden anlatabiliyorum

## Daha fazlası

- [Makale, NeurIPS 2015](https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems)
- [Yaşam döngüsü](yasam-dongusu.md)
- [Veri sözleşmeleri](../04-veri/sozlesmeler.md)
