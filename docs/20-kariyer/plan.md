---
title: "Modül 20.7 — 12 haftalık plan"
description: "Capstone'u her blokta büyüten örnek bir on iki haftalık tempo."
tags: [kariyer, plan, capstone]
level: giris
duration: 25 dk
---

# Modül 20.7 — 12 haftalık plan

!!! abstract "Bu bölümde"

    - Haftaları örnek tempo olarak okursunuz.
    - Her blokta capstone'a bir kanıt eklersiniz.
    - Vitrin haftasını sertifikanın önünde tutarsınız.

## Neden

Aday on iki haftayı araç kurulum videosuyla doldurdu. On üçüncü haftada çalışan bir bilet yolu yoktu. Plan, izlenen içerik sayısı değil, her blokta duran bir artefakt ister. Temel blok bitince tasarım belgesi, veri bloku bitince sürüm ve kalite kapısı, hat bloku bitince yayın, iz ve LLM bloku bitince eval, vitrin bloku bitince README durur.

Şekil haftaları örnek diye işaretler. Tempo size aittir. Bir blok uzarsa sonraki blok kayar, blok atlanmaz. Atlanan veri kalitesi, vitrin haftasında uydurma bir F1 ile kapanmaz.

## Kavram

Birinci ve ikinci hafta temeldir: kurs haritası, mühendislik temelleri, sistem tasarımı. Çıktı, Destek Talepleri Zekâ Platformu için bir sayfalık problem ve başarı ölçüsüdür. Üçüncü ile beşinci hafta veridir: sürüm, kalite, özellik, deney kaydı. Çıktı, tekrar koşan bir eğitim notudur. Altıncı ile sekizinci hafta hattır: orkestrasyon, registry, CI, yayın, küme. Çıktı, hazır olma kapısı olan bir servistir.

Dokuzuncu ve onuncu hafta iz ve LLM'dir: drift, eval, RAG, sunum. Agent, RAG kapısı yeşilse aynı bloğun sonuna sığar. Sığmazsa ADR'de 'sonraki iterasyon' diye durur ve vitrin bunu gizlemez. On birinci ve on ikinci hafta vitrindir: README, demo, prova mülakatı, rubrik öz değerlendirmesi. Sertifika çalışması bu iki haftanın yerine geçmez. İsterseniz vitrinden sonra resmi sayfadaki güncel koda bakarsınız.

Her haftanın bir kanıtı vardır ve kanıt küçük olabilir. Bir ADR, bir eşik, bir span ekranı yeter. Haftalık kanıt yoksa o hafta izlenmiş video olarak kalır. Plan dosyası takvimde durur. Tarih kayarsa dosya da kayar. Eski tarihleri yeşil göstermek, portfolyodaki dürüst sınırla çelişir.

Capstone rubriği bu planın sınavıdır. Seksen puan eşiği, beş eksenin toplamıdır. Plan, eksenleri son haftaya yığmaz. Tasarım erken, otomasyon hat blokunda, güvenilirlik iz blokunda, güvenlik LLM blokunda, anlatı vitrinde birikir.

```mermaid
gantt
  title Ornek on iki hafta
  dateFormat YYYY-MM-DD
  section Temel
  Tasarim notu :a1, 2026-01-05, 14d
  section Veri
  Surum ve kalite :a2, 2026-01-19, 21d
  section Hat
  Yayin :a3, 2026-02-09, 21d
  section LLM
  Eval kapisi :a4, 2026-03-02, 14d
  section Vitrin
  README ve prova :a5, 2026-03-16, 14d
```

Nasıl okunur? Bloklar temel, veri, hat, LLM ve vitrin sırasıyla akar. Tarihler örnektir. Her blok bir kanıt adıyla biter.

![On iki haftalık plan posteri](../assets/svg/s20-2-plan.svg)

*Şekil. Haftalar örnektir, tempo size aittir. Capstone her blokta büyür.*

## Uygulama

Plan satırı, kanıt yolu boşsa tamam sayılmaz.

```python
def hafta_tamam(kanit_yolu: str) -> bool:
    return bool(kanit_yolu.strip())
```

Beş blok için beş yol yazarsınız: tasarım notu, veri sürümü, yayın manifestosu, eval raporu, README. Boş yol, o bloğun henüz açık olduğunu söyler. Tarih, sizin takviminizdir. Şemadaki 2026 tarihleri yalnızca örnektir.

!!! warning "Sık yapılan hata"

    Vitrin haftasında veri kalitesini ilk kez düşünmek. Kalite, üçüncü blokta durur.

    Örnek tarihleri kişisel tempo sanıp yetişmeyince bloku atlamak. Atlanan blok vitrinde boşluk olur.

!!! tip "Bulutta yapmak"

    Takvim herhangi bir ajanda olabilir. Kanıtlar git deposunda durur. Bulut hesabı planın şartı değildir.

## Kontrol

- [ ] Beş blok için birer kanıt yolu yazdım.
- [ ] LLM bloğunda eval kapısı veya açık bir ADR var.
- [ ] Vitrin, README ve iki prova sorusunu içeriyor.

## Daha fazlası

Poster müfredat sırasını hatırlatır. Rubrik, puanın nasıl okunacağını capstone'da söyler.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [CNCF sertifika](https://www.cncf.io/training/certification/)
