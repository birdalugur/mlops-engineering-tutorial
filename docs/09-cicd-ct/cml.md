---
title: "Modül 09.3 — CML ile PR raporu"
description: "Duman eğitimin metrik tablosunu ve grafiğini pull request yorumuna CML ile yazar."
tags: ["cml", "pull-request", "metrik"]
level: orta
duration: "25 dk"
---

# Modül 09.3 — CML ile PR raporu

!!! abstract "Bu bölümde"

    - Günlükte kaybolan bir AUC sayısının incelemede nasıl atlandığını görürsünüz.
    - CML yorumunun metrik, tablo ve grafik taşıdığını kurarsınız.
    - Yorumun onay yerine geçmediğini kapı ile ayırırsınız.

## Neden

İnceleyen, pull request'in yeşil tikine bakar ve birleştirir. Duman eğitimin AUC'si 0,62'ye düşmüştür ama sayı, üç yüz satırlık iş günlüğünün ortasındadır. Kimse günlüğü açmamıştır. CML (Continuous Machine Learning, metriği pull request'e yazan araç) bu sayıyı yorumun ilk satırına koyar. İnceleyen, yeşil tiki ve düşen sayıyı aynı ekranda görür.

Yorum bir kapı değildir. Kapı, işin çıkış kodudur. AUC eşiğin altındaysa iş kırmızı biter ve yorum da kırmızı değeri yazar. Yalnızca yorum bırakıp çıkış kodunu sıfırlamak, incelemenin nazik bir hatırlatmayla geçmesine izin verir. İkisi birlikte durur.

## Kavram

CML, CI işinin ürettiği dosyayı pull request yorumuna ve gerekirse bir özete çevirir. Metrik tablosu markdown'dır. Grafik, işin yazdığı bir PNG'dir ve yorumda bağlanır. Karşılaştırma, bu pull request'in duman metriği ile ana dalın son duman metriğidir. Tam test setinin champion sayısı CT raporudur, CML'nin varsayılan yükü değildir. CML hızlı geri bildirim içindir.

İş ayrı bir workflow olabilir veya CI'nın son adımıdır. İzni `pull-requests: write` ile sınırlıdır. `GITHUB_TOKEN` yorum için yeter, kişisel erişim belirteci gerekmez. Token günlüğe basılmaz. Yorum, her push'ta güncellenir, yeni bir yorum yığını bırakmaz. Böylece inceleme tek bir güncel tablo görür.

Eşik, yorum metninin içinde değil, testin assert'indedir. CML o assert'in ürettiği dosyayı taşır. Assert yoksa yorum güzel görünür ve birleştirme geçer. Bu sayfa [GitHub Actions](github-actions.md) iskeletinin üstüne rapor adımını ekler. Champion kararı hâlâ [terfi kapısındadır](../08-registry-paketleme/promotion.md).

```mermaid
sequenceDiagram
  participant PR as "Pull request"
  participant CI as "CI işi"
  participant CML as "CML"
  participant Inceleme as "İnceleyen"
  PR->>CI: "commit geldi"
  CI->>CI: "duman metrik dosyası"
  CI->>CML: "raporu ver"
  CML->>Inceleme: "yorumu güncelle"
```

Nasıl okunur? Commit CI'yı uyandırır, CI metrik dosyasını üretir, CML aynı dosyayı inceleyenin göreceği yoruma koyar. Yorum oku, dosya yoksa çizilmez.

![Pull request üzerindeki CML metrik özeti](../assets/svg/s09-2-cml-rapor.svg)

*Şekil. Tablo AUC ve satır sayısını gösterir. Grafik, günlüğün içinde kalmaz.*

## Uygulama

Rapor dosyası eşik altındaysa fonksiyon sıfırdan farklı çıkar. CML yalnızca dosya üretildiyse çağrılır. Yorum, kırmızı işi yeşile çevirmez.

```python
def rapor_yaz(auc: float, yol: str) -> int:
    with open(yol, "w", encoding="utf-8") as handle:
        handle.write("## Duman\n")
        handle.write(f"auc {auc:.2f}\n")
    if auc < 0.80:
        return 1
    return 0
```

AUC 0,62 ise dönüş 1 olur ve workflow adımı `sys.exit` ile bu kodu kullanır. Dosya yine yazılır, CML kırmızı sayıyı yoruma koyar. AUC 0,86 ise dönüş 0'dır, yorum güncellenir, birleştirme devam eder. Komut satırında `cml comment create rapor.md` dosyayı yoruma taşır. Token, ortam değişkeninden gelir, dosyaya yazılmaz.

!!! warning "Sık yapılan hata"

    - Eşiği yalnızca yorum cümlesine yazıp işi yeşil bitirmek. Assert çıkış kodunu bozar. Yorum o kodun metnini taşır.
    - Her push'ta yeni yorum açmak. CML mevcut yorumu günceller. Yığın, düşen sayıyı eski yorumun altında gizler.

!!! tip "Bulutta yapmak"

    CML, GitHub veya GitLab yorum API'sine yazar. Ek bir bulut hesabı gerekmez. Grafik dosyası işin artefaktı olarak da saklanırsa yorum silinse bile sayı durur. Artefaktın ömrü CI ayarındadır, bu sayfa bir gün sayısı uydurmaz.

## Kontrol

- [ ] Duman AUC'si pull request yorumunun güncel halinde okunur.
- [ ] Eşik altı AUC, işin çıkış kodunu sıfırdan farklı yapar.
- [ ] Workflow kişisel erişim belirteci tutmaz, `GITHUB_TOKEN` ile yorum yazar.

## Daha fazlası

- [CML belgeleri](https://cml.dev/doc)
- [GitHub pull request yorum izinleri](https://docs.github.com/en/actions/tutorials/store-and-share-data)
