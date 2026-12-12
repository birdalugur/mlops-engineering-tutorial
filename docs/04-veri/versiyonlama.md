---
title: "Modül 04.2 — Veri versiyonlama"
description: "DVC, lakeFS ve Git LFS arasından veri gövdesini koda bağlayan sürüm düzenini seçer."
tags: [dvc, lakefs, git-lfs, lineage]
level: temel
duration: "30 dk"
---

# Modül 04.2 — Veri versiyonlama

!!! abstract "Bu bölümde"

    - Model dosyası ile veri dökümünün aynı Git commit'ine gömülmesinin bedelini görürsünüz.
    - İşaretçi, dal ve anlık görüntünün farklı sürümleme sorularını ayırırsınız.
    - Kod commit'i, veri sürümü ve model kaydını tek bir izde birleştirirsiniz.

## Neden

Kazanan eğitim, 'data/egitim.csv' ile anılır. Dosya ertesi hafta değişir, commit aynı kalır. Altı ay sonra denetçi o skoru sorar. Repoda ne o baytlar ne de onların özeti vardır. Git LFS işaretçisi de yoktur çünkü dosya hiç depoya girmemiş, dizüstünde kalmıştır.

Versiyonlama, üç kimliği birbirine bağlar: kod commit'i, veri sürümü, model kaydı. Veri gövdesi kod deposunu şişirmeden, bir işaretçi veya bir tablo anlık görüntüsü olarak durur. Seçim, verinin dosya mı yoksa tablo mu olduğuna göre değişir.

## Kavram

Git, metin farkı içindir. Büyük tablo onun gövdesine girince klon ve inceleme çöker. İşaretçi, gövdeyi nesne deposuna taşır ve metin tarafında küçük bir kimlik bırakır. Git LFS bu işaretçiyi dosya dosya tutar. DVC, işaretçiyi bir hat çizgisine ve uzak depoya bağlar; eğitim komutu veriyi o çizgiyle çeker.

Tablo anlık görüntüsü başka bir sorudur. Satır güncellenir, şema evrilir, aynı sorgunun dünkü cevabı istenir. lakeFS ve benzeri tablo katmanları, dal ve commit kavramını nesne deposundaki tablolara taşır. Eğitim, bir dalın bir commit'ini okur. Deneme, üretim dalını kirletmeden açılır.

Üç araç aynı anda her işe giydirilmez. Tekil dosya ve model ikilisi için işaretçi yeter. Hat olarak çekilen eğitim kümesi için DVC çizgisi yerindedir. Sürekli güncellenen lakehouse tablosu için anlık görüntü kimliği yerindedir. Seçim, 'kim dünün satırını nasıl okuyacak' sorusuyla yazılır.

Bağ, deney kaydında üç alan olarak durur. Kod commit'i, veri sürümü, özellik sürümü. Biri boşsa skorun kökeni eksiktir. Köken, Feature Store ve deney modüllerinde derinleşir. Burada veri ayağının kimliği üretilir.

```mermaid
sequenceDiagram
  participant Dev as "Geliştirici"
  participant Git as "Kod deposu"
  participant Veri as "Veri sürümü"
  participant Kayit as "Deney kaydı"
  Dev->>Veri: "gövdeyi uzak depoya yaz"
  Veri-->>Git: "işaretçi"
  Dev->>Git: "commit"
  Dev->>Kayit: "commit ve veri sürümü"
```

**Nasıl okunur?** Geliştirici gövdeyi uzak depoya yazar, depoya yalnız işaretçi girer. Deney kaydı, kod commit'i ile veri sürümünü aynı çalıştırmada yan yana görür.

![DVC komut özeti](../assets/svg/cs-dvc.svg)

*Şekil. Veri çekme ve itme komutları, işaretçiyi kod deposunda bırakıp gövdeyi uzak depoda tutar.*


Yerel uzak depo, [Compose](../02-temeller/compose.md) yığınındaki nesne deposu olabilir. Aralık 2026 pin'leri [sürüm tablosundadır](../ek/surum-tablosu.md). Kökenin deney tarafı [lineage](../06-deney-takibi/lineage.md) sayfasında bağlanır. Laboratuvar [lab](lab.md) dosyasındadır.

## Uygulama

İşaretçi, gövdenin özetini ve uzak yolu taşır. Özet uyuşmazsa eğitim açılmaz.

=== "Yerel"

    ```python
    from pathlib import Path


    def isaretci_oku(yol: Path) -> dict[str, str]:
        alanlar: dict[str, str] = {}
        for satir in yol.read_text(encoding="utf-8").splitlines():
            if ":" not in satir:
                continue
            anahtar, deger = satir.split(":", 1)
            alanlar[anahtar.strip()] = deger.strip()
        if "md5" not in alanlar and "sha256" not in alanlar:
            raise ValueError("ozet yok")
        return alanlar
    ```

=== "Komut"

    ```bash
    dvc pull -r minio
    dvc status
    git rev-parse HEAD
    ```

Komutlar repo kökünden, `labs/04-veri` yapılandırmasıyla çalışır. `dvc status` temiz değilse eğitim başlamaz. `git rev-parse` çıktısı deney kaydındaki kod alanına yazılır. Gövde commit'e girmez.

!!! warning "Sık yapılan hata"

    CSV gövdesini Git'e almak, birkaç haftada klonu ve incelemeyi kullanılmaz hale getirir.

    İşaretçiyi güncelleyip uzak depoya gövdeyi itmemek, başka bir makinede `pull` sırasında kırık bir kimlik bırakır.

!!! tip "Bulutta yapmak"

    Uzak depo, kurumun nesne kovasıdır. lakeFS kullanılıyorsa eğitim işi bir dal ve commit kimliği alır. DVC kullanılıyorsa uzak adresi ortamdan gelir, kimlik bilgisi [12-Factor](../02-temeller/oniki-faktor.md) sayfasındaki gibi çalışma anında bağlanır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Veri gövdesi kod commit'inde değil, uzak depoda.
- [ ] İşaretçi veya anlık görüntü kimliği deney kaydına yazılıyor.
- [ ] `dvc status` veya tablo anlık görüntüsü temiz değilse eğitim açılmıyor.

## Daha fazlası

- [DVC belgesi](https://dvc.org/doc)
- [lakeFS belgesi](https://docs.lakefs.io/)
