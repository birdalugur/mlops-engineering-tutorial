---
title: "Modül 00.4 — Repo yapısı ve lableri çalıştırma"
description: "docs, labs, capstone, templates ve tools dizinlerinin görevi."
tags: [repo, lab]
level: giris
duration: 25 dk
---

# Repo yapısı ve lableri çalıştırma

Depo iki ürün taşır. Biri okuduğun site, diğeri çalıştırdığın labdır. İkisi aynı Git geçmişindedir ve birbirinin yerine geçmez. Site, labın nedenini anlatır. Lab, sitenin iddiasını komutla doğrular.

!!! abstract "Bu bölümde"
    - Dizinlerin sorumluluğu
    - Labın nasıl test edildiği
    - Codespaces ile tek tıkla ortam

## Neden

Tek klasöre hem Markdown hem eğitim betiği koyunca, site derlemesi yanlışlıkla eğitim verisini yutar ya da lab bağımlılığı siteyi şişirir. Ayrım bunu keser. `docs/` GitHub Pages'e gider. `labs/` ve `capstone/` pytest ve sözdizimi denetimine girer. `tools/visuals/` şekilleri yeniden üretir. Şekli elle düzenlemek bir sonraki üretimde silinir.

## Kavram

`docs/NN-konu/` bir modüldür. `index.md` modülün kapısı, diğer dosyalar alt başlıklardır. `mkdocs.yml` menüyü `tools/authoring/catalog.py` ile üretir. Menüye elle sayfa ekleyeceksen önce kataloğa eklersin.

`labs/` modül numarasıyla bölünmüştür. Her lab küçük tutulur. Ağır servis, Compose veya YAML olarak durur ve CI onu her seferinde ayağa kaldırmaz. CI, Python sözdizimini, YAML'i ve birim testi çalıştırır. Böylece kırık bir girinti, "benim makinemde" cümlesine kalmaz.

`templates/` design doc, ADR, model card, runbook ve post-mortem iskeletleridir. `data/tickets.csv` sentetik destek talepleridir. Gerçek kişi yoktur.

```mermaid
flowchart LR
  A["docs/"] --> B["GitHub Pages"]
  C["labs/ ve capstone/"] --> D["pytest"]
  E["tools/visuals"] --> F["docs/assets/svg"]
  F --> B
```

Nasıl okunur? Şekil üretimi siteye akar. Lab siteye gömülmez, kendi testiyle yaşar.

![Ön koşullar](../assets/svg/s00-3-onkosullar.svg)

*Şekil. Labın istediği araçlar doktor çıktısında satır satırdır.*

## Uygulama

```bash
python -m pytest -q labs capstone
python tools/check_labs.py
make visuals
```

Bir labı okurken önce o dizindeki `README` veya modülün `lab.md` sayfasına bak. Komutlar depo kökünden yazılır. `PYTHONPATH` kökteki `conftest.py` ile test sırasında ayarlanır. Kendi kabuğunda `labs/02-temeller` için `PYTHONPATH=src` gerekir. O dizinin Makefile'ı bunu yapar.

`.devcontainer/devcontainer.json` Python imajı ve yaygın araçları tarif eder. İçeride yine `uv sync` ve `make doctor` çalıştır.

!!! warning "Sık yapılan hata"
    Üretilmiş `site/` çıktısını commit etmek. İkinci hata, SVG'yi çizim aracında değiştirip betiği güncellememektir. Kaynak `tools/visuals/build_all.py` dosyasıdır.

!!! tip "Bulutta yapmak"
    Codespaces aylık kotası bitince lab yerel Docker'a döner. Veri küçüktür, LFS gerekmez.

## Kontrol

- [ ] `pytest` labları geçiyor
- [ ] `docs/` ile `labs/` ayrımını bir cümleyle anlatabiliyorum
- [ ] Şekil kaynağının betik olduğunu biliyorum

## Daha fazlası

- [Katalog betiği](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/tools/authoring/catalog.py)
- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/)
- [Lab dizini](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs)
