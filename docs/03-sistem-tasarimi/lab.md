---
title: "Modül 03 — Lab"
description: "Seçilen bir vaka için üç sayfalık tasarım dokümanı ve en az iki karar kaydı üretir."
tags: [lab, design-doc, adr]
level: temel
duration: "45 dk"
---

# Modül 03 — Lab

!!! abstract "Bu bölümde"

    - Önce dokümanın hangi gözlemle kabul edileceğini ilan edersiniz.
    - Repo kökünden denetçi komutunu çalıştırıp eksik başlığı görürsünüz.
    - Dolu doküman ve iki karar kaydı aynı klasörde durunca laboratuvarı kapatırsınız.

## Neden

Okunan sayfalar, yazılmamış bir dokümanda birleşmez. Laboratuvar tek bir vaka seçtirir ve o vakayı üç sayfalık metne döker. Başka bir okur, metinden deseni, SLO sayısını ve seçilmeyen yolu çıkarabilmelidir. Kod deposunda henüz servis yoktur; servis bu metinden sonra açılır.

Bulut hesabı gerekmez. Çıktı, çalışma klasöründeki iki tür dosyadır: tasarım dokümanı ve karar kayıtları. Denetçi, başlıkların varlığını söyler. İçeriğin dürüstlüğü, incelemede insan tarafından okunur. İkisi birlikte tamamlanma koşuludur.

## Kavram

Laboratuvar üç gözlem ister. Birincisi, zorunlu başlıkların hepsinin dolu olmasıdır. İkincisi, SLO sayısının parçalara ayrılmış ve toplamının tavana sığmış olmasıdır. Üçüncüsü, en az iki karar kaydının seçilmeyen yolu içermesidir. Gözlemlerden biri eksikse metin taslak kalır.

Vaka, önceki sayfadaki dört satırdan biri olabilir ya da kendi işinizdir. Seçim, dokümanın bağlam bölümünün ilk cümlesidir. Taban çizgisi ölçülmeden model iddiası yazılmaz. Ölçüm yoksa açık soru olarak durur, uydurulmuş bir skor olarak değil.

Komut repo kökünden çalışır. Denetçi, çalışma klasöründeki dosyayı okur ve eksik başlıkları basar. Dosya yolu kişiden kişiye değişmez: `calisma/03/design-doc.md` ve `calisma/03/adr/`. Böylece inceleme aynı yerde yapılır.

Bu çıktı, sonraki modüllerin girdisidir. Veri sözleşmesi, dokümandaki özellik listesini esas alır. Deney kaydı, dokümandaki birincil metriği yazar. Servis, SLO paylarını aynı sayılarla alır. Laboratuvar bitince bu üç bağ cümle olarak dokümanın sonunda durur.

```mermaid
stateDiagram-v2
  [*] --> VakaSecildi
  VakaSecildi --> Taslak
  Taslak --> Denetci: "başlıklar yazıldı"
  Denetci --> Inceleme: "eksik yok"
  Denetci --> Taslak: "eksik var"
  Inceleme --> Kabul
```

**Nasıl okunur?** Vaka seçilince taslak yazılır ve denetçiye gider. Eksik başlık varsa taslağa döner. Eksik yoksa insan incelemesi kabulü kapatır.

![Tasarım dokümanı şablonu](../assets/svg/s03-3-design-doc.svg)

*Şekil. Laboratuvar, şablondaki her kutuyu seçilen vaka için doldurur.*


Başlıkların anlamı [design doc](design-doc.md) sayfasındadır. Vaka şeması [vaka çalışmaları](vakalar.md) dosyasındadır. Sayıların kaynağı [gecikme ve SLO](gecikme-slo.md) ile [maliyet](maliyet.md) sayfalarıdır. Bu laboratuvarın ayrı bir `labs/03` ağacı yoktur; çıktı `calisma/03` altındadır.

## Uygulama

Önce kabul koşulu: yedi başlık dolu, iki ADR seçilmeyen yol içeriyor, parça toplamı tavanı aşmıyor. Sonra denetçi. En son dosyaları okuyun.

=== "Yerel"

    ```python
    from pathlib import Path

    BASLIKLAR = ["## Bağlam", "## Hedef", "## Metrik", "## Mimari", "## SLO", "## Maliyet", "## Risk"]


    def denetle(kok: Path) -> list[str]:
        metin = (kok / "design-doc.md").read_text(encoding="utf-8")
        eksik = [b for b in BASLIKLAR if b not in metin]
        adrler = list((kok / "adr").glob("*.md"))
        if len(adrler) < 2:
            eksik.append("adr-sayisi")
        for adr in adrler:
            govde = adr.read_text(encoding="utf-8")
            if "secilmeyen" not in govde.casefold():
                eksik.append(adr.name)
        return eksik
    ```

=== "Komut"

    ```bash
    mkdir -p calisma/03/adr
    python3 -c "print('denetci hazir')"
    find calisma/03 -type f -name '*.md' | sort
    ```

Beklenen gözlem: `denetle` boş liste döner, `find` en az üç markdown dosyası basar. İçerik incelemesinde SLO parçaları toplama sığar ve taban çizgisi ya ölçülmüştür ya da açık soru olarak yazılmıştır. Uydurulmuş bir AUC değeri kabul edilmez.

!!! warning "Sık yapılan hata"

    Başlıkları boş bırakıp denetçiyi geçecek kadar sözcük eklemek, incelemede içeriği olmayan bir dosya üretir.

    SLO sayısını dokümana yazıp parçalara ayırmamak, laboratuvarın ikinci gözlemini eksik bırakır.

!!! tip "Bulutta yapmak"

    Laboratuvar bulut istemez. Doküman kabul edildikten sonra aynı sayılar, ileride açılacak bir servisin yapılandırmasına taşınır. Taşıma bu laboratuvarın kapsamı dışındadır.

## Kontrol

Laboratuvar, aşağıdaki gözlemler oluşunca tamamdır.

- [ ] `calisma/03/design-doc.md` yedi zorunlu başlığı içeriyor.
- [ ] `calisma/03/adr` altında en az iki kayıt var ve her biri seçilmeyen yolu yazıyor.
- [ ] SLO parça toplamı tavanın altında ve taban çizgisi dürüstçe yazılmış.

## Daha fazlası

- [ADR kayıtları](https://adr.github.io/)
- [Google SRE: SLO](https://sre.google/sre-book/service-level-objectives/)
