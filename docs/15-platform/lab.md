---
title: "Modül 15 — Lab"
description: "Repo kökünden tek komutla iskelet üretir; süreyi ve dosya listesini ölçülebilir kontrol olarak kaydeder."
tags: [laboratuvar, iskelet, ölçüm]
level: ileri
duration: 40 dk
---

# Modül 15 — Lab

!!! abstract "Bu bölümde"

- Komutu depo kökünden çalıştırıp tek yazımda iskelet alırsınız.
- Dosya listesiyle CI, deney alanı, eğitim ve yayın girişini doğrularsınız.
- On beş dakikayı ilan olarak durdurup kronometre kaydı olarak yazarsınız.

## Neden

Yeni bir ekip platforma pazartesi katıldı. Öğleden önce depo, deney alanı ve yayın iskeleti istiyordu. Rehber dört sohbet ve bir kopya depodan oluşuyordu. Kopyada CI dosyası yoktu. Deney dizini kişisel not defterinde kalmıştı. Yayın girişi başka bir örnektendi. Ekip iskeleti aldı, aynı iskeleti almadı. Ortak yol, süre olarak da ağaç olarak da dağılmıştı.

Bu laboratuvarın hedefi dardır. Yeni ekip, kısa sürede eğitim ve yayın iskeletini alır. Araç, basit bir komut satırıdır. Copier aynı ağacı üretebilir. Copier, şablonu kopyalayan ve güncelleme taşıyabilen araçtır. Ölçülen yol, sekmedeki komuttur. Bulut hesabı gerekmez. On beş dakika bir afiş cümlesi olarak durmaz. Kronometre, dosyalar diskte görününce durur. Kayıt, dakikayı ve ağacı birlikte tutar.

## Kavram

Komut deponun kökünden çalışır. Zorunlu bayraklar proje adı ve çıktı yoludur. Araç çıktı yoluna şunları yazar. README dosyası. Proje dosyası. CI iş akışı. Deney dizini ve boş dizini görünür kılan işaret dosyası. Eğitim girişi. Yayın girişi. Altı parça tek yazımdadır. Parçalardan biri eksikse akış tamamlanmış sayılmaz.

Doğrulama, dosya listesidir. Kökte listenin altı yolu da görünür. Eğitim girişi bir fonksiyon barındırır. Yayın girişi bir tahmin fonksiyonu barındırır. CI dosyası derleme adımını taşır. Gözlem, duvar saatidir. Saati komuttan hemen önce başlatırsınız. Altı yol listede görününce durdurursunuz. Kurulum süresi ayrı satırdadır. İskelet üretimi ayrı satırdadır.

On beş dakika, ancak kayıt on beşin altındaysa ve altı yol tamsa tutmuş sayılır. Süre uzunsa tamamlandı kutusu boş kalır. Uzun sürenin nedeni bir sürtünme notu olur. Not, yol haritasının şimdi cebine adaydır. Bu sayfa süreyi önceden başarılı ilan etmez. Başarı, sizin kronometreniz ile dosya listenizin aynı anda evet demesidir.

Kubernetes sekmesi, iskeletin ileride oturacağı ad alanının etiketidir. Labın ölçümü onu uygulamanızı istemez. Bulut sekmesi, hesap açmadan da aynı çıktıların sayıldığını yazar. İsterseniz aynı sözleşmeyi Copier cevap dosyasıyla kurarsınız. Copier kurulumu, iskelet süresinin içine karışmaz. İki saat ayrı kaydedilir.

```mermaid
flowchart LR
  A["Repo kökü"] --> B["Tek komut"]
  B --> C["Depo iskeleti"]
  B --> D["CI dosyası"]
  B --> E["Deney alanı"]
  B --> F["Eğitim ve yayın"]
  C --> G["Süre kaydı"]
  D --> G
  E --> G
  F --> G
```

Nasıl okunur? Kökten çıkan tek komut dört çıktıyı birlikte üretir. Süre kaydı, çıktıların hepsi göründükten sonra dolar. Kayıt, afişteki süreyi kendiliğinden doğrulamaz.

![Tek komutun platform katmanlarıyla ilişkisi](../assets/svg/s15-1-platform-katman.svg)

