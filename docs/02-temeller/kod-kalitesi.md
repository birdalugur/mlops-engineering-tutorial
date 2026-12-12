---
title: "Modül 02.2 — Kod kalitesi"
description: "Ruff, tip denetimi, pytest ve pre-commit ile eğitim kodunu birleşmeden önce kapıya bağlar."
tags: [ruff, pytest, mypy, pydantic]
level: temel
duration: "30 dk"
---

# Modül 02.2 — Kod kalitesi

!!! abstract "Bu bölümde"

    - Biçim tartışmasının ve sessiz tip hatasının eğitim skorunu nasıl kirlettiğini görürsünüz.
    - Biçimlendirici, tip denetleyici, birim testi ve yapılandırma modelinin ayrı görevlerini ayırırsınız.
    - Kapıyı yerelde kanca, sürekli entegrasyonda aynı komutla çalıştırırsınız.

## Neden

Özellik şemasındaki bir alan `float` sanılırken üretim dosyasında dizgi olarak gelir. Notebook uyarıyı yutar, medyan hesabı birkaç satırı düşürür, skor yükselmiş gibi görünür. Kod incelemesi boşluk ve tırnak işareti tartışmasıyla dolar; asıl hata, şema ile dosyanın konuşmamasıdır. Birleşmeden sonra küme işi aynı hatayla bütün geceyi boş artefaktla bitirir.

Kalite kapısı bu sınıf hataları birleşmeden yakalar. Biçim otomatik düzelir, tip denetimi sözleşme ihlalini gösterir, birim testi saf fonksiyonun örneğini kilitler, yapılandırma modeli eksik alanı iş başlamadan reddeder. Kapı hem geliştirici makinesinde hem derleme işinde aynı komutla durur.

## Kavram

Kalite kapısı dört kontrolün bileşimidir. Biçim, farkın niyeti gizlemesini engeller. Tip denetimi, fonksiyonların kabul ettiği şekli çalıştırmadan söyler. Birim testi, saf dönüşümün bilinen girdiyle bilinen çıktıyı verdiğini kilitler. Yapılandırma doğrulaması, işin başlaması için gereken alanların var ve doğru türde olduğunu işten önce keser.

Bu kontroller modelin iş değerini ölçmez. Onlar, ölçümün kendisinin dürüst kalmasını sağlar. Veri dosyasının şeması bozulduğunda skorun yükselmesi bir başarı değildir; kapı, o dosyayı eğitime sokmadan durmalıdır. İstatistiksel kalite sonraki modüllerin konusudur. Burada konu, kodun ve yapılandırmanın kendi sözleşmesidir.

Kapı iki yerde aynı komutu çalıştırır. Yerel kanca, commit oluşmadan önce hızlı kontrolleri çevirir. Sürekli entegrasyon, aynı komutun tam kümesini temiz bir ortamda tekrarlar. Kanca atlanabildiği için asıl otorite derleme işidir. Yerel kanca, geri bildirimi erkene çeker.

Yapılandırma, dağınık sözlüklerden çıkar ve adlandırılmış bir modele girer. Model, alan türlerini, varsayılanları ve yasak kombinasyonları tek yerde tutar. Eğitim fonksiyonu bu modeli argüman olarak alır. Böylece test, dosya sistemi olmadan da modeli kurup fonksiyonu çağırabilir.

```mermaid
sequenceDiagram
  participant Dev as "Geliştirici"
  participant Hook as "Yerel kanca"
  participant CI as "Birleştirme kapısı"
  participant Paket as "Eğitim paketi"
  Dev->>Hook: "commit dene"
  Hook->>Paket: "biçim ve hızlı test"
  Paket-->>Hook: "geçti"
  Hook-->>Dev: "commit oluştu"
  Dev->>CI: "birleştirme isteği"
  CI->>Paket: "tip, test, yapılandırma"
  Paket-->>CI: "kapı açık"
```

**Nasıl okunur?** Üst şerit, geliştiricinin önce yerel kancadan geçtiğini, ardından birleştirme kapısının aynı paketi temiz ortamda yeniden denetlediğini gösterir. Kapı açık cevabı, paketin sözleşmesinin her iki yerde de tutulduğu anlamına gelir.

![Kilit ve kalite bağı](../assets/svg/s02-3-lockfile.svg)

*Şekil. Kalite araçlarının sürümü de kilitlenir; kapı her makinede aynı kural kümesini çalıştırır.*


Biçim ve içe aktarma düzeni için Ruff, tip için mypy veya pyright, test için pytest, commit kancası için pre-commit, yapılandırma modeli için Pydantic kullanılır. Araç sürümleri [sürüm tablosuna](../ek/surum-tablosu.md) bağlıdır. Kapı, [proje yapısındaki](python-proje.md) `egit` komutunu çağırmadan önce durur. Terimler [sözlükte](../ek/sozluk.md) toplanır.

## Uygulama

Yapılandırma modeli eksik tohumu iş başlamadan reddeder. Test, dosyaya ihtiyaç duymadan bu reddi kilitler.

=== "Yerel"

    ```python
    from pydantic import BaseModel, Field


    class EgitimAyar(BaseModel):
        veri_yolu: str
        tohum: int = Field(ge=0, le=2**31 - 1)
        test_orani: float = Field(default=0.2, gt=0, lt=1)


    def test_tohum_negatif_olamaz() -> None:
        try:
            EgitimAyar(veri_yolu="data/egitim.parquet", tohum=-1)
        except ValueError:
            return
        raise AssertionError("negatif tohum kabul edildi")
    ```

=== "Kanca"

    ```yaml
    repos:
      - repo: local
        hooks:
          - id: ruff
            name: ruff
            entry: uv run ruff check --fix
            language: system
            types: [python]
          - id: ruff-format
            name: ruff-format
            entry: uv run ruff format
            language: system
            types: [python]
          - id: pytest
            name: pytest
            entry: uv run pytest -q
            language: system
            pass_filenames: false
    ```

Kanca, proje ortamındaki Ruff ve pytest sürümlerini çağırır; sürüm ayrı bir rev satırında uydurulmaz. Pin [sürüm tablosunda](../ek/surum-tablosu.md) durur. Sürekli entegrasyon, kancayı atlayarak `uv run ruff check`, `uv run mypy src` ve `uv run pytest` komutlarını temiz ortamda tekrar çağırır.

!!! warning "Sık yapılan hata"

    Yalnız yerel biçimlendirici çalıştırıp tip denetimini kapının dışında bırakmak, şema uyuşmazlığını birleşmeden sonraya taşır.

    Testi notebook hücresinde bırakmak, sürekli entegrasyonun o örneği görmemesine yol açar. Hücre geçse bile küme işi aynı iddiayı çalıştırmaz.

!!! tip "Bulutta yapmak"

    Derleme hizmeti, temiz bir sanal ortamda aynı üç komutu çalıştırır. Önbellek, kilit dosyasının özetine bağlanır; kilit değişince önbellek düşer. Kapı kırmızıysa imaj derlenmez ve Model Registry kaydı açılmaz. Günlükte hangi kontrolün kırıldığı tek satırda görünür.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Negatif tohum ve bozuk test oranı, eğitim süreci başlamadan doğrulama hatası veriyor.
- [ ] Birleştirme isteğinde ruff, tip denetimi ve pytest aynı komutla koşuyor.
- [ ] Yerel kanca ile derleme işi aynı araç sürümlerini kullanıyor.

## Daha fazlası

- [Ruff dokümantasyonu](https://docs.astral.sh/ruff/)
- [pytest dokümantasyonu](https://docs.pytest.org/en/stable/)
