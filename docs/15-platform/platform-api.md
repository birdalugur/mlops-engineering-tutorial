---
title: "Modül 15.6 — Platform API"
description: "Tek komutla depo, CI, deney alanı ve yayın iskeleti üreten komut satırı ile şablon aracını tanımlar."
tags: [cli, şablon, iskelet]
level: ileri
duration: 25 dk
---

# Modül 15.6 — Platform API

!!! abstract "Bu bölümde"

- Altın yolu portalın arkasına gizlenen bir komut ve kütüphane olarak görürsünüz.
- Cookiecutter ile Copier’in ağacı nasıl ürettiğini ayırırsınız.
- Tek komutun depo, CI, deney ve yayın girişini birlikte yazdığını izlersiniz.

## Neden

Beş ekip aynı örnek depoyu kopyaladı. Üç hafta sonra dizin adları ayrıldı. Birinde deney klasörü yoktu. Birinde yayın girişi eski bir betikti. Birinde CI dosyası hiç gelmemişti. Portal şablonu duruyordu ama komut satırından çağrılmıyordu. Otomasyon, ekranı tıklayamayınca kopya depo açtı. Altın yol, yalnızca tıklanan yerde kaldı.

Platform API, altın yolun programatik yüzüdür. CLI, komut satırı arabirimidir. SDK, aynı işi bir kütüphane çağrısıyla yapan geliştirme kitidir. İkisi aynı sözleşmeyi konuşur. Tek komut yeni ML projesini açar. Çıktı dizininde depo metni, proje dosyası, CI iş akışı, deney alanı, eğitim girişi ve yayın girişi durur. Ekran ile komut ayrı ağaç üretirse yol ikiye bölünür.

## Kavram

Cookiecutter, soruları sorup proje ağacını bir kez üreten şablon aracıdır. Copier, şablonu kopyalayan ve şablon ilerledikçe mevcut projeye güncelleme taşıyabilen araçtır. İkisi de altın yolun paketidir. Güncelleme taşıyan araç, şablon değişince ekiplerin kopyada kalmasını azaltır. Seçim, platform ekibinin işletme yüküne göre yazılır. Bu sayfa ikisinin sürüm numarasını koymaz.

Komutun sözleşmesi kısadır. Zorunlu bayrak proje adı ve çıktı yoludur. Sahip, katalog kaydına da yazılır. Varsayılanlar kota etiketini, deney dizinini ve yayın iskeletini getirir. Komut, yinelenen çağrıda aynı sonucu veren biçimde, kısa adıyla idempotent, tasarlanır. Aynı ad ve aynı yol ikinci kez çalışınca mevcut dosyayı sessizce bozmaz, farkı söyler. Sessiz üstüne yazma, ekibin yerel notasını siler.

Komut kümede bir iş olarak da yürür. İş, platform ad alanında onaylı imajla açılır. Çıktı, ekibin deposuna gider. SDK, aynı yazıcıyı bir boru hattının içinden çağırır. Böylece yeni bir deneme alanı açan hat, insanın tıkladığı şablonla aynı ağacı üretir. Sözleşme bir yerde durur. Portal, CLI ve SDK o sözleşmenin üç kapısıdır.

Komutun yardım metni altın yolun belgesidir. Bayrak adı değişirse şablon, katalog ve belgeler aynı günde değişir. Eski bayrak bir süre uyarı basar. Uyarı penceresi, güvenilirlik sayfasındaki kullanımdan kaldırma düzeniyle aynı dildedir. Somut sürüm, sürüm tablosundadır. Yardım metnindeki örnek, laboratuvarın ölçtüğü bayraklarla aynı adı taşır.

```mermaid
sequenceDiagram
  participant Gel as Geliştirici
  participant Cli as Komut satırı
  participant Cop as Şablon aracı
  participant Dep as Depo
  Gel->>Cli: Yeni proje ister
  Cli->>Cop: Cevap dosyasını verir
  Cop->>Dep: Ağacı yazar
  Dep-->>Gel: Eğitim ve yayın iskeletini açar
```

Nasıl okunur? Geliştirici komuta yeni proje ister. Komut, şablon aracına cevapları verir ve araç ağacı depoya yazar. Dönüş oku, eğitim ve yayın iskeletinin birlikte açıldığını gösterir.

![Komut satırının portal katmanındaki yeri](../assets/svg/s15-1-platform-katman.svg)

*Şekil. Komut, portalın şablonunu aynı katmandan çağırır. Üretilen iş alt katmanlarda koşar.*

## Uygulama

Yerel araç, verdiğiniz dizine depo metni, proje dosyası, eğitim girişi, yayın girişi, deney alanı ve CI iş akışını yazar. Proje sürümü iskeletin kendi başlangıcıdır. Bağımlılık pini sürüm tablosundan gelir. Kubernetes işi aynı bayrakları onaylı imajla çalıştırır. Bulut belgesi Copier cevaplarının alan adlarını sabitler.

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
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: iskelet-skor
      namespace: platform
    spec:
      backoffLimit: 1
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: cli
              image: registry.local/platform-cli:onayli
              args: ["--ad", "skor", "--cikti", "/out/skor"]
    ```

=== "Bulut"

    ```yaml
    project_name: skor
    owner: risk-ekibi
    include_ci: true
    include_serving: true
    experiment_dir: experiments
    ```


!!! warning "Sık yapılan hata"

- Portal şablonu ile komut satırının farklı dizin ağacı üretmesi. Otomasyon ile insan ayrı yollara gider.
- Aynı komutu ikinci kez çalıştırınca mevcut deney notunu sessizce silmek.

!!! tip "Bulutta yapmak"

Yönetilen derleme hizmetinde komutu aynı bayrak adlarıyla çağırın. Çıktı yolu kiracının kendi önekine gitsin. Cevap dosyasında sır saklamayın. Şablon deposunun kimliği katalogda platform ekibine bağlı kalsın.

## Kontrol

- [ ] Tek komutun yazdığı altı yolu saydım. Depo, proje dosyası, CI, deney, eğitim, yayın.
- [ ] CLI ile SDK’nın aynı sözleşmeyi kullandığını bir cümlede yazdım.
- [ ] İkinci çalıştırmanın sessiz üstüne yazma yapmadığını denedim.

## Daha fazlası

- [Copier belgesi](https://copier.readthedocs.io/en/stable/)
- [Cookiecutter belgesi](https://cookiecutter.readthedocs.io/en/stable/)
- [Laboratuvar](lab.md)
