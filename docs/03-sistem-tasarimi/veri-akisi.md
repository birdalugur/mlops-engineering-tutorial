---
title: "Modül 03.6 — Veri akışı ve skew"
description: "Eğitim ile servis arasındaki özellik farkını, geri beslemeyi ve geç gelen etiketi tasarımda yazar."
tags: [skew, etiket, geri-besleme]
level: temel
duration: "30 dk"
---

# Modül 03.6 — Veri akışı ve skew

!!! abstract "Bu bölümde"

    - Eğitimde doğru görünen bir özelliğin serviste neden başka değer taşıdığını görürsünüz.
    - Training-serving skew, geri besleme döngüsü ve gecikmiş etiket kavramlarını ayırırsınız.
    - Her özellik için üretim anını ve etiketin geliş süresini dokümana yazarsınız.

## Neden

Dolandırıcılık modeli eğitimde 'son bir saatteki işlem sayısı' özelliğini kullanır. Servis, aynı adı taşıyan alanı gece hesaplanmış günlük sayıdan okur. Çevrimdışı F1 yüksektir, çevrimiçi kaçırma artar. İki hattın kodu ayrı ekiplerdedir ve adlar özdeştir. Fark, değerin üretildiği andadır. Buna training-serving skew denir: eğitim ile servisin gördüğü özelliğin ayrışması.

İkinci kopukluk etikettedir. Sahtekarlık etiketi bazen haftalar sonra gelir. Ertesi günün verisiyle eğitilen model, henüz etiketlenmemiş sahte işlemleri meşru sayar. Üçüncü kopukluk geri beslemedir: model bir ürünü gizler, o ürünün tıklanmama nedeni modelin kendisidir. Tasarım bu üç kopukluğu veri akışının üstüne çizer.

## Kavram

Özellik, bir karar anına aittir. Eğitim satırı, o anda bilinebilecek değerleri taşır. Servis, aynı anda aynı tanımla aynı değeri okur. Tanım aynı, zaman farklıysa isim özdeşliği yanıltır. Akış diyagramı, her özelliğin hangi olaydan, hangi pencereden, hangi gecikmeyle üretildiğini gösterir.

Etiket gecikmesi, öğrenme hedefinin saatinin kaymasıdır. Etiket hemen geliyorsa ertesi günün işi dürüsttür. Etiket geç geliyorsa eğitim kümesi, yalnız olgunlaşmış etiketleri alır veya bekleme süresi açıkça yazılır. Olgunlaşmamış satırı negatif saymak, modeli seyrek olayı görmemeye iter.

Geri besleme, modelin gelecekteki veriyi değiştirmesidir. Öneri gizler, tıklama düşer, model gizlemeyi doğru sanır. Keşif payı, küçük bir trafiğin model dışı bir sırayla gösterilmesidir. Bu pay, döngünün kendini doğrulamasını yavaşlatır. Payın oranı tasarımda yazılır.

Üç kopukluk da izlenecek bir sinyal ister. Özellik dağılımının eğitim ile istek arasında ayrışması, etiket varış süresinin histogramı ve keşif payının oranı dokümana girer. Sinyal yoksa skew, yayın sonrası anlık bir sürpriz olarak kalır. Ayrıntılı birleştirme kuralı Feature Store modülündedir; burada akışın kendisi çizilir.

```mermaid
sequenceDiagram
  participant Olay as "Olay"
  participant Egitim as "Eğitim kümesi"
  participant Servis as "Skor servisi"
  participant Etiket as "Etiket"
  Olay->>Egitim: "karar anındaki özellik"
  Olay->>Servis: "aynı tanımdaki özellik"
  Servis-->>Olay: "karar"
  Etiket-->>Egitim: "olgunlaşınca"
```

**Nasıl okunur?** Olay hem eğitim kümesine hem servise aynı tanımla gider. Servis kararı olaya geri yazar. Etiket, olgunlaşınca eğitim kümesine düşer; karar anından önce gelen bir etiket bu çizimde yoktur.

![Gecikme bütçesi](../assets/svg/s03-1-gecikme-butcesi.svg)

*Şekil. Özellik okuma payı, servisin eğitimle aynı tanımı ne kadar sürede getireceğini de sınırlar.*


Zamanda doğru birleştirmenin uygulaması [point-in-time](../05-feature-store/point-in-time.md) sayfasındadır. Bölmenin sızıntıyı nasıl kilitlediği [veri bölme](../04-veri/bolme.md) konusudur. Keşif payı, çevrimiçi metriğin [metrikler](metrikler.md) hunisinde ayrı bir dilimdir.

## Uygulama

Özellik sözleşmesi, pencereyi ve karar anını zorunlu kılar. Etiket, olgunlaşma süresinden önce eğitime alınmaz.

=== "Yerel"

    ```python
    from datetime import datetime, timedelta


    def egitime_hazir(etiket_zamani: datetime | None, karar: datetime, olgun_gun: int) -> bool:
        if etiket_zamani is None:
            return False
        return etiket_zamani <= karar + timedelta(days=olgun_gun)
    ```

=== "Kayıt"

    ```yaml
    ozellikler:
      - ad: islem_sayisi_1s
        pencere: 1h
        an: karar
        kaynak: olay-akisi
    etiket:
      ad: sahte
      olgun_gun: 14
    kesif_payi: 0.02
    ```

`egitime_hazir` yanlışsa satır eğitim kümesine yazılmaz. Servis, `islem_sayisi_1s` için gece üretilmiş günlük toplamı okumaz. Keşif payı, model dışı sıraya ayrılan trafik oranıdır.

!!! warning "Sık yapılan hata"

    Aynı özellik adını eğitimde saatlik, serviste günlük hesaplamak, çevrimdışı skoru yüksek bırakıp çevrimiçi kararı bozar.

    Henüz etiketi gelmemiş satırı negatif saymak, seyrek olayı modelden siler.

!!! tip "Bulutta yapmak"

    Olay yolu yönetilen bir günlük veya kuyruk olabilir. Sözleşme değişmez: karar anındaki değer hem eğitim dışa aktarımında hem servis okumasında aynı tanımdır. Etiket olgunlaşma süresi, uzak işin takviminde de aynı sayıdır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Her özelliğin penceresi ve karar anı kayıtta yazıyor.
- [ ] Etiket olgunlaşma süresinden genç satır eğitime girmiyor.
- [ ] Geri besleme için bir keşif payı sayı olarak duruyor.

## Daha fazlası

- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
- [Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)
