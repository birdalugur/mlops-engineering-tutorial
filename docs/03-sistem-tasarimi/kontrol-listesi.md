---
title: "Modül 03 — Kontrol listesi"
description: "Modülün bittiğini, incelenebilir bir tasarım dokümanı ve karar kayıtlarıyla ölçer."
tags: [kontrol, design-doc, slo]
level: temel
duration: "15 dk"
---

# Modül 03 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Tamamlanmayı okunan sayfa sayısıyla değil, incelenebilir metinle tanımlarsınız.
    - Problem, metrik, desen, SLO, veri akışı ve maliyet maddelerini tek listede birleştirirsiniz.
    - Kırmızı maddeyi ilgili sayfanın komutuna geri bağlarsınız.

## Neden

Toplantıda herkes sistemi anlatabilmektedir. Dosyada ise SLO yoktur, seçilmeyen yol yazılmamıştır, özelliklerin karar anı boştur. Anlatı tamam, tasarım açık kalmıştır. Kontrol listesi anlatıyı değil dosyayı yoklar.

Kapanış cümlesi şudur. Seçilen vaka için üç sayfalık tasarım dokümanı ve en az iki karar kaydı, başka bir mühendis tarafından okunup uygulanabilir. Alt maddeler bu cümlenin parçalarıdır. Uygulanabilirlik, okurun deseni, SLO sayısını ve seçilmeyen yolu dosyadan çıkarabilmesidir.

## Kavram

Gözlemlenebilir madde, dosyada aranabilen bir olgudur. 'Mimariyi anladım' aranamaz. 'design-doc.md içinde SLO başlığı ve sayı var' aranır. Liste ikinci türdendir.

Maddeler sırayı bozmaz. Problem çerçevesi yoksa metrik sahipsizdir. Metrik yoksa desen gerekçesizdir. Desen yoksa SLO parçasız bir tavandır. Veri akışı yoksa özellik adları eğitim ile serviste ayrışır. Maliyet yoksa hızlandırıcı varsayılan kalır.

Her kırmızı madde bir sayfaya döner ve o sayfadaki kayıt şeması yeniden doldurulur. Listeye yeni bir araç eklenmez. İnceleme, denetçi boş liste döndükten sonra insanın okumasıyla kapanır.

Kapanış notu üç bağ cümlesi taşır. Veri sözleşmesi hangi özellik listesini esas alacak. Deney kaydı hangi birincil metriği yazacak. Servis hangi SLO sayılarını okuyacak. Bu üç cümle yoksa doküman sonraki modüllere bağlanmamıştır.

```mermaid
gantt
  title Modul 03 kapanis sirasi
  dateFormat YYYY-MM-DD
  section Dosyalar
  Problem ve metrik :a1, 2026-12-01, 1d
  Desen ve SLO :a2, 2026-12-02, 1d
  Veri akisi ve maliyet :a3, 2026-12-03, 1d
  Inceleme :a4, 2026-12-04, 1d
```

**Nasıl okunur?** Şerit, problem ve metrikten desene ve SLO'ya, oradan veri akışı ile maliyete, en son incelemeye gider. İnceleme, soldaki dosyalar dolmadan açılmaz.

![Modül 03 kapak görseli](../assets/svg/s03-banner.svg)

*Şekil. Kontrol listesi, kapaktaki karar hattının her kutusunu bir dosya maddesine çevirir.*


Dosya denetimi [lab](lab.md) sayfasındadır. İçerik [problem çerçeveleme](problem-cerceveleme.md), [metrikler](metrikler.md), [mimari desenler](mimari-desenler.md), [SLO](gecikme-slo.md), [veri akışı](veri-akisi.md) ve [maliyet](maliyet.md) sayfalarına döner.

## Uygulama

Denetçi, kapanış notunda üç bağ alanını da arar. Biri yoksa modül açık kalır.

=== "Yerel"

    ```python
    from pathlib import Path


    def baglar_var(yol: Path) -> bool:
        metin = yol.read_text(encoding="utf-8").casefold()
        for anahtar in ("veri sözleşmesi", "birincil metrik", "slo"):
            if anahtar not in metin:
                return False
        return True
    ```

=== "Komut"

    ```bash
    find calisma/03 -type f -name '*.md' | sort
    test -f calisma/03/design-doc.md
    ```

`baglar_var` yanlışsa dokümanın sonuna üç cümle eklenir. `find` iki ADR dosyasını da göstermelidir. Komutlar repo kökünden çalışır.

!!! warning "Sık yapılan hata"

    Listeyi toplantı yapıldı diye işaretlemek, dosyada SLO sayısı aranamadan modülü kapatır.

    Üç bağ cümlesini yazmadan dokümanı kabul etmek, sonraki modülü sahipsiz bir metrik ile başlatır.

!!! tip "Bulutta yapmak"

    Liste bulutta yeniden yazılmaz. Doküman kabul edildikten sonra panodaki eşik ile SLO sayısı karşılaştırılır. Sayılar ayrıysa kaynak, repodaki yapılandırmadır.

## Kontrol

Modül, aşağıdaki maddelerin hepsi gözlemlenince tamamlanmış sayılır.

- [ ] Tasarım dokümanı bağlam, metrik, mimari, SLO, maliyet ve risk başlıklarını taşıyor.
- [ ] En az iki karar kaydı seçilmeyen yolu yazıyor.
- [ ] Her özelliğin karar anı ve etiketin olgunlaşma süresi dokümanda.
- [ ] Kapanışta veri sözleşmesi, birincil metrik ve SLO için üç bağ cümlesi var.

## Daha fazlası

- [ADR kayıtları](https://adr.github.io/)
- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
