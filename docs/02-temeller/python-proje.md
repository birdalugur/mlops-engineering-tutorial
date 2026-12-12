---
title: "Modül 02.1 — Python proje yapısı"
description: "src düzeni, pyproject.toml ve kilit dosyasıyla kurulabilir, içe aktarılabilir bir eğitim paketi kurar."
tags: [python, paket, uv, pyproject]
level: temel
duration: "30 dk"
---

# Modül 02.1 — Python proje yapısı

!!! abstract "Bu bölümde"

    - Düz dizinde çalışan bir betiğin kurulunca neden içe aktarılamadığını görürsünüz.
    - src düzeni, proje tablosu ve kilit dosyasının birlikte verdiği kurulabilirlik sözleşmesini öğrenirsiniz.
    - Eğitim giriş noktasını konsol komutu olarak tanımlayıp aynı komutu yerelde ve iş yükünde çağırırsınız.

## Neden

Bir özellik mühendisi `python egitim.py` ile skor alır. Aynı klasörü bir tekerleğe çevirip kümede çalıştırınca `ModuleNotFoundError` düşer. Betik, yanında duran `ozellikler.py` dosyasını yol hilesiyle buluyordur. Kurulum o yolu taşımaz. İkinci makinede biri `pip install` ile üst paketten bir yama çeker; kilit olmadığı için çözülen sürüm birinciden ayrılır. İki skor yan yana konur ve kimse hangi farkın modele ait olduğunu söyleyemez.

Kurulabilir bir proje bu iki kaçağı kapatır. Kod, içe aktarılabilen bir paket adının altında durur. Bağımlılıklar proje tablosunda ilan edilir ve çözülen ağaç kilit dosyasına yazılır. Eğitim, dosya yolu uydurmadan bir konsol komutu olur. Böylece dizüstü, sürekli entegrasyon ve küme aynı giriş noktasını çağırır.

## Kavram

Bir Python projesi üç yüzeyi aynı anda taşır: içe aktarılan kütüphane, komut satırı giriş noktası ve kilitlenmiş bağımlılık ağacı. Kütüphane yüzeyi saf fonksiyonları barındırır. Giriş noktası yapılandırmayı okur, kütüphaneyi çağırır, metriği ve artefaktı yazar. Kilit, bugün çözülen sürümlerin yarın da çözülmesini sağlar.

Kaynak düzeni, içe aktarma yolunu kurulumla hizalar. Paket adı, dağıtım adından ayrı durabilir; önemli olan testlerin ve işin, geliştirici makinesindeki geçici yol sırasına değil, kurulan pakete bağlanmasıdır. Testler paket kökünün dışından çalıştırıldığında, yanlışlıkla çalışma dizinindeki bir dosyayı paket sanmak zorlaşır.

Bağımlılık ilanı ile kilit farklı sorulara cevap verir. İlan, kabul edilen aralığı söyler. Kilit, bu anda çözülen tam sürümleri ve geçişli bağımlılıkları sabitler. Aralık geniş, kilit dar tutulur. Kilit depoya girer. Yeni bir paket eklenince kilit bilinçli olarak yenilenir ve fark gözden geçirilir.

Ortam, proje dosyasından türer. Sanal ortam, sistem yorumlayıcısının site paketlerine karışmaz. Aynı kilit, geliştirici makinesinde ve derleme işinde aynı ağacı kurar. Yorumlayıcı sürümü de ilan edilir; aksi halde kilitli tekerlekler doğru etiketle eşleşmez.

```mermaid
flowchart TD
  A["Proje tablosu"] --> B["Kilit dosyası"]
  B --> C["Sanal ortam"]
  C --> D["Kurulan paket"]
  D --> E["Konsol komutu"]
  E --> F["Metrik dosyası"]
```

**Nasıl okunur?** Akış, proje tablosunun kilit ve sanal ortam üzerinden kurulan pakete, oradan konsol komutuna indiğini gösterir. Metrik dosyası komutun çıktısıdır; hücrenin gizli durumuna bağlı değildir.

![Kilit dosyası infografiği](../assets/svg/s02-3-lockfile.svg)

*Şekil. İlan edilen aralık ile çözülen kilit ayrıdır; üretim, kilidin tam sürümlerini kurar.*


Bu sayfanın aracı `uv` ve standart `pyproject.toml` tablosudur. `uv lock` çözümü kilitler, `uv sync` o kilidi ortama uygular. Ayrıntılı sürüm pinleri [sürüm tablosunda](../ek/surum-tablosu.md) durur. Kalite kapısı bir sonraki sayfada, [kod kalitesi](kod-kalitesi.md) bölümünde bağlanır. Notebook'tan bu düzene geçiş [ayrı sayfada](notebook-paket.md) anlatılır.

## Uygulama

Aşağıdaki proje tablosu, eğitim paketini `src` altında tanımlar ve `egit` konsol komutunu bağlar. Kilit komutu repo kökünden çalışır.

=== "Yerel"

    ```toml
    [project]
    name = "dolandiricilik"
    version = "0.1.0"
    description = "Dolandırıcılık skoru eğitimi"
    requires-python = ">=3.11"
    dependencies = ["scikit-learn", "pandas", "pyarrow"]

    [project.scripts]
    egit = "dolandiricilik.egit:main"

    [build-system]
    requires = ["hatchling"]
    build-backend = "hatchling.build"

    [tool.hatch.build.targets.wheel]
    packages = ["src/dolandiricilik"]
    ```

=== "Komut"

    ```bash
    uv lock
    uv sync --frozen
    uv run egit --veri data/egitim.parquet --tohum 42
    ```

`uv sync --frozen` kilidi yenilemez; kilit ile ilan uyuşmazsa komut durur. Bu, sürekli entegrasyonda sessiz sürüm kaymasını keser. Üretilen `uv.lock` depoya girer, sanal ortam klasörü girmez.

!!! warning "Sık yapılan hata"

    Paket dosyalarını proje köküne düz sermek, test çalışırken çalışma dizinini paket sanır. Kurulumda aynı içe aktarma kümede kırılır.

    Kilidi depoya koymamak, her `sync` çağrısında çözücüye yeni bir ağaç seçtirir. Aralık ilanı aynı kalsa bile geçişli bir yama metriği değiştirir.

!!! tip "Bulutta yapmak"

    Yönetilen bir iş hizmeti, aynı `pyproject.toml` ve `uv.lock` ile imaj derler. Derleme adımında `uv sync --frozen` çalışır; ağ yoksa önceden çekilmiş tekerlek önbelleği kullanılır. Kümedeki komut yine `egit` giriş noktasıdır. Yerel makinede ürettiğiniz metrik dosyasının özeti ile iş günlüğündeki özeti karşılaştırın.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Paket, proje kökünün dışındaki bir sanal ortamdan `import dolandiricilik` ile yükleniyor.
- [ ] `uv.lock` depoda ve `--frozen` kurulumu ikinci makinede aynı ağacı veriyor.
- [ ] `egit` konsol komutu veri yolunu argüman veya ortam değişkeninden alıyor.

## Daha fazlası

- [Python paketleme öğreticisi](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
- [uv kilit ve senkron](https://docs.astral.sh/uv/concepts/projects/sync/)