*Şekil. Komut portal katmanındaki şablonu çağırır. Eğitim ve yayın iskeleti alt katmanlara hazır bir sözleşmedir.*

## Uygulama

Depo köküne geçin. Yerel sekmedeki aracı laboratuvar girişinden, proje adı ve çıktı yolu bayraklarıyla çalıştırın. Araç bu sözleşmeyi yazar. Doğrulama için çıktı dizinini listeleyin. Gözlem için dakikayı not edin. Bulut hesabı gerekmez. Bağımlılık sürümü eklemeyin. Pin gerekiyorsa sürüm tablosuna bakın.

=== "Yerel"

    ```python
    import argparse
    from pathlib import Path


    def yaz(kok: Path, ad: str) -> None:
        kok.mkdir(parents=True, exist_ok=True)
        (kok / "README.md").write_text(f"# {ad}\n", encoding="utf-8")
        (kok / "pyproject.toml").write_text(
            "[project]\n"
            f'name = "{ad}"\n'
            'version = "0.1.0"\n'
            'requires-python = ">=3.11"\n',
            encoding="utf-8",
        )
        (kok / "src").mkdir(exist_ok=True)
        (kok / "src" / "train.py").write_text(
            "def train() -> str:\n    return \"ok\"\n",
            encoding="utf-8",
        )
        (kok / "serving").mkdir(exist_ok=True)
        (kok / "serving" / "app.py").write_text(
            "def predict(row: dict) -> dict:\n    return {\"echo\": row}\n",
            encoding="utf-8",
        )
        deney = kok / "experiments"
        deney.mkdir(exist_ok=True)
        (deney / ".gitkeep").write_text("", encoding="utf-8")
        ci = kok / ".github" / "workflows"
        ci.mkdir(parents=True, exist_ok=True)
        (ci / "ci.yml").write_text(
            "name: ci\n"
            "on: [push]\n"
            "jobs:\n"
            "  test:\n"
            "    runs-on: ubuntu-latest\n"
            "    steps:\n"
            "      - run: python -m compileall .\n",
            encoding="utf-8",
        )


    def main() -> None:
        parser = argparse.ArgumentParser(prog="platform")
        parser.add_argument("--ad", required=True)
        parser.add_argument("--cikti", type=Path, required=True)
        args = parser.parse_args()
        yaz(args.cikti, args.ad)


    if __name__ == "__main__":
        main()
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Namespace
    metadata:
      name: skor-ekibi
      labels:
        platform.ml/tenant: skor
        platform.ml/iskelet: tek-komut
    ```

=== "Bulut"

    ```yaml
    bulut_hesabi: gerekmez
    olcum: duvar_saati
    ciktilar:
      - README.md
      - pyproject.toml
      - .github/workflows/ci.yml
      - experiments
      - src/train.py
      - serving/app.py
    ```


!!! warning "Sık yapılan hata"

- Kronometre tutmadan on beş dakikada bittiğini yazmak. Süre ölçülmeden tamamlanma iddiası boştur.
- CI dosyasını veya yayın girişini elle sonradan ekleyip tek akış saymak. Akış, komutun kendi yazdığı ağaçtır.

!!! tip "Bulutta yapmak"

Uzak bir derleme hizmetinde aynı bayrakları kullanın. Çıktıyı kiracı önekine alın. Labın kendisi hesap açmadan biter. Hesap bağlarsanız sahip etiketini yereldeki grup adıyla eşleyin. Saatlik ücret bu kayda girmez.

## Kontrol

- [ ] Komutu depo kökünden, ad ve çıktı yolu bayraklarıyla çalıştırdım.
- [ ] README, proje dosyası, CI iş akışı, deney dizini, eğitim girişi ve yayın girişini aynı listede gördüm.
- [ ] Kronometreyi komutun başında başlattım. Süre on beş dakikayı aşıyorsa tamamlandı kutusunu boş bıraktım.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/15-platform)
- [Copier belgesi](https://copier.readthedocs.io/en/stable/)
- [Cookiecutter belgesi](https://cookiecutter.readthedocs.io/en/stable/)
- [Kontrol listesi](kontrol-listesi.md)
