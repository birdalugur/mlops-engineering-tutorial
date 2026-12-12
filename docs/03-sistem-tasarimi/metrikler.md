---
title: "Modül 03.3 — Metrikler"
description: "Çevrimdışı skoru, çevrimiçi iş metriğini ve koruma metriğini aynı hunide ayırır."
tags: [metrik, auc, guardrail]
level: temel
duration: "30 dk"
---

# Modül 03.3 — Metrikler

!!! abstract "Bu bölümde"

    - AUC artarken iş metriğinin düştüğü bir yayını huninin üstünden okursunuz.
    - Çevrimdışı, çevrimiçi, koruma ve maliyet metriklerinin görevlerini ayırırsınız.
    - Birincil metrik ile koruma metriğini aynı kapıya yazarsınız.

## Neden

Sıralama modeli AUC değerini yükseltir. Çevrimiçi deneyde tıklama artar, kâr düşer. Model, marjı düşük ürünleri daha çok göstermektedir. Ekip AUC'yi birincil metrik yaptığı için kapı yeşil yanmıştır. Kâr ve şikayet oranı kapının dışında, sonradan bakılan grafiklerdir.

Metrik hiyerarşisi bu kapıyı düzeltir. İş sonucu en üsttedir. Çevrimiçi metrik onun yakın temsilcisidir. Çevrimdışı metrik, çevrimiçi deneye aday seçer. Koruma metriği, birincil iyileşirken bozulmaması gereken sınırdır. Maliyet metriği, iyileşmenin sunucu faturasını nasıl değiştirdiğini yazar. Hepsi aynı hunide, aynı dokümanda durur.

## Kavram

Çevrimdışı metrik, etiketli bir küme üzerinde hesaplanır. Sınıflandırmada AUC, F1 veya log kaybı; regresyonda hata karesi bu ailedendir. Bu sayılar hızlıdır ve deneyi ucuzlatır. Onlar iş sonucunun kendisi değildir. Etiket, iş sonucunun gecikmiş ve gürültülü bir izidir.

Çevrimiçi metrik, gerçek kararda ölçülür. Tıklama, dönüşüm, onay oranı, kaçan dolandırıcılık tutarı bu ailedendir. Çevrimiçi metrik pahalıdır çünkü kullanıcı veya işlem gerekir. Bu yüzden her ağırlık değişikliği çevrimiçi denenmez. Çevrimdışı kapı, adayı seçer. Çevrimiçi kapı, adayı işe bağlar.

Koruma metriği, birincil metrik iyileşirken korunacak sınırdır. Gecikme, şikayet, adil olmayan hata farkı, iade oranı koruma olabilir. Kapı, birincil metrik yükselsin ve koruma metriği ilan edilen bantta kalsın diye yazılır. Bant dışındaki iyileşme yayınlanmaz.

Maliyet metriği, kararın hesap bedelidir. İstek başına hızlandırıcı süresi, gece işinin satır başı süresi, depolanan skorun hacmi bu ailedendir. Bedel, iş getirisiyle aynı tabloda durur. Getiri küçük, bedel büyükse daha basit bir model veya toplu desen seçilir. Seçim [maliyet](maliyet.md) sayfasında gerekçelenir.

```mermaid
flowchart TD
  A["İş sonucu"] --> B["Çevrimiçi metrik"]
  B --> C["Çevrimdışı metrik"]
  B --> D["Koruma metriği"]
  A --> E["Maliyet metriği"]
```

**Nasıl okunur?** İş sonucu huninin ağzıdır. Çevrimiçi metrik ona en yakın ölçümdür. Çevrimdışı metrik aday seçer, koruma metriği sınırı tutar, maliyet metriği aynı sonucu üretmenin bedelini yazar.

![Metrik hunisi](../assets/svg/s03-2-metrik-hunisi.svg)

*Şekil. Çevrimdışı skor huninin altındadır; yayın kararı iş sonucu ve koruma metriğiyle kapanır.*


Koruma metriği gecikmeyi de içeriyorsa sayı [SLO](gecikme-slo.md) bütçesinden gelir. Çevrimdışı skorun kayda geçmesi [değerlendirme disiplini](../06-deney-takibi/degerlendirme.md) sayfasındadır. Dilim bazlı bozulma, tek bir ortalama sayının altında gizlenebilir; dilim, hunide ayrı satırdır.

## Uygulama

Kapı, birincil metrik yükselmeden ve koruma bozulmadan adayı geçirmez.

=== "Yerel"

    ```python
    def aday_gecti(
        yeni_birincil: float,
        taban_birincil: float,
        yeni_koruma: float,
        koruma_tavan: float,
    ) -> bool:
        iyilesme = yeni_birincil > taban_birincil
        koruma_tamam = yeni_koruma <= koruma_tavan
        return iyilesme and koruma_tamam
    ```

=== "Kayıt"

    ```yaml
    birincil: donusum_orani
    cevrimdisi: auc
    koruma:
      - ad: p99_ms
        tavan: 120
      - ad: sikayet_orani
        tavan: 0.01
    maliyet:
      ad: istek_basina_ms_cpu
      tavan: 15
    ```

`aday_gecti` yalnız iki sayıyı karşılaştırır. Üretim kapısı, kayıttaki her koruma satırını aynı işlevin bir çağrısı yapar. AUC yükselse bile şikayet tavanı aşılmışsa aday düşer.

!!! warning "Sık yapılan hata"

    AUC'yi birincil iş metriği ilan etmek, tıklama ile kârın ayrıştığı yayını yeşile boyar.

    Koruma metriğini panoya koyup kapının dışında bırakmak, ihlali yayın gününden sonraya taşır.

!!! tip "Bulutta yapmak"

    Çevrimiçi metrik, deney platformunun veya ürün analitiğinin ölçüsüdür. Çevrimdışı metrik, eğitim kaydındadır. İkisi aynı model sürüm kimliğiyle eşlenir. Bulut panosu huniyi tek başına kurmaz; eşleme dokümanda yazılır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Birincil çevrimiçi metrik, çevrimdışı metrikten ayrı adlandırılmış.
- [ ] En az bir koruma metriğinin sayısal tavanı kapıya bağlı.
- [ ] Maliyet metriği aynı kayıtta ve tavanı yazıyor.

## Daha fazlası

- [Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)
- [SLO kitabı](https://sre.google/sre-book/service-level-objectives/)
