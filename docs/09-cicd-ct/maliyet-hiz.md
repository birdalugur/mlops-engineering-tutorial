---
title: "Modül 09.9 — CI maliyeti ve hız"
description: "Önbellek, test seçimi ve seyrek GPU runner ile CI süresini kapıyı silmeden kısaltır."
tags: ["maliyet", "cache", "gpu", "runner"]
level: orta
duration: "25 dk"
---

# Modül 09.9 — CI maliyeti ve hız

!!! abstract "Bu bölümde"

    - Her push'ta GPU kiralayan bir işin faturasını ve kuyruğunu görürsünüz.
    - Hangi testin her pull request'te koşacağını seçersiniz.
    - Self-hosted runner'ın kimlik sınırını yazarsınız.

## Neden

Ekip, duman eğitimi hızlandırmak için her pull request'e GPU runner bağlar. Kuyruk büyür, ücret büyür, AUC ise küçük örneklemde zaten CPU'da otuz saniyede biter. GPU, tam CT içindir ve günde birkaç kez uyanır. CI'da GPU, geliştiriciyi bekletir ve kapıyı güçlendirmez.

İkinci yavaşlık test seçimidir. On bin satırlık birim testin tamamı, bir markdown düzeltmesinde de koşar. Süre on dakikadır. Değişen yola göre test seçmek süreyi düşürür. Seçim, veri sözleşmesini ve kapı testini atlayacak kadar agresifse yine şema kırığı birleşir. Hız, kapının listesinden pazarlık etmez.

## Kavram

Hızın üç kolu vardır. Önbellek, kilit ve imaj katmanını yeniden üretmez. Test seçimi, değişen yola bakar: belge değişiminde ağır eğitim testi atlanır, `hat/` veya `tests/veri` değişiminde sözleşme testi kalır. Koşulsuz kalan testler kapı testleridir ve path filtresi onları silmez. Üçüncü kol runner türüdür. Barındırılan CPU runner CI'nın varsayılanıdır. Self-hosted runner, önbelleği diskte tutarak kurulum süresini kısaltır. GPU runner ayrı bir etikettir ve yalnızca CT workflow'u o etiketi ister.

Self-hosted runner bir yapı taşıdır, bir CI kullanıcısı değildir. Üzerinde uzun ömürlü bulut anahtarı durmaz. İş bitince çalışma alanı silinir. Fork pull request'i self-hosted runner'da çalışmaz çünkü kod, sizin makinenizde koşar. Bu kural [pipeline güvenliği](pipeline-guvenlik.md) ile aynıdır.

Maliyet, runner dakikası ile GPU saatinin çarpımıdır. Bu sayfa bir birim fiyat yazmaz. Yazılacak olan karardır: GPU etiketi hangi workflow'da, path filtresi hangi testi hiç atlamaz, önbellek anahtarı hangi dosyadır. Karar, işin YAML'indedir. Fatura, kararın sapıp sapmadığını ay sonunda gösterir. Sapma, her pull request'te GPU dakikasının sıfırdan büyük olmasıdır.

```mermaid
flowchart LR
  A["Path filtresi"] --> B["CPU runner"]
  B --> C["Kapı testleri"]
  D["Veri olayı"] --> E["GPU runner"]
  E --> F["CT"]
```

Nasıl okunur? Pull request yolu CPU runner'da kapı testine gider. Veri olayı ayrı okla GPU runner'a ve CT'ye gider. GPU kutusuna pull request'ten doğrudan ok yoktur.

![Hızlı CI'da da görünen metrik yorumu](../assets/svg/s09-2-cml-rapor.svg)

*Şekil. Süre kısalsa da AUC yorumu kalır. Hız, raporu silerek kazanılmaz.*

## Uygulama

Fonksiyon değişen yollara göre GPU isteyip istemediğini söyler. Belge ve birim test yolları CPU'da kalır. `egitim/` yolu bile pull request'te GPU açmaz. GPU yalnızca `ct` türünde açılır.

```python
def gpu_gerekli(tur: str, yollar: list[str]) -> bool:
    if tur != "ct":
        return False
    return any(yol.startswith("veri/") or yol.startswith("egitim/") for yol in yollar)
```

`tur="kod"` ise fonksiyon her yolda `False` döner. `tur="ct"` ve yol `veri/bolum.parquet` ise `True` döner. Workflow, `True` olmadan `runs-on` etiketini GPU yapmaz. Kapı testleri bu fonksiyondan bağımsızdır ve CPU işinde her zaman vardır.

!!! warning "Sık yapılan hata"

    - Her pull request'i GPU etiketli runner'da koşmak. Duman CPU'da biter. GPU etiketi CT workflow'una aittir.
    - Path filtresinin veri sözleşmesi testini de atlaması. Sözleşme, belge değişiminde bile kısa sürdüğü için koşulsuz kalabilir. Kapı testleri filtreden muaftır.

!!! tip "Bulutta yapmak"

    Bulutun GPU runner ürünü CT kuyruğuna bağlanır, pull request kuyruğuna değil. Self-hosted CPU runner, önbellek diskiyle kurulur ve iş sonunda çalışma alanını siler. Dakika fiyatı sağlayıcının güncel sayfasındadır. Bu ders bir tarife tablosu tutmaz.

## Kontrol

- [ ] Pull request işinin runner etiketi GPU değildir.
- [ ] Veri sözleşmesi testi path filtresiyle silinmez.
- [ ] Self-hosted runner'da uzun ömürlü bulut anahtarı dosyası yoktur.

## Daha fazlası

- [GitHub runner türleri](https://docs.github.com/en/actions/concepts/runners/about-runners)
- [Actions önbelleği](https://docs.github.com/en/actions/concepts/workflows-and-actions/dependency-caching)
