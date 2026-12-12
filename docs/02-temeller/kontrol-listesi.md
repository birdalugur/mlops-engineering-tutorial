---
title: "Modül 02 — Kontrol listesi"
description: "Modülün tamamlandığını, klonlanan repodan aynı metriğin alınmasıyla ölçer."
tags: [kontrol, tekrarlanabilirlik, tamamlandi]
level: temel
duration: "15 dk"
---

# Modül 02 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Tamamlanmayı niyet cümlesiyle değil, başka bir makinede tekrarlanan gözlemle tanımlarsınız.
    - Paket, kapı, imaj, yığın ve tohum maddelerini tek listede birleştirirsiniz.
    - Eksik madde varsa hangi sayfaya dönüleceğini yanına yazarsınız.

## Neden

Modül bitti sanılır çünkü sayfalar okunmuştur. Başka bir mühendis depoyu klonlar, `make train` karşılığı komutu çalıştırır ve farklı bir skor alır. Okuma tamamlanmıştır, sözleşme tamamlanmamıştır. Kontrol listesi bu ikisini ayırır: madde, ekranda görülen bir olgudur.

Listenin tek cümlelik kapanışı şudur. Başka biri repoyu klonlayıp eğitim komutuyla aynı metriği alır. Alt maddeler bu cümlenin parçalarıdır. Biri kırmızıysa modül açık kalır ve ilgili sayfadaki laboratuvar adımı tekrarlanır.

## Kavram

Gözlemlenebilir madde, bir başkasının aynı komutla evet ya da hayır diyebileceği bir iddiadır. 'Kodu anladım' gözlemlenebilir değildir. 'Temiz ortamda pytest çıkış kodu 0' gözlemlenebilirdir. Liste, ikinci türden cümleler taşır.

Maddeler zincir halindedir. Kurulum yoksa test anlamsızdır. Test yoksa imajın içindeki komut denetlenmemiştir. Yığın sağlıksızsa kayıt iddiası boştur. İkinci koşu yoksa tekrarlanabilirlik ilan edilmiştir, ölçülmemiştir. Liste bu sırayı bozmaz.

Her madde bir sayfaya döner. Kırmızı madde, o sayfanın uygulama bölümündeki komutun yeniden çalıştırılmasıdır. Listeyi yeşile boyamak için yeni bir araç eklenmez. Eksik olan sözleşme tamamlanır.

Kapanış, ekipçe paylaşılır. Metrik dosyasının özeti, kilit dosyasının özeti ve commit kimliği aynı notta durur. Bir hafta sonra gelen kişi, nottaki üç özete bakarak koşuyu tekrarlar. Özdeşlik bozulmuşsa arıza, model tartışmasından önce bu üçlüde aranır.

```mermaid
gantt
  title Modul 02 kapanis sirasi
  dateFormat YYYY-MM-DD
  section Kapilar
  Kilitli kurulum :a1, 2026-12-01, 1d
  Test ve tip :a2, 2026-12-02, 1d
  Imaj ve yigin :a3, 2026-12-03, 1d
  Ikinci kosu :a4, 2026-12-04, 1d
```

**Nasıl okunur?** Şerit soldan sağa, kilitli kurulumdan teste, oradan imaj ve yığına, en son ikinci koşuya gider. Sağdaki gün bitmeden soldaki kapı yeşil olmalıdır.

![Modül 02 kapak görseli](../assets/svg/s02-banner.svg)

*Şekil. Kontrol listesi, modül kapağındaki hattın her halkasını gözlemlenebilir bir maddeye çevirir.*


Uygulama adımları [lab](lab.md) sayfasındadır. Paket [proje yapısı](python-proje.md), kapı [kod kalitesi](kod-kalitesi.md), imaj [Docker](docker.md), yığın [Compose](compose.md), tohum [tekrarlanabilirlik](tekrarlanabilirlik.md) sayfalarına döner. Sırların katmanda olmadığı [12-Factor](oniki-faktor.md) maddesiyle kapanır.

## Uygulama

Aşağıdaki betik, kapanış notundaki üç özete bakmadan ikinci koşuyu karşılaştırmaz. Eksik dosya kırmızı maddedir.

=== "Yerel"

    ```python
    import json
    from pathlib import Path


    def kapanis(kok: Path) -> None:
        for ad in ("uv.lock", "metrik.json"):
            if not (kok / ad).is_file():
                raise FileNotFoundError(ad)
        metrik = json.loads((kok / "metrik.json").read_text())
        for alan in ("f1", "tohum", "commit"):
            if alan not in metrik:
                raise KeyError(alan)
    ```

=== "Komut"

    ```bash
    git rev-parse HEAD
    uv sync --frozen --directory labs/02-temeller
    uv run --directory labs/02-temeller pytest -q
    docker compose -f labs/02-temeller/compose.yaml ps
    ```

Üç komutun çıkış kodu 0 ise kurulum, test ve yığın maddeleri yeşildir. Metrik dosyasında `f1`, `tohum` ve `commit` alanları yoksa tekrarlanabilirlik maddesi kırmızıdır. Kırmızı madde, ilgili sayfanın komutlarıyla yeniden çalıştırılır.

!!! warning "Sık yapılan hata"

    Listeyi okunduğuna dair işaretlemek, komutun çıktısını kaydetmemek, bir sonraki kişiyi aynı şüpheyle baş başa bırakır.

    Tek makinede geçen bir koşuyu, kilit dosyası depoya girmeden tamamlandı saymak, ikinci makinede farklı bir ağaç çözer.

!!! tip "Bulutta yapmak"

    Liste bulutta yeniden yazılmaz. Uzak bir derleme aynı maddeleri aynı komutlarla geçerse kanıt güçlenir. Yerel üç özete (kilit, commit, metrik) uzak günlüğün aynı üç özete sahip olması, ortamların hizalandığını gösterir.

## Kontrol

Modül, aşağıdaki maddelerin hepsi gözlemlenince tamamlanmış sayılır.

- [ ] Başka bir makine depoyu klonlayıp kilitten aynı ortamı kuruyor.
- [ ] Test ve tip kapısı temiz ortamda çıkış kodu 0 veriyor.
- [ ] İmaj ayrıcalıksız kullanıcıyla açılıyor ve sır katmanda görünmüyor.
- [ ] İki eğitim koşusu aynı tohumla tolerans içinde aynı metriği yazıyor.

## Daha fazlası

- [Python paketleme kılavuzu](https://packaging.python.org/en/latest/)
- [The Twelve-Factor App](https://12factor.net/)
