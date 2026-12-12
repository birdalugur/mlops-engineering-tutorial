---
title: "Modül 09 — Kontrol listesi"
description: "Pull request testini, duman eğitimi ve stage'e kendiliğinden dağıtımı kanıtla kapatır."
tags: ["kontrol", "cicd", "gitops"]
level: orta
duration: "15 dk"
---

# Modül 09 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Bitiş ölçütünü PR, imaj ve stage senkronu olarak bölersiniz.
    - Yeşil tikin kapısız birleşmeyi gizlemediğini kontrol edersiniz.
    - Eksik maddeyi ilgili derse geri bağlarsınız.

## Neden

Demo, yeşil bir workflow ekran görüntüsüdür. Soru şudur: şema bozulunca iş kırmızı mı, duman AUC yorumda mı, birleşme stage manifestine öz yazıyor mu. Üçünden biri yoksa modül bitmemiştir. Ekran görüntüsü tek başına birleşmenin güvenli olduğunu söylemez. Kırmızı bir şema koşusu da saklanır.

İkinci kanıt GitOps'tur. Kümedeki öz ile git'teki öz farklıysa ya senkron bitmemiştir ya da elle apply vardır. Liste, elle apply'ı başarı saymaz. Üçüncü kanıt kimliktir. Workflow'da statik anahtar yoktur. Varsa güvenlik maddesi açık kalır, diğer maddeler kapanmış olsa bile modül prod'a hazır sayılmaz.

## Kavram

Ölçüt gözlemdir. PR ölçütü, lint, birim testi, veri sözleşmesi ve dumanın koşması, AUC'nin yorumda görünmesi ve eşiğin çıkış koduna bağlı olmasıdır. İmaj ölçütü, derlenen özün `latest` olmamasıdır. Stage ölçütü, ana dal birleşmesinin manifest commit'i üretmesi ve küme varsa o commit ile senkron olmasıdır. Prod ölçütü, environment onayı olmadan prod manifestinin değişmemesidir. CT ölçütü, aynı veri kimliğinin ikinci GPU işi açmamasıdır.

Madde kapanmıyorsa yeni bir CI ürünü kurulmaz. İlgili dersin workflow parçası yeniden koşulur. Yorum yoksa [CML](cml.md), apply varsa [GitOps](gitops.md), GPU her PR'da yanıyorsa [maliyet](maliyet-hiz.md) açılır. Lab komutları [lab](lab.md) sayfasındadır.

Modül, bir pull request açıldığında test, duman ve imaj derlemesi bittiğinde ve birleşme stage'e kendiliğinden yayıldığında tamamlanır. Yayılma, git manifestinin güncellenmesidir. Küme senkronu pekiştirmedir. İkisi de `latest` ile kapanmaz.

```mermaid
mindmap
  root(("CD kaniti"))
    "PR"
      "Test ve duman"
    "Oz"
      "latest yok"
    "Stage"
      "Manifest commit"
```

Nasıl okunur? Kök, dağıtım kanıtıdır. PR dalı testi, öz dalı etiketi, stage dalı commit'i taşır. Dalın yaprağı komutta aranacak çıktıdır.

![Kontrol listesinin üç tetiğe bakması](../assets/svg/s09-1-uc-tetikleyici.svg)

*Şekil. PR kod tetiğidir, stage model veya imaj tetiğidir. Üçü tek yeşil tikte birleşmez.*

## Uygulama

Fonksiyon üç bayrağı birden ister. Stage manifesti güncellenmeden modül bitmez. Küme senkronu dördüncü bir pekiştirmedir ve bu fonksiyonda zorunlu değildir.

```python
def modul_bitti(test_yesil: bool, oz_sabit: bool, stage_commit: bool) -> bool:
    return bool(test_yesil and oz_sabit and stage_commit)
```

Üçü doğruysa `True` döner. Özet `latest` ise `oz_sabit` yanlış kalır ve fonksiyon `False` döner. Test yeşil olsa bile stage commit yoksa birleşme henüz dağıtım değildir. Bu bayraklar lab çıktısından ve git günlüğünden konur.

!!! warning "Sık yapılan hata"

    - Yalnızca yeşil workflow görüntüsünü kanıt saymak. Şema kırığı koşusu ve yorumdaki AUC da saklanır.
    - Kümede çalışan öz ile git'teki öz farklıyken maddeyi kapatmak. Fark, senkron borcudur, başarı değildir.

!!! tip "Bulutta yapmak"

    Yönetilen CI'da aynı üç bayrak aranır. Bulutun yeşil dağıtım rozeti, git manifestindeki özün yerine geçmez. Liste, lab komutlarıyla bulut hesabı olmadan da kapanır. Prod environment onayı isteğe bağlı pekiştirmedir.

## Kontrol

- [ ] Pull request'te lint, test, veri sözleşmesi ve duman koşar, AUC yorumda okunur.
- [ ] Eşik altı duman işi sıfırdan farklı çıkar ve champion alias değişmez.
- [ ] Ana dal birleşmesi stage manifestine sabit bir imaj özü yazar.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/09-cicd)
- [GitHub Actions](https://docs.github.com/en/actions)
