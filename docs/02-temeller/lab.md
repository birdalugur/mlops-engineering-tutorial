---
title: "Modül 02 — Lab"
description: "Bir eğitim defterini testli pakete ve yerel kayıt yığınına çevirip aynı metriği ikinci kez alır."
tags: [lab, docker, paket, mlflow]
level: temel
duration: "45 dk"
---

# Modül 02 — Lab

!!! abstract "Bu bölümde"

    - Doğrulanacak gözlemi, komutlardan önce ilan edersiniz.
    - Repo kökünden paket kurulumunu, testi ve yerel yığını çalıştırırsınız.
    - İkinci eğitimin aynı metriği bastığını ve kaydın nesne deposuna yazıldığını gözlersiniz.

## Neden

Modül boyunca parçalar ayrı ayrı durur: paket, kapı, imaj, yığın, tohum. Laboratuvar bunları tek bir gözleme bağlar. Elinizde skor basan bir defter vardır. İş bittiğinde başka bir kabuk, aynı depoyu klonlayıp aynı komutla aynı metriği alabilmelidir. Defterin kendisi üretim yolu olmaktan çıkar.

Bulut hesabı gerekmez. Doğrulama yerelde biter. Kayıt sunucusu, ilişkisel depo ve nesne deposu Compose ile kalkar. Eğitim komutu bu yığına yazar. İkinci koşu tolerans içinde aynı F1 değerini basar. Bu gözlem, modülün tamamlandı ölçütüdür.

## Kavram

Laboratuvar üç iddiayı sırayla sınar. Birincisi, paketin temiz bir ortamda kurulması ve testlerin geçmesidir. İkincisi, yığının sağlık kapısından geçmesidir. Üçüncüsü, iki eğitimin aynı tohum ve aynı veri özetiyle tolerans içinde aynı metriği yazmasıdır. İddialardan biri kırmızıysa sonrakine geçilmez.

Komutlar repo kökünden çalışır. Göreli yollar `labs/02-temeller` altını gösterir. Böylece kabuğun o anki dizini kişisel bir kısayola bağlı kalmaz. Başka bir kişi aynı kökten aynı komutları tekrarlar.

Gözlem, ekran görüntüsü değildir. Testin çıkış kodu, sağlık ucunun gövdesi ve iki metrik dosyasının farkı kayda girer. Kayıt sunucusundaki çalıştırma, commit kimliğini ve tohumu parametre olarak taşır. Artefakt, nesne deposundaki kovada bir adrese sahiptir.

Defter ince istemci olarak kalabilir. Hücre, kurulan paketi çağırır. Eğitim döngüsü hücrede yeniden yazılmaz. Laboratuvarın başarısı, defterin güzel görünmesiyle değil, komutun tekrarlanmasıyla ölçülür.

```mermaid
sequenceDiagram
  participant Kisi as "Kişi"
  participant Test as "Test kapısı"
  participant Yigin as "Yerel yığın"
  participant Egit as "Eğitim komutu"
  Kisi->>Test: "kilitli kurulum"
  Test-->>Kisi: "çıkış kodu 0"
  Kisi->>Yigin: "compose up"
  Yigin-->>Kisi: "sağlık 200"
  Kisi->>Egit: "birinci koşu"
  Kisi->>Egit: "ikinci koşu"
  Egit-->>Kisi: "metrik toleransta"
```

**Nasıl okunur?** Kişi önce test kapısını, sonra yığının sağlığını, en son iki eğitim koşusunu çalıştırır. Metrik toleransta cevabı, laboratuvarın kapanış gözlemidir.

![Notebooktan pakete dönüşüm](../assets/svg/s02-2-notebook-paket.svg)

*Şekil. Laboratuvar, defterdeki hücreleri paketteki eğitim komutuna taşır.*


Dosyaların ağacı GitHub üzerindedir: [labs/02-temeller](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/02-temeller). İmaj etiketi ve MLflow 3.18.1 pin'i [sürüm tablosundan](../ek/surum-tablosu.md) okunur. Adımlar [proje yapısı](python-proje.md), [Compose](compose.md) ve [tekrarlanabilirlik](tekrarlanabilirlik.md) sayfalarındaki sözleşmeleri uygular.

## Uygulama

Önce iddia: temiz kurulumda testler geçer, sağlık ucu 200 döner, iki koşunun F1 farkı `1e-9` içindedir. Sonra komutlar. En son gözlem.

=== "Yerel"

    ```bash
    uv sync --frozen --directory labs/02-temeller
    uv run --directory labs/02-temeller pytest -q
    docker compose -f labs/02-temeller/compose.yaml up -d
    curl -fsS http://127.0.0.1:5000/health
    TOHUM=42 uv run --directory labs/02-temeller egit --cikis /tmp/kosu-a
    TOHUM=42 uv run --directory labs/02-temeller egit --cikis /tmp/kosu-b
    ```

=== "Gözlem"

    ```python
    import json
    from pathlib import Path

    def fark() -> float:
        a = json.loads(Path("/tmp/kosu-a/metrik.json").read_text())
        b = json.loads(Path("/tmp/kosu-b/metrik.json").read_text())
        return abs(float(a["f1"]) - float(b["f1"]))

    if fark() > 1e-9:
        raise SystemExit("metrik sapmasi")
    ```

Beklenen gözlem: pytest çıkış kodu 0, sağlık ucu başarılı, `fark()` toleransın içinde ve kayıt arayüzünde iki çalıştırma aynı tohumla görünür. Sapma varsa önce tohumu, kilit özetini ve veri dosyasının özetini karşılaştırın. Kapanışta `docker compose -f labs/02-temeller/compose.yaml down` yeterlidir.

!!! warning "Sık yapılan hata"

    Komutları `labs/02-temeller` içinden, farklı göreli yollarla çalıştırmak, başka bir kişinin aynı sırayı tekrarlayamamasına yol açar. Kök sabit kalır.

    İkinci koşuyu çalıştırmadan tek skorla laboratuvarı kapatmak, tekrarlanabilirlik iddiasını ölçmeden geçmek demektir.

!!! tip "Bulutta yapmak"

    Bu laboratuvar bulut hesabı istemez. Aynı komutların uzak bir derlemede yürümesi, yereldeki üç gözlem yeşil olduktan sonra ayrı bir adımdır. Uzak iş de aynı kilit, aynı tohum ve aynı sağlık sözleşmesini taşır.

## Kontrol

Laboratuvar, aşağıdaki gözlemler kayda geçince tamamdır.

- [ ] Repo kökündeki komutlarla testler temiz ortamda geçiyor.
- [ ] Yerel yığın sağlık ucu döndükten sonra eğitim kayıt açıyor.
- [ ] İki koşunun F1 farkı ilan edilen toleransın içinde.
- [ ] Çalıştırma kaydında commit kimliği ve tohum görünüyor.

## Daha fazlası

- [uv projeleri](https://docs.astral.sh/uv/concepts/projects/)
- [Docker Compose belgesi](https://docs.docker.com/compose/)
