---
title: "Modül 13.7 — Üretimde test"
description: "Gölge, kanarya, A/B ve iç içe yerleştirmeyi istatistiksel güç ve örneklemle okursunuz."
tags: [canary, deney, orneklem]
level: ileri
duration: 25 dk
---

# Modül 13.7 — Üretimde test

!!! abstract "Bu bölümde"

- Gölge, kanarya, A/B ve iç içe yerleştirmeyi sırayla okursunuz.
- İstatistiksel gücün örneklemi nasıl belirlediğini görürsünüz.
- Örneklem dolmadan karar yazılmadığını kapıya alırsınız.

## Neden

Ekip adayı sabah küçük bir dilime açar, öğlen tek bir yükseliş görünce tüm trafiğe geçirir. Örneklem, önceden yazılan sayının çok altındadır. Ertesi gün kısa metin dilimi geriler ve geri alma başlar. Erken karar, gürültüyü etki sanmıştır. Üretim deneyi, süre ve örneklem yazılmadan kazanan ilan etmez.

Canary (kanarya yayını, yeni sürümün önce küçük bir trafik dilimine açılması) bu disiplinin orta adımıdır. Shadow (gölge trafik, isteğin kopyasının adaya gitmesi ve kullanıcının şampiyonun yanıtını görmesi) ondan önce skor uyumunu ölçer. A/B (aynı dönemde iki sürümün rastgele ayrılmış kitlelerde karşılaştırılması) iş metriğini okur. Interleaving (iç içe yerleştirme, iki sıralamanın öğelerini aynı listede karıştırıp tercihi toplamaktır) kuyruk sırasını karşılaştırır. Dördü de fiyat konuşmaz. Konuştukları şey ölçümün ne zaman karar olacağıdır.

## Kavram

Gölge, kullanıcı davranışını ölçmez. Kullanıcı adayı görmez. Gölge, skor uyumunu, hata oranını ve adayın gecikmesini ölçer. Uyum bozulursa aday kanaryaya çıkmaz. Kanarya, küçük bir dilimde gerçek yanıtı gösterir. Durdurma koşulu önceden yazılır: hata, gecikme bütçesi veya zayıf dilim. Koşul tetiklenince trafik şampiyona döner. Dilim büyütmek, koşul yeşil kaldıkça ve örneklem arttıkça yapılır.

A/B, önceden yazılmış iş metriğini iki kitlede karşılaştırır. İstatistiksel güç, seçilen etki büyüklüğünü doğru yakalama olasılığıdır. Etki büyüklüğü, varyans ve anlamlılık düzeyi örneklem sayısını belirler. Sayı, deney tasarımından gelir. Bu sayfa evrensel bir örneklem ilan etmez. Sentetik eğri, küçük bir bağıl farkın ancak örneklem büyüyünce ayrıldığını hatırlatır. Ara bakış, durma kuralı yazılmadan yapılırsa yanlış pozitif oranı şişer. Karar, gözlem sayısı minimuma gelince yazılır.

İç içe yerleştirme, destek kuyruğunun sırası gibi listelerde işe yarar. İki sıralayıcının öğeleri aynı listede karışır. Temsilcinin açtığı kayıt, o kaydı yukarı taşıyan sıralayıcıya yazılır. Aynı listede iki sistem iz bıraktığı için küçük sıra farkları daha erken görünür. A/B ise kullanıcının veya temsilcinin tüm deneyimini bir sürüme ayırır. İkisi ayrı sorudur. Sıra kalitesi iç içe yerleştirmeyle, çözüm süresi gibi sonuçlar A/B ile okunur.

Drift (dağılımın referans pencereden uzaklaşması) deney raporunun yanında duran ayrı bir sinyaldir. Deney sürerken veri kayabilir. Rapor, deney metriğinin yanında dilim dağılımını da tutar. Kayma büyürse karar ertelenir ve örneklem yeniden konuşulur. Erteleme, kaybı gizlemez. Erteleme, kıyasın bozulduğunu yazar.

SLO (hizmet seviyesi hedefi) kanaryanın durdurma koşuluna girer. Gecikme bütçesi aşılırsa deney, istatistiksel güç dolmasa da durur. Güç, iş metriğinin kararı içindir. Bütçe, kullanıcının bekleyişini korur. İkisi aynı eşikte eritilmez.

```mermaid
flowchart TD
  A["Aday"] --> B["Gölge trafik"]
  B --> C["Kanarya dilimi"]
  C --> D["A/B veya iç içe"]
  D --> E["Güç ve örneklem"]
  E --> F["Karar"]
```

Nasıl okunur? Aday önce gölgede uyumu, sonra kanaryada küçük dilimi gösterir. Karar kutusu, örneklem ve güç dolmadan yeşil sayılmaz.

![Küçük etki için örneklem ve güç eğrisi](../assets/svg/s13-3-ab-guc.svg)

*Şekil. Sentetik eğri, küçük bağıl farkta gücün örneklemle birlikte arttığını gösterir.*

## Uygulama

Yerel fonksiyon, gözlem minimuma gelmeden karar döndürmez. Minimum, ekibin önceden hesapladığı sayıdır. Kubernetes kaydı kanarya dilimini ve durdurma eşiğini taşır. Bulut kaydı dört deney türünü ve güç kuralını listeler. Fiyat alanı yoktur.

=== "Yerel"

    ```python
    def deney_karari(gozlem: int, minimum: int, anlamli: bool, fark: float) -> str:
        if gozlem < minimum:
            return "bekle"
        if anlamli and fark > 0:
            return "adayi_genislet"
        return "sampiyon_kalir"


    if __name__ == "__main__":
        assert deney_karari(100, 1000, True, 0.02) == "bekle"
        assert deney_karari(1000, 1000, True, 0.02) == "adayi_genislet"
        assert deney_karari(1000, 1000, False, 0.02) == "sampiyon_kalir"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: kanarya-kurali
      namespace: ml-prod
    data:
      dilim: "kucuk"
      durdur: "hata veya gecikme butcesi veya zayif dilim"
      karar: "orneklem dolunca"
    ```

=== "Bulut"

    ```yaml
    uretim_deneyi:
      sira: [golge, kanarya, ab, icleme]
      guc: etki_varyans_anlamlilik
      ara_bakis: yazili_durma_kurali
      fiyat: yok
    ```


!!! warning "Sık yapılan hata"

- Örneklem dolmadan yükselişi kazanan ilan etmek. Erken bakış gürültüyü etki sanır.
- Gölge uyumunu kullanıcı davranışının kanıtı saymak. Kullanıcı gölgede adayı görmez.

!!! tip "Bulutta yapmak"

Deney kaydını yönetilen yapılandırmada tutun. Minimum örneklem, metrik adı ve durdurma koşulu depoda dursun. Konsoldan dilim büyütmek ancak kayıt yeşilse yapılsın. Fiyat veya indirim alanını bu kapıya eklemeyin. Karar cümlesi, gözlem sayısı ve farkla birlikte saklansın.

## Kontrol

- [ ] Gölge, kanarya ve A/B için ayrı bir ölçüm cümlesi yazdım.
- [ ] Minimum örneklem dolmadan karar dönmediğini test ettim.
- [ ] Kanaryanın durdurma koşuluna gecikme bütçesini ekledim.

## Daha fazlası

- [SRE canarying releases](https://sre.google/workbook/canarying-releases/)
- [SciPy istatistik belgesi](https://docs.scipy.org/doc/scipy/reference/stats.html)
- [Golden dataset](golden-set.md)
- [Performans testleri](performans-testleri.md)
