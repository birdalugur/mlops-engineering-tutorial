---
title: "Modül 04.5 — Etiketleme"
description: "Etiket kaynağını, işaretleyici uyuşmasını ve zayıf denetimi kalite kaydıyla birlikte tutar."
tags: [etiket, label-studio, uyusma]
level: temel
duration: "25 dk"
---

# Modül 04.5 — Etiketleme

!!! abstract "Bu bölümde"

    - Tek işaretleyicinin sessiz hatasının modeli nasıl eğittiğini görürsünüz.
    - Uyuşma oranı, altın küme ve zayıf denetim etiketinin farklı güven düzeylerini yazarsınız.
    - Düşük uyuşmalı satırı eğitime sokmadan önce ayırırsınız.

## Neden

Dolandırıcılık etiketinin bir kısmı tek bir analistin kararıdır. Analist vardiya sonunda şüpheli eşiğini gevşetir. Model bu gevşemeyi gerçekmiş gibi öğrenir. İkinci bir analistle karşılaştırma yoktur. Altın küme yoktur. Skor düşünce ekip modeli suçlar.

Etiket bir ölçümdür ve ölçümün hatası vardır. Hata, ikinci bir işaretleyici, bilinen bir altın küme veya kural tabanlı bir zayıf etiket ile görünür olur. Uyuşma düşükse satır eğitimden çıkar ya da ayrı bir dilim olarak kalır. Etiket sürümü, veri sürümünün parçasıdır.

## Kavram

Etiket kaynağı üçtür. İnsan kararı, işin doğal sonucu (iade, itiraz, satın alma) veya kuralın ürettiği zayıf etiket. Doğal sonuç çoğu zaman daha dürüsttür çünkü karar için ayrıca bir iş kurulmamıştır. İnsan kararı, doğal sonucun olmadığı yerde gerekir. Zayıf etiket, insanı ölçekler ve gürültüsünü ilan eder.

Uyuşma, aynı örneğe bakan iki kararın örtüşmesidir. Cohen tipi bir katsayı veya basit yüzde, eşikle birlikte yazılır. Eşik altı satır modele girmez. Altın küme, bilinen doğru cevapların küçük ve sabitlediği kümedir. Yeni işaretleyici ve yeni yönerge önce altın kümede ölçülür.

Yönerge, etiketin sözleşmesidir. Sınır örnekleri yönergede durur. Yönerge değişince etiket sürümü değişir. Eski yönergeyle basılmış satır, yeni yönergeyle karıştırılmaz. Aksi halde model, tanım değişimini dünya değişimi sanır.

Zayıf denetim, birden fazla gürültülü kuralın oyudur. Oy, insan etiketinin yerine geçmeden önce altın kümede kalibre edilir. Kalibrasyon yoksa zayıf etiket yalnız aday küme üretir. Eğitim, aday ile insan etiketini aynı sütunda birleştirmez.

```mermaid
stateDiagram-v2
  [*] --> Aday
  Aday --> CiftBaki: "insan etiketi"
  CiftBaki --> Kabul: "uyuşma eşiği"
  CiftBaki --> Inceleme: "uyuşmazlık"
  Inceleme --> Kabul: "yönergeye göre"
  Kabul --> [*]
```

**Nasıl okunur?** Aday satır çift bakıya gider. Uyuşma eşiğini geçen satır kabul edilir. Uyuşmayan satır incelemeye düşer ve yönergeye göre karara bağlanır. Kabul, eğitim kümesine giren tek haldir.

![Veri sızıntısı zaman çizelgesi](../assets/svg/s04-1-leakage.svg)

*Şekil. Etiket, karar anından sonra gelse bile eğitim satırına karar anındaki özelliklerle bağlanır.*


Etiket olgunlaşma süresi [veri akışı](../03-sistem-tasarimi/veri-akisi.md) tasarımında yazılır. Araç olarak Label Studio yönergeyi ve atamayı tutabilir. Sürüm pin'i [sürüm tablosundadır](../ek/surum-tablosu.md). Etiket kimliği, küme manifestosuna [versiyonlama](versiyonlama.md) ile girer.

## Uygulama

Uyuşma oranı eşiğin altındaysa satır reddedilir. Altın küme doğruluğu ayrıca raporlanır.

=== "Yerel"

    ```python
    def uyusma(a: list[str], b: list[str]) -> float:
        if len(a) != len(b) or not a:
            raise ValueError("hizali etiket gerekli")
        ayni = sum(x == y for x, y in zip(a, b))
        return ayni / len(a)


    def egitime_al(oran: float, esik: float = 0.8) -> bool:
        return oran >= esik
    ```

=== "Kayıt"

    ```yaml
    etiket:
      kaynak: cift-insan
      yonerge: yonerge@4
      uyusma_esik: 0.8
      altin_kume: altin@2
    ```

`cift-insan` iki işaretleyici ister. Oran 0,8 altındaysa satır `Inceleme` durumunda kalır. Yönerge numarası değişince eski kabul satırları yeni sürümle otomatik birleşmez.

!!! warning "Sık yapılan hata"

    Tek işaretleyicinin çıktısını doğrudan eğitim etiketi yapmak, vardiya sonu eşiğini modele öğretir.

    Zayıf etiket ile insan etiketini aynı sütunda ayırt etmeden birleştirmek, gürültü oranını gizler.

!!! tip "Bulutta yapmak"

    İşaretleme aracı yönetilen de olabilir. Kabul edilen satırın dışa aktarımı yine bir sürüm kimliği taşır. Kimlik yoksa buluttaki proje adı eğitim kümesinin kimliği sayılmaz. Altın küme, aracın dışında da bir dosya olarak durur.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Etiket kaynağı, yönerge sürümü ve uyuşma eşiği manifestoda.
- [ ] Eşik altı satır eğitim kümesine girmiyor.
- [ ] Yönerge değişince etiket sürümü de değişiyor.

## Daha fazlası

- [Label Studio kılavuzu](https://labelstud.io/guide/)
- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
