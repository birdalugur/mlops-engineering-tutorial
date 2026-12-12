---
title: "Modül 03.8 — Design Doc ve ADR"
description: "Tasarım dokümanı ile karar kaydını, kod yazılmadan incelenen iki kısa metin olarak kurar."
tags: [design-doc, adr, inceleme]
level: temel
duration: "30 dk"
---

# Modül 03.8 — Design Doc ve ADR

!!! abstract "Bu bölümde"

    - Sohbette kalan bir mimari kararın altı ay sonra neden kaybolduğunu görürsünüz.
    - Tasarım dokümanının bölümlerini ve karar kaydının kısa gövdesini yazarsınız.
    - İnceleme kapısını, kod birleştirme isteğinden önce bu iki metne bağlarsınız.

## Neden

Ekip çevrimiçi skoru seçer, üç ay sonra yeni gelen biri neden toplu desenin elendiğini sorar. Cevap bir sohbet kaydındadır ve aranamamaktadır. SLO sayısı da kodun içinde dağılmıştır. İnceleme, pull request açıklamasındaki iki cümleye bakarak geçer.

Tasarım dokümanı sistemin uzun hali, karar kaydı ise tek kararın kısa halidir. İkisi de repoda, kodun yanında durur. İnceleme önce onları okur. Kod, kabul edilmiş cümlelerin uygulanmasıdır. Cümle değişmeden kodun mimariyi değiştirmesi kapıda durur.

## Kavram

Tasarım dokümanı bir sistem için bir kez yazılır ve karar değiştikçe güncellenir. Bölümleri sabittir: bağlam, hedef, kapsam dışı, gereksinim, metrik, veri, mimari, SLO, maliyet, risk, açık soru. Her bölüm birkaç paragraftır. Onlarca sayfalık anlatı okunmaz. Üç sayfa, incelemenin gerçek süresine sığar.

Karar kaydı tek karara aittir ve neredeyse hiç değiştirilmez. Yeni bir karar, eski kaydı silmez, yeni numara alır ve eskisinin yerine geçtiğini söyler. Gövde dörtlüdür: sorun, karar, seçilmeyen yollar, sonuç. Seçilmeyen yol yazılmazsa kayıt bir duyuru olur.

İnceleme, iki metnin sahibi belli olsun diye isim ve tarih taşır. Açık soru, 'bilmiyoruz' diye saklanan bir bölümdür. Bilinmeyen bir etiket gecikmesini uydurmak, dokümanı dürüst olmaktan çıkarır. Soru kapanınca ilgili bölüme geçer ve kayıt güncellenir.

Doküman ile kod aynı depodadır. Bağlantı, başlık çapası değil, dosya yoludur. Servis kodu, SLO sayısını dokümandan kopyalayıp ikinci bir yerde gizli tutmaz. Sayı, yapılandırmada durur; doküman o yapılandırmayı işaret eder. Böylece pano, doküman ve iş aynı sayıyı okur.

```mermaid
stateDiagram-v2
  [*] --> Taslak
  Taslak --> Inceleme: "bölümler dolu"
  Inceleme --> Kabul: "açık soru yazıldı"
  Kabul --> Uygulama
  Uygulama --> Guncelleme: "karar değişti"
  Guncelleme --> Inceleme
```

**Nasıl okunur?** Taslak, bölümleri dolunca incelemeye gider. Kabul, uygulamayı açar. Karar değişince metin güncellenir ve yeniden incelemeye döner. Eski karar kaydı silinmez.

![Tasarım dokümanı şablonu](../assets/svg/s03-3-design-doc.svg)

*Şekil. Şablon, bağlamdan riske kadar aynı sırayı her sistemde tekrarlar.*


Bölümlerin içeriği önceki sayfalardan gelir: [gereksinimler](gereksinimler.md), [metrikler](metrikler.md), [SLO](gecikme-slo.md), [maliyet](maliyet.md). Karar kaydı biçimi için ADR sitesi resmi kaynaktır. Laboratuvar bu şablonun dolu halini ister: [lab](lab.md).

## Uygulama

Aşağıdaki denetçi, zorunlu başlıklar yoksa dosyayı kabul etmez. Karar kaydı dört alan ister.

=== "Yerel"

    ```python
    from pathlib import Path

    BASLIKLAR = [
        "## Bağlam",
        "## Hedef",
        "## Metrik",
        "## Mimari",
        "## SLO",
        "## Maliyet",
        "## Risk",
    ]


    def eksikler(yol: Path) -> list[str]:
        metin = yol.read_text(encoding="utf-8")
        return [b for b in BASLIKLAR if b not in metin]
    ```

=== "Kayıt"

    ```yaml
    adr: 0007
    sorun: odeme skoru gece tablosunda kalirsa islem acik kaliyor
    karar: odeme yolu cevrimici, talep yolu toplu
    secilmeyen: her iki karar da cevrimici
    sonuc: p99 payi modele 35 ms, gece islemci isi 40 dk
    ```

`eksikler` boş liste dönerse inceleme açılır. ADR numarası artar, eski dosya yerinde kalır. `sonuc` alanı, kararın SLO ve maliyet üzerindeki etkisini tek cümlede bağlar.

!!! warning "Sık yapılan hata"

    Kararı yalnız pull request açıklamasına yazmak, üç ay sonra aranamayan bir sohbet bırakır.

    Dokümandaki SLO ile iş yapılandırmasındaki sayıyı ayrı ayrı güncellemek, panonun başka, vaadin başka olmasına yol açar.

!!! tip "Bulutta yapmak"

    Doküman repo dışına, bir wiki sayfasına kopyalanırsa ikinci bir gerçek doğar. Bulut hesabındaki pano eşiği, repodaki yapılandırmayı okur. Wiki gerekiyorsa repodaki dosyaya bağlantı verir, sayıyı yeniden yazmaz.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Tasarım dokümanında zorunlu başlıkların hepsi dolu.
- [ ] En az bir karar kaydı sorun, karar, seçilmeyen yol ve sonuç taşıyor.
- [ ] SLO sayısı dokümanda ve iş yapılandırmasında aynı.

## Daha fazlası

- [ADR kayıtları](https://adr.github.io/)
- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
