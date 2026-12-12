---
title: "Modül 06.9 — Takım iş akışı"
description: "Deney adı, etiket ve inceleme sırasını ekipçe tekrar edilebilir bir akışa bağlar."
tags: [is-akisi, etiket, inceleme]
level: orta
duration: "25 dk"
---

# Modül 06.9 — Takım iş akışı

!!! abstract "Bu bölümde"

    - Kişisel deney adlarının neden ortak tabloyu okunamaz kıldığını görürsünüz.
    - Ad, etiket ve inceleme durumunun kurallarını yazarsınız.
    - Adayın, zorunlu etiketler dolmadan inceleme durumuna geçmesini engellersiniz.

## Neden

Aynı projede `test`, `test2`, `ugur-son`, `deneme` adları birikir. İki kişi aynı hafta `son` kullanır. Etiket yoktur. İnceleme, ekran görüntüsüyle yapılır. Bir ay sonra hangi deneyin üretim sorusuna ait olduğu aranamaz.

İş akışı, adı ve etiketi sözleşmeye bağlar. Deney adı, iş kararının kısa adıdır. Etiket, sahip takımını, veri kesimini ve durumu taşır. Durum; taslak, inceleme, aday ve rafa kalktı olarak ilerler. Kişisel ad, ortak tabloda yer almaz.

## Kavram

Ad, değişmeyen bir sorudur: `dolandiricilik-odeme` gibi. Kişi adı ve tarih, adın içine girmez. Tarih, çalıştırmanın kendi zaman damgasıdır. Aynı sorunun bütün aramaları aynı deneyde toplanır. Yeni bir iş kararı, yeni bir ad açar.

Etiketler zorunlu bir kümedir: sahip takım, kesim kimliği, özellik sürümü, durum. Etiket, parametrenin yerine geçmez. Parametre ölçümü bağlar, etiket aramayı bağlar. İkisi de doludur. Biri boşsa çalıştırma ortak listede görünmez.

İnceleme, aday durumuna geçmeden önceki insan okumasıdır. Okuma, taban farkına, dilime ve köken alanlarına bakar. İnceleme notu, çalıştırmanın açıklamasına yazılır. Sohbette kalan not, akışın parçası değildir.

Rafa kalkan deneme silinmez. Silmek, neden elendiğini de siler. Rafa kalkma gerekçesi bir etikettir. Disk baskısı varsa artefaktın yaşam süresi ayrıca yazılır, metadatayı silmek yerine gövde soğuğa alınır. Ortak tablo, kişisel denemeyi gizlemez; kişisel deneme ortak ada hiç girmez. Böylece arama, iş sorusunun tarihini gösterir.

```mermaid
stateDiagram-v2
  [*] --> Taslak
  Taslak --> Inceleme: "zorunlu etiket"
  Inceleme --> Aday: "kapı geçti"
  Inceleme --> Rafta: "gerekçe yazıldı"
  Aday --> [*]
```

**Nasıl okunur?** Taslak, zorunlu etiketler dolunca incelemeye gelir. Kapı geçtiyse aday, gerekçe yazıldıysa rafta durumu seçilir. Raftaki kayıt silinmez.

![Tekrarlanabilirlik posteri](../assets/svg/s06-3-tekrarlanabilirlik.svg)

*Şekil. Takım akışı, posterdeki alanları etiket ve durum olarak ortak tabloda tutar.*


Kapının sayısal hali [değerlendirme](degerlendirme.md) sayfasındadır. Köken alanları [lineage](lineage.md) bölümündedir. Conventional commit disiplini [Git](../02-temeller/git.md) sayfasındaki mesajla aynı incelemenin kod yarısıdır.

## Uygulama

Durum geçişi, zorunlu etiketler yoksa inceleme açmaz. Kişi adı deney adına girerse kayıt reddedilir.

=== "Yerel"

    ```python
    import re

    ZORUNLU = ("sahip", "kesim", "feature_surumu", "durum")
    KISI_ADI = re.compile(r"(kisi|son|deneme|test\d*)$", re.IGNORECASE)


    def ad_gecerli(ad: str, etiket: dict[str, str]) -> bool:
        if KISI_ADI.search(ad):
            return False
        return all(etiket.get(alan) for alan in ZORUNLU)
    ```

=== "Kayıt"

    ```yaml
    deney_adi: dolandiricilik-odeme
    etiketler:
      sahip: odeme-ml
      kesim: "2026-10-01"
      feature_surumu: tutar_ort@4
      durum: inceleme
    ```

`ad_gecerli` yanlışsa çalıştırma ortak deneyde açılmaz. Kişisel deneme, yerel not defterinde kalabilir ve toplantıya gelmez. `durum: inceleme` ancak köken kapısı geçtikten sonra yazılır.

!!! warning "Sık yapılan hata"

    Deney adına kişi ve `son` eklemek, aynı sorunun çalıştırmalarını iki deneyde dağıtır.

    Raftaki denemeyi silmek, elenme gerekçesini ve artefakt özetini birlikte yok eder.

!!! tip "Bulutta yapmak"

    Yönetilen hizmette deney oluşturma yetkisi, ad şablonuna bağlanır. Şablona uymayan ad, API tarafından reddedilir. Etiket şeması, istemci sarmalayıcısında ve sunucu tarafında aynı listeyi kullanır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Ortak deney adı kişi veya `son` içermiyor.
- [ ] Sahip, kesim, özellik sürümü ve durum etiketleri dolu.
- [ ] Raftaki çalıştırma silinmiyor, gerekçesi etiket olarak duruyor.

## Daha fazlası

- [MLflow belgesi](https://mlflow.org/docs/latest/)
- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
