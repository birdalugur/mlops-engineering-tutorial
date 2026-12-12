---
title: "Modül 04 — Lab"
description: "DVC uzak deposu ve kalite kapısıyla, bozuk bir sürümün eğitimi durdurduğunu gösterir."
tags: [lab, dvc, kalite]
level: temel
duration: "45 dk"
---

# Modül 04 — Lab

!!! abstract "Bu bölümde"

    - Önce hangi sürümün duracağını ve hangi sürümün geçeceğini ilan edersiniz.
    - Repo kökünden veriyi çeker, kapıyı koşturur ve eğitim komutunun çıkış kodunu okursunuz.
    - Kırmızı kapının skor dosyası yazmadığını, yeşil kapının kimliği kayda geçirdiğini gözlersiniz.

## Neden

Sayfalar sürüm ve kapıyı ayrı ayrı anlattı. Laboratuvar ikisini tek gözleme bağlar. Elinizde küçük bir ödeme tablosu vardır. Bir sürümde müşteri anahtarı boştur. O sürümle eğitim komutu skor yazmamalıdır. Anahtarı dolu olan sürüm yazmalıdır ve deney notunda her iki sürümün özeti durmalıdır.

Bulut hesabı gerekmez. Uzak depo, yerel nesne deposudur. Komutlar repo kökünden `labs/04-veri` yollarıyla çalışır. Gözlem, çıkış kodu ve yazılmayan skor dosyasıdır.

## Kavram

İlk iddia, bozuk sürümün kapıda durmasıdır. İkinci iddia, sağlam sürümün kimlikle kayda geçmesidir. Üçüncü iddia, iki sürümün karışmamasıdır: yeşil skor, kırmızı dosyanın özetini taşımaz. Üçü de komut çıktısından okunur.

Çekim, işaretçideki özete uyar. Özüt uyuşmazsa kapıya bile gelinmez. Kapı, şema ve boş anahtar kuralını çalıştırır. Eğitim, kapı dosyası yeşil değilse süreç açmaz.

Kayıt, kod commit'i ile veri özetini yan yana yazar. Laboratuvarın notu bu iki dizedir. Not yoksa koşu tekrarlanamaz. Not, [versiyonlama](versiyonlama.md) sayfasındaki bağın somut halidir.

Bozuk sürümü silmek yerine yerinde bırakmak, kapının gerçekten durdurduğunu gösterir. Silinen dosya, kapıyı hiç sınamamış olur. İki sürüm de uzak depoda kalır. Sağlam sürümün metrik dosyası, bozuk sürümün özetini taşımaz. Bu ayrım, laboratuvar notunun son satırıdır.

```mermaid
sequenceDiagram
  participant Kisi as "Kişi"
  participant Dvc as "Veri sürümü"
  participant Kapi as "Kalite kapısı"
  participant Egit as "Eğitim"
  Kisi->>Dvc: "bozuk sürümü çek"
  Dvc->>Kapi: "tablo"
  Kapi-->>Egit: "dur"
  Kisi->>Dvc: "sağlam sürümü çek"
  Dvc->>Kapi: "tablo"
  Kapi-->>Egit: "geç"
  Egit-->>Kisi: "kimlikli skor"
```

**Nasıl okunur?** Kişi önce bozuk sürümü çeker ve kapının eğitimi durdurduğunu görür. Sonra sağlam sürümü çeker. Eğitim ancak bu ikinci geçişte kimlikli skor yazar.

![DVC komut özeti](../assets/svg/cs-dvc.svg)

*Şekil. Laboratuvar, çekme komutunu kalite kapısının önüne koyar.*


Dosyalar GitHub üzerindedir: [labs/04-veri](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/04-veri). Kapı kuralları [kalite](kalite.md), işaretçi [versiyonlama](versiyonlama.md) sayfasındaki sözleşmedir. Pin'ler [sürüm tablosundadır](../ek/surum-tablosu.md).

## Uygulama

Önce iddia: boş anahtarlı sürüm çıkış kodu 0 değildir ve `metrik.json` yazılmaz. Sağlam sürüm yazar ve içinde `sha256` vardır.

=== "Yerel"

    ```bash
    docker compose -f labs/04-veri/compose.yaml up -d
    dvc pull -r minio --force
    python labs/04-veri/kapi.py data/bozuk.parquet; test $? -ne 0
    python labs/04-veri/kapi.py data/saglam.parquet
    python labs/04-veri/egit.py --veri data/saglam.parquet --cikis /tmp/veri-lab
    ```

=== "Gözlem"

    ```python
    import json
    from pathlib import Path

    def skor_var_mi(yol: Path) -> bool:
        if not yol.is_file():
            return False
        govde = json.loads(yol.read_text(encoding="utf-8"))
        return "sha256" in govde and "f1" in govde
    ```

Komutlar repo kökünden çalışır. Beklenen gözlem: bozuk sürümün komutu sıfırdan farklı çıkar, `/tmp/veri-lab/metrik.json` sağlam sürümden sonra vardır ve `sha256` alanı doludur. `kapı.py` yolu depodaki dosya adıyla aynı olmalıdır. Ad farklıysa GitHub ağacındaki betiği kullanın, uydurma bir sürüm sabitlemeyin.

!!! warning "Sık yapılan hata"

    Bozuk dosyayı silip yalnız sağlam sürümle koşmak, kapının durdurma iddiasını ölçmeden geçmek demektir.

    Skor dosyasına sürüm özeti yazmadan laboratuvarı kapatmak, iki koşuyu sonradan ayırt edilemez bırakır.

!!! tip "Bulutta yapmak"

    Laboratuvar yerel nesne deposuyla biter. Aynı işaretçi ve aynı kapı, kurum kovasına uzak adres değişince de çalışır. Uzak adres bu laboratuvarın ön koşulu değildir.

## Kontrol

Laboratuvar, aşağıdaki gözlemler kayda geçince tamamdır.

- [ ] Boş anahtarlı sürüm eğitim skorunu yazdırmadan duruyor.
- [ ] Sağlam sürümün metrik dosyasında sha256 ve f1 birlikte duruyor.
- [ ] İki sürüm de uzak depoda duruyor ve karışmıyor.

## Daha fazlası

- [DVC belgesi](https://dvc.org/doc)
- [Pandera belgesi](https://pandera.readthedocs.io/)
