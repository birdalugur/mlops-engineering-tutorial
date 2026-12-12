---
title: "Modül 06.7 — Değerlendirme disiplini"
description: "Taban çizgisi, ablasyon, önceden ilan edilen fark ve dilim metriğini aynı çalıştırmaya yazar."
tags: [degerlendirme, baseline, dilim]
level: orta
duration: "30 dk"
---

# Modül 06.7 — Değerlendirme disiplini

!!! abstract "Bu bölümde"

    - Tek bir F1 artısının neden karar için yetmediğini görürsünüz.
    - Taban, ablasyon ve dilim skorunu ayrı metrik adlarıyla kaydedersiniz.
    - İlan edilen farkın altındaki iyileşmeyi aday olmaktan çıkarırsınız.

## Neden

Yeni model F1 değerini 0,812'den 0,814'e taşır. Toplantı bunu iyileşme sayar. Dilim raporuna bakılınca artış tek bir yoğun ülkeden gelir, seyrek üründe skor düşer. Taban kural zaten 0,809'dadır. Üç binde birlik fark, ilan edilmiş bir eşik değildir. Model yine de aday olur.

Değerlendirme disiplini, sayıyı kayda bağlamadan önce soruyu sabitler. Taban nedir. Hangi parça kapatılınca skor ne olur. Hangi dilim korunacaktır. Kaç puanlık fark karar değiştirir. Cevaplar çalıştırmanın metrik adlarıdır. Cevapsız bir ondalık, liderlik tablosunda süstür.

## Kavram

Taban çizgisi, bugünkü kural veya bir önceki modeldir ve aynı kesimde ölçülür. Taban da bir çalıştırmadır. Yeni deneme, tabanın run kimliğini parametre olarak taşır. Taban yazılmadan fark hesaplanmaz.

Ablasyon, bir özelliği veya bir parçayı kapatıp aynı kesimde yeniden ölçmektir. Kapama da ayrı bir çalıştırmadır ve adı hangi parçanın kapandığını söyler. Skor değişmiyorsa parça, karmaşıklığına göre adaylıktan çıkar. Ablasyon, 'her şey biraz katkı verdi' cümlesinin yerine geçer.

İlan edilen fark, iş sahibiyle yazılmış en küçük anlamlı iyileşmedir. Arama sırasında görülen gürültü, bu farkın altında kalıyorsa aday yoktur. İstatistiksel bir test kullanılacaksa testin adı, kesimi ve eşiği önceden yazılır. Test, sonucu gördükten sonra seçilmez.

Dilim metriği, ortalamanın altında kalan grubun skorudur. Ülke, kanal veya tutar bandı önceden ilan edilir. Ortalama yükselip ilan edilen dilim düşüyorsa aday koruma metriğine takılır. Dilim, deneyin sürprizi değil, kaydın alanı olur.

```mermaid
flowchart TD
  A["Taban çalıştırması"] --> B["Yeni çalıştırma"]
  B --> C["Ablasyon"]
  B --> D["Dilim metrikleri"]
  C --> E{"İlan edilen fark"}
  D --> E
  E -->|yeter| F["Aday"]
  E -->|yetersiz| G["Rafa kalkar"]
```

**Nasıl okunur?** Yeni çalıştırma, tabanın kimliğini taşır. Ablasyon ve dilim metrikleri aynı kapıya girer. İlan edilen fark yoksa aday rafa kalkar.

![Tekrarlanabilirlik posteri](../assets/svg/s06-3-tekrarlanabilirlik.svg)

*Şekil. Değerlendirme, aynı commit ve aynı kesim üzerinde taban ile adayı karşılaştırır.*


Fark eşiği [problem çerçeveleme](../03-sistem-tasarimi/problem-cerceveleme.md) sayfasında iş sahibiyle yazılır. Koruma metriği [metrikler](../03-sistem-tasarimi/metrikler.md) hunisindedir. Kesim [bölme](../04-veri/bolme.md) kaydından gelir.

## Uygulama

Kapı, taban kimliği yoksa veya dilim düşmüşse aday üretmez. Fark, çağıranın ilan ettiği sayıdır.

=== "Yerel"

    ```python
    def aday_mi(
        yeni: float,
        taban: float,
        dilim_yeni: float,
        dilim_taban: float,
        en_az_fark: float,
    ) -> bool:
        if en_az_fark <= 0:
            raise ValueError("fark ilan edilmedi")
        ortalama_yeter = yeni >= taban + en_az_fark
        dilim_korundu = dilim_yeni >= dilim_taban
        return ortalama_yeter and dilim_korundu
    ```

=== "Kayıt"

    ```yaml
    degerlendirme:
      taban_run: ""
      en_az_fark: 0.01
      dilimler:
        - TR-elektronik
      ablasyon:
        - tutar_ort
    ```

`taban_run` boş dize olarak bırakılmaz, gerçek çalıştırma kimliği yazılır. Ablasyon listesindeki her parça ayrı bir run açar. `aday_mi` yanlışsa LoggedModel aday etiketini almaz.

!!! warning "Sık yapılan hata"

    Tabanı ölçmeden yeni skorun mutlak değerine bakmak, kuralın zaten yakaladığı işi modele yazar.

    Dilim seçimini skorları gördükten sonra yapmak, düşen grubu rapordan çıkarır.

!!! tip "Bulutta yapmak"

    Uzak bir değerlendirme işi aynı kesim kimliği ve aynı `en_az_fark` ile koşar. İş, taban run kimliğini parametre almadan başlamaz. Pano, dilim metriğini ortalama ile aynı çalıştırmada gösterir.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Yeni çalıştırma taban run kimliğini parametre olarak taşıyor.
- [ ] En az bir ablasyon ve bir dilim metriği yazılmış.
- [ ] İlan edilen farkın altındaki artış aday olmuyor.

## Daha fazlası

- [MLflow belgesi](https://mlflow.org/docs/latest/)
- [scikit-learn tuzaklar](https://scikit-learn.org/stable/common_pitfalls.html)
