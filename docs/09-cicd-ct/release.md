---
title: "Modül 09.7 — Sürümleme"
description: "Kod SemVer'i, model sürümü ve veri sürümünü tek etikette eritmeden yayınlar."
tags: ["semver", "surum", "yayin"]
level: orta
duration: "25 dk"
---

# Modül 09.7 — Sürümleme

!!! abstract "Bu bölümde"

    - Tek bir sürüm etiketinin üç değişikliği gizlediği bir yayını görürsünüz.
    - Kod, model ve veri numaralarının ayrı arttığı kuralı yazarsınız.
    - Yayın dalının manifest commit'iyle nasıl kapandığını okursunuz.

## Neden

Servis `1.4.0` etiketindedir. Etiket hem API'nin geriye uyumlu bir davranışını, hem yeni bir modeli, hem de veri bölümünü anlatmak için kullanılmıştır. Geri alma `1.3.0` a döner. API eski davranır, model de eski veriye döner, oysa yalnızca model kötüydü. Üç numara tek etikette olduğu için seçmeli geri alma yoktur.

Yayın, üç kimliği bir notta yan yana yazmaktır. Kod SemVer (anlamlı sürüm: majör, minör, yama) servis sözleşmesine bakar. Model numarası registry sürümüdür. Veri kimliği bölümün özetidir. İmaj etiketi kodu anlatır. İmajın içindeki veya yanındaki model, alias ile anlatılır. İkisini aynı dizeye gömmek, birini geri alırken diğerini de sürükler.

## Kavram

SemVer üç parçadır. Yama, düzeltmedir ve sözleşmeyi bozmaz. Minör, geriye uyumlu bir alan ekler. Majör, isteğin veya cevabın kırıldığı gündür. Modelin yeniden eğitilmesi majör API sürümü değildir. Model, registry'de artan bir numaradır ve `champion` alias'ı o numarayı gösterir. Veri, bölüm tarihi veya içerik özetidir ve model sürümünün metadatasına yazılır. Yayın notu üç satırdır: kod `1.4.2`, model `18`, veri `2026-12-11` özeti.

Dal modeli bu üçlüye hizmet eder. Kısa ömürlü özellik dalı pull request ile ana dala birleşir. Ana dal stage'i günceller. Prod, environment onayıyla aynı ana dalın bir manifest commit'idir. Uzun ömürlü bir `release` dalı ancak majör API kırılımında açılır. Model eğitimi için ayrı bir uzun dal açılmaz. Eğitim, ana dalın CT işidir.

Git grafı kodun tarihidir. Model numarası git etiketine birebir yapışmak zorunda değildir. Yapışırsa her eğitim bir kod etiketi tüketir ve SemVer anlamını yitirir. Etiket, kod yayını içindir. Model alias'ı, model yayını içindir. İkisi manifestte aynı commit'te buluşur ama aynı sayı değildir. Geri alma, hangi sayının kötü olduğuna göre ya manifesti ya da alias'ı çevirir.

```mermaid
gitGraph
  commit id: "kod-yama"
  branch "egitim"
  commit id: "model-no"
  checkout main
  merge "egitim" id: "manifest"
```

Nasıl okunur? Ana dal kod yamasını taşır. Eğitim dalı model numarasını commitler. Birleşme, manifest commit'idir ve iki kimliği aynı anda kümenin isteyeceği hale yazar.

![Yayın manifestinin git üzerinden kümeye inmesi](../assets/svg/s09-3-gitops-vs-push.svg)

*Şekil. Yayın, kümede üretilen bir etiket değil, git'te birleşen manifesttir.*

## Uygulama

Fonksiyon üç kimliği ayrı alanlarda tutar. Tek dizeye birleştirip imaj etiketi yapmaz. Boş alan reddedilir.

```python
def yayin_notu(kod: str, model: str, veri: str) -> dict:
    if not kod or not model or not veri:
        raise ValueError("uc kimlik de zorunlu")
    return {"kod": kod, "model": model, "veri": veri}
```

Dolu çağrı üç anahtarlı sözlük döner. Bu sözlük manifest commit mesajına ve registry metadata'sına yazılır. İmaj etiketi yalnızca `kod` alanını taşır. Model alanı alias çözümünün numarasıdır. Veri alanı bölüm özetidir. Biri boşsa fonksiyon yayın açmaz.

!!! warning "Sık yapılan hata"

    - Her eğitimi kod SemVer yaması yapmak. Model numarası registry'de artar. SemVer yalnızca servis sözleşmesi değişince artar.
    - Geri almada üç kimliği birden eski etikete çekmek. Kötü olan modelse alias döner, kod etiketi yerinde kalır.

!!! tip "Bulutta yapmak"

    Bulutun dağıtım kaydı bu üç alanı etiket olarak taşıyabilir. Taşıyamıyorsa manifest commit'i kaynak olarak kalır, bulut ekranı ayna olur. Ayna ile git farklı sayı gösteriyorsa git esas alınır ve ayna yeniden senkron edilir.

## Kontrol

- [ ] Yayın notunda kod, model ve veri kimlikleri ayrı satırlardır.
- [ ] İmaj etiketi model numarasını içermez, model alias ile çözülür.
- [ ] Prod manifest commit'i bu üç kimliği mesajında veya değer dosyasında taşır.

## Daha fazlası

- [Semantic Versioning](https://semver.org/lang/tr/)
- [Git etiketleri](https://git-scm.com/book/tr/v2/Git-Temelleri-Etiketleme)
