---
title: "Modül 06.8 — Açıklanabilirlik"
description: "SHAP katkısını ve kalibrasyon bandını üretim kararının yanına, skorun yerine koymadan kaydeder."
tags: [shap, kalibrasyon, aciklama]
level: orta
duration: "25 dk"
---

# Modül 06.8 — Açıklanabilirlik

!!! abstract "Bu bölümde"

    - Yüksek bir olasılığın neden kararı tek başına taşımadığını görürsünüz.
    - Ağaç modeli için katkı özetini ve kalibrasyon sapmasını artefakt olarak yazarsınız.
    - Açıklamayı, ilan edilen dilimde sapma varsa adayı durduran bir kapıya bağlarsınız.

## Neden

Model bir işlemi 0,93 olasılıkla riskli der. İnceleme, katkının neredeyse tamamının posta kodundan geldiğini gösterir. O kod, eğitimde seyrek ve etiket gürültüsü yüksektir. Olasılık yüksektir, gerekçe kırılgandır. Kalibrasyon eğrisi de üst uçta şişkindir: 0,9 diyen skorlar yüzde doksan gerçekleşmez.

Açıklanabilirlik, skoru değiştirmeyen bir kayıt değildir. Katkı özeti, hangi özelliğin kararı taşıdığını söyler. Kalibrasyon, olasılığın sıklıkla uyuşup uyuşmadığını söyler. İkisi de artefakttır ve ilan edilen bir sapma kapıyı kapatabilir. İkisi de modelin iş metriğinin yerine geçmez.

## Kavram

SHAP değeri, bir özelliğin o tahminde taban çıktıdan sapmaya katkısıdır. Ağaç modellerinde TreeExplainer bu değeri hesaplar. Ortalama mutlak katkı, hangi adın genel olarak baskın olduğunu gösterir. Tek bir örneğin katkısı, o kararın inceleme notudur. İkisi de çalıştırmaya yazılır.

Katkı, nedensellik iddiası değildir. Posta kodu baskınsa, kodun kendisi değil, onunla birlikte giden etiket veya sızıntı sorgulanır. Açıklama, veri turuna soru taşır. Soru, [veri-merkezli](../04-veri/veri-merkezli-ai.md) döngünün dilim adı olabilir.

Kalibrasyon, olasılık dilimleri ile gerçekleşen sıklığı karşılaştırır. Dilim yüzde seksen diyorsa, o dilimdeki olaylar yüzde seksen civarında gerçekleşmelidir. Sapma, eşiği kaydırır. Eşik kayması, dolandırıcılıkta gereksiz reddi veya kaçırmayı büyütür. Bu yüzden kalibrasyon koruma metriğinin akrabasıdır.

Üretimde her istek için ağır bir açıklama hesaplamak, gecikme bütçesini yer. Kayıt, bir örneklem ve bir özet üzerinden yapılır. İstek yolunda açıklama gerekiyorsa pay, SLO bütçesinde ayrı bir satırdır. Pay yoksa açıklama çevrimdışı artefakt olarak kalır.

```mermaid
flowchart LR
  A["Tahmin"] --> B["Katkı özeti"]
  A --> C["Kalibrasyon"]
  B --> D["İnceleme notu"]
  C --> E["Eşik kararı"]
  D --> F["Aday kapısı"]
  E --> F
```

**Nasıl okunur?** Tahmin hem katkı özetine hem kalibrasyon eğrisine gider. Özet inceleme notu, eğri eşik kararı olur. İkisi de aday kapısına çıkar. Kapı, iş metriğinin yerine bu okları koymaz.

![Paralel koordinat karşılaştırması](../assets/svg/s06-1-paralel-koordinat.svg)

*Şekil. Katkı ve kalibrasyon, deneme eksenlerinin yanında duran ek ölçülerdir.*


Gecikme payı [SLO](../03-sistem-tasarimi/gecikme-slo.md) bütçesine yazılır. SHAP belgesi resmi kaynaktır. Kalibrasyon sapması, [değerlendirme](degerlendirme.md) sayfasındaki dilim kapısıyla aynı çalıştırmada durur.

## Uygulama

Özet, mutlak katkısı en büyük adları sıralar. Kalibrasyon, ilan edilen bant dışındaysa kapıyı kapatır.

=== "Yerel"

    ```python
    def katki_ozeti(adlar: list[str], degerler: list[float], ilk: int = 5) -> list[tuple[str, float]]:
        if len(adlar) != len(degerler) or ilk < 1:
            raise ValueError("katki")
        cift = sorted(zip(adlar, degerler), key=lambda c: abs(c[1]), reverse=True)
        return cift[:ilk]


    def kalibrasyon_uygun(tahmin_oran: float, gercek_oran: float, tolerans: float) -> bool:
        return abs(tahmin_oran - gercek_oran) <= tolerans
    ```

=== "Kayıt"

    ```yaml
    aciklama:
      yontem: shap-tree
      orneklem: 200
      tolerans: 0.05
      istek_yolunda: false
    ```

TreeExplainer çıktısındaki ortalama mutlak değerler `katki_ozeti` işlevine girer. Tolerans 0,05 ise yüzde seksenlik dilim yüzde yetmişin altına düştüğünde `kalibrasyon_uygun` yanlış olur ve aday etiketi yazılmaz. İstek yolunda açıklama kapalıdır, çünkü bütçede pay yoktur.

!!! warning "Sık yapılan hata"

    En yüksek olasılığı gerekçe sanmak, katkının tek bir gürültülü özelliğe yığıldığını gizler.

    Her istekte açıklama hesaplayıp bunu SLO payına yazmamak, p99 tavanını sessizce aşar.

!!! tip "Bulutta yapmak"

    Açıklama işi, eğitim işinin yanında ayrı bir adım olabilir. Artefakt, model kimliğiyle aynı nesne ön ekine yazılır. Yönetilen bir açıklama hizmeti kullanılıyorsa örneklem ve tolerans aynı kayıttan okunur.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Çalıştırmada ilk beş katkı adı ve kalibrasyon sapması artefakt olarak duruyor.
- [ ] Sapma toleransı aşıldığında aday etiketi yazılmıyor.
- [ ] İstek yolunda açıklama varsa gecikme payı SLO bütçesinde ayrı satır.

## Daha fazlası

- [SHAP belgesi](https://shap.readthedocs.io/)
- [scikit-learn kalibrasyon](https://scikit-learn.org/stable/modules/calibration.html)
