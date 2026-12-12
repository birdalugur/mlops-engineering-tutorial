---
title: "Modül 03.1 — Problem çerçeveleme"
description: "İş hedefini öğrenme hedefine çevirir ve kural tabanlı bir taban çizgisiyle gerekliliği sınar."
tags: [problem, baseline, cerceve]
level: temel
duration: "25 dk"
---

# Modül 03.1 — Problem çerçeveleme

!!! abstract "Bu bölümde"

    - Her kararın bir model istemediğini, taban çizgisinin bunu nasıl gösterdiğini görürsünüz.
    - İş hedefinden öğrenme hedefine ve birincil metriğe giden cümleleri yazarsınız.
    - Kural tabanlı taban çizgisini modelden önce ölçüp modeli ancak fark açılırsa seçersiniz.

## Neden

Destek ekibi, çağrı konusunu sınıflamak için bir model ister. İnceleme, konuların yüzde sekseni üç anahtar sözcükle ayrıldığını gösterir. Kalan yüzde yirmi gürültülüdür ve etiketler çelişkilidir. Model projesi altı hafta sürer, kural tablosu iki günde yayılır ve aynı birincil metriği tutar. Model, kalan dilim için ayrı bir iş olarak geri gelir.

Çerçeveleme, 'model kuralım' cümlesini erteler. Önce kararın sahibi, bedeli ve mevcut kural yazılır. Sonra öğrenme hedefi, ancak kuralın bırakığı artıkta değer varsa açılır. Taban çizgisi olmadan modelin getirisi hesaplanamaz.

## Kavram

İş hedefi, bir insanın veya bir sürecin iyileştirmek istediği sonuçtur. Öğrenme hedefi, o sonucun tahmin edilebilir parçasıdır. İkisi aynı cümle değildir. 'Müşteriyi tutmak' bir iş hedefidir. 'Önümüzdeki otuz günde aboneliği bitirme olasılığını sıralamak' bir öğrenme hedefidir. Birincisi karar ve teklif içerir, ikincisi bir skor içerir.

Her öğrenme hedefinin bir taban çizgisi vardır. Taban, bugün üretimde duran kural, sezgisel sıra veya sabit tahmindir. Model, tabanın üstüne çıkan farkla gerekçelenir. Fark, etiket gürültüsünün içindeyse model projesi açılmaz. Fark, pahalı hataların yoğun olduğu dilimdeyse model o dilime daraltılır.

Çerçeve, yanlış pozitif ve yanlış negatifin bedelini yazar. Dolandırıcılıkta kaçan işlem ile gereksiz red farklı maliyet taşır. Destek sınıflamasında yanlış kuyruk, müşteriyi yanlış ekibe götürür. Bedel yazılmadan metrik seçilmez. Metrik, bu bedelin yaklaşık temsilcisidir.

Çerçeve ayrıca öğrenmenin gereksiz olduğu yolu açık tutar. Kural, arama, sıralama anahtarı veya süreç değişikliği hedefi tutuyorsa sistem orada kalır. Model, artık problem için bir seçenektir. Bu seçenek, taban ölçülmeden ilan edilmez.

```mermaid
flowchart TD
  A["İş hedefi"] --> B["Bugünkü kural"]
  B --> C["Taban metriği"]
  C --> D{"Artık değer var mı"}
  D -->|evet| E["Öğrenme hedefi"]
  D -->|hayır| F["Kural yeterli"]
  E --> G["Birincil metrik"]
```

**Nasıl okunur?** Akış iş hedefinden bugünkü kurala ve taban metriğine iner. Artık değer varsa öğrenme hedefi ve birincil metrik açılır. Artık yoksa kuralın kendisi çözüm olarak kalır.

![Metrik hunisi](../assets/svg/s03-2-metrik-hunisi.svg)

*Şekil. İş sonucu, çevrimiçi metrik ve çevrimdışı metrik aynı hunide yukarıdan aşağı incelir.*


Metriklerin ayrımı [metrikler](metrikler.md) sayfasındadır. Kararın toplu mu çevrimiçi mi olacağı [mimari desenler](mimari-desenler.md) sayfasına kalır. Taban çizgisi, deney kaydındaki ilk çalıştırma olarak [deney takibi](../06-deney-takibi/degerlendirme.md) modülünde saklanır.

## Uygulama

Taban kural, üç sözcükle sınıf döner. Model ancak bu kuralın isabet oranını ilan edilen fark kadar aşarsa aday olur.

=== "Yerel"

    ```python
    KURAL = {
        "fatura": "odeme",
        "kargo": "teslimat",
        "sifre": "hesap",
    }


    def taban_sinif(metin: str) -> str:
        kucuk = metin.casefold()
        for anahtar, sinif in KURAL.items():
            if anahtar in kucuk:
                return sinif
        return "diger"


    def model_gerekli(taban: float, model: float, fark: float) -> bool:
        return model >= taban + fark
    ```

=== "Kayıt"

    ```yaml
    is_hedefi: destek cagrisini dogru kuyruga vermek
    ogrenme_hedefi: cagri metninden kuyruk sinifi
    taban: uc anahtar sozcuk
    birincil_metrik: makro_f1
    gerekli_fark: 0.03
    ```

`gerekli_fark` iş sahibiyle yazılır. Model bu farkın altındaysa aday rafa kalkar ve kural yayında kalır. Fark, tek bir dilimde yoğunlaşmışsa öğrenme hedefi o dilime yeniden yazılır.

!!! warning "Sık yapılan hata"

    Taban ölçmeden model projesini açmak, kuralın zaten tuttuğu işi aylarca yeniden inşa eder.

    İş hedefini doğrudan AUC cümlesine çevirmek, kararın bedelini ve sahibini dokümandan düşürür.

!!! tip "Bulutta yapmak"

    Çerçeve bulutta da aynı cümlelerle durur. Yönetilen bir eğitim hizmeti, taban skorunu ilk çalıştırma olarak kaydeder. Uzak hesap, çerçevenin gerekliliğini değiştirmez. Kural yeteryse hizmet açılmaz.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] İş hedefi ve öğrenme hedefi ayrı cümleler olarak yazıyor.
- [ ] Bugünkü kuralın metriği, modelden önce ölçülmüş durumda.
- [ ] Modelin açılması için gereken fark, iş sahibiyle sayı olarak duruyor.

## Daha fazlası

- [Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)
- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
