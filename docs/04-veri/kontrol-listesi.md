---
title: "Modül 04 — Kontrol listesi"
description: "Modülün bittiğini, değişiklik kapıda durup sürüm kimliği skorun yanında görününce kabul eder."
tags: [kontrol, kalite, surum]
level: temel
duration: "15 dk"
---

# Modül 04 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Tamamlanmayı, bozuk sürümün eğitimi durdurmasıyla tanımlarsınız.
    - Sürüm, kapı, sözleşme, bölme ve gizlilik maddelerini tek listede birleştirirsiniz.
    - Kırmızı maddeyi ilgili sayfanın komutuna geri bağlarsınız.

## Neden

Küme her gece üretiliyor diye veri yönetimi bitmiş sayılır. Bir sütun birimi değişir ve eğitim yine yeşil biter. Kapı yoktur ya da uyarıya ayarlıdır. Kontrol listesi bu yeşili kabul etmez. Kabul, kırmızı bir değişikliğin süreci durdurması ve duran sürümün kimliğinin okunmasıdır.

Kapanış cümlesi şudur. Verideki bir değişiklik kalite kapısında eğitimi durdurur ve hangi sürüm olduğu izlenebilir. Alt maddeler bu cümlenin parçalarıdır.

Yeşil bir gece işi, kapının da yeşil olduğunu kanıtlamaz. Kanıt, bozuk bir kopyanın aynı komutla sıfırdan farklı çıkması ve sağlam kopyanın sha256 değerini metrik dosyasına yazmasıdır. Bu iki çıktı yan yana durmadan modül kapanmış sayılmaz. Not, bir sonraki kişinin aynı iki dosyayı yeniden çekebileceği kadar somut olmalıdır.

## Kavram

Gözlem, çıkış kodu ve dosyadır. 'Kuralları biliyorum' gözlem değildir. Bozuk parquet için sıfırdan farklı çıkış, gözlemdir. Sağlam sürümün sha256 dizesinin deney notunda durması, ikinci gözlemdir.

Maddeler birbirine bağlıdır. İşaretçi yoksa kimlik yoktur. Sözleşme yoksa kapının eşiği keyfidir. Bölme kaydı yoksa sızıntı sınanmamıştır. Datasheet yoksa kapsam iddiası sözlüdür. Gizlilik kapısı yoksa ham kimlik bir sonraki dışa aktarımda geri gelir.

Kırmızı madde, ilgili sayfadaki komutun yeniden çalıştırılmasıdır. Yeni bir katalog aracı eklemek maddeyi yeşile boyamaz. Mevcut kapı, mevcut sürüm ve mevcut dosya yeter.

Kapanış notu üç dize taşır: kod commit'i, veri özeti, kapı sonucu. Üçü bir arada değilse sonraki modülün Feature Store tanımı sahipsiz bir tabloya bağlanır.

```mermaid
gantt
  title Modul 04 kapanis sirasi
  dateFormat YYYY-MM-DD
  section Kapilar
  Surum cekimi :a1, 2026-12-01, 1d
  Kalite kapisi :a2, 2026-12-02, 1d
  Bolme ve gizlilik :a3, 2026-12-03, 1d
  Kimlikli skor :a4, 2026-12-04, 1d
```

**Nasıl okunur?** Şerit sürüm çekiminden kalite kapısına, oradan bölme ve gizlilik kontrollerine, en son kimlikli skora gider. Skor, soldaki kapılar yeşil değilse yazılmaz.

![Modül 04 kapak görseli](../assets/svg/s04-banner.svg)

*Şekil. Kontrol listesi, kapaktaki hattın her kutusunu bir çıkış koduna bağlar.*


Uygulama [lab](lab.md) sayfasındadır. Kurallar [kalite](kalite.md), [sözleşmeler](sozlesmeler.md), [bölme](bolme.md) ve [gizlilik](gizlilik.md) dosyalarına döner. Kimliğin deney tarafı [lineage](../06-deney-takibi/lineage.md) sayfasında devam eder.

## Uygulama

Kapanış betiği, metrik dosyasında üç alan arar. Biri yoksa modül açıktır.

=== "Yerel"

    ```python
    import json
    from pathlib import Path


    def kapanis_tamam(yol: Path) -> bool:
        govde = json.loads(yol.read_text(encoding="utf-8"))
        for alan in ("sha256", "kapi", "commit"):
            if not govde.get(alan):
                return False
        return govde["kapi"] == "gecti"
    ```

=== "Komut"

    ```bash
    dvc status
    test -f calisma/04/datasheet.md
    find labs/04-veri -name '*.py' -o -name '*.yaml' | sort
    ```

`kapanis_tamam` yanlışsa eksik alan ilgili sayfadan tamamlanır. `dvc status` kirliyse skor üretilmez. Komutlar repo kökünden çalışır.

!!! warning "Sık yapılan hata"

    Kapıyı uyarıya çekip eğitimi yine de yeşil saymak, kapanış cümlesinin tersidir.

    Kimliği not etmeden skor dosyasını paylaşmak, bir sonraki kişinin hangi sürümü ölçtüğünü gizler.

!!! tip "Bulutta yapmak"

    Aynı üç alan uzak işin günlüğünde de aranır. Katalogdaki tablo adı, sha256 alanının yerine geçmez. Uzak iş bu alanları basmıyorsa modülün kapanış notu eksik kalır.

## Kontrol

Modül, aşağıdaki maddelerin hepsi gözlemlenince tamamlanmış sayılır.

- [ ] Bozuk bir sürüm kalite kapısında eğitimi durduruyor.
- [ ] Sağlam sürümün sha256 değeri, kapı sonucu ve commit birlikte kayıtta.
- [ ] Bölme kuralı grup sızıntısını reddediyor ve datasheet kapsamı yazıyor.
- [ ] Eğitim artefaktında doğrudan kimlik sütunu yok.

## Daha fazlası

- [DVC belgesi](https://dvc.org/doc)
- [Great Expectations belgesi](https://docs.greatexpectations.io/)
