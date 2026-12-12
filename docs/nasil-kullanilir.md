---
title: Nasıl kullanılır
description: Öğrenme yolları, haftalık tempo, ilerleme kutuları ve lab'i yerelde açma.
tags: [baslangic, yol]
level: giris
duration: 20 dk
---

# Nasıl kullanılır

Bu depoyu bir kitap gibi baştan sona okumak zorunda değilsin. Üç yol, aynı capstone'a farklı derinlikte çıkar. Seçimi iş hedefin belirler: bir modeli bu çeyrek yayına almak, bir platform ekibine girmek ya da LLM servisini kendi kümede işletmek.

!!! abstract "Bu sayfada"
    - Hızlı, standart ve tam yolun haftalara bölünmüş hali
    - Görev kutularının tarayıcıda hatırlanması
    - Lab'in hangi araçla, hangi modülde zorunlu olduğu

## Neden bir yol seçilir

Aynı anda Feature Store, Kubernetes ve vLLM öğrenmeye çalışınca hiçbirinin işletme ayrıntısı kalıcı olmaz. Yol, "bugün hangi döngüyü kapatıyorum" sorusuna cevap verir. Hızlı yol, bir tahmin servisini ölçülebilir hale getirir. Standart yol, veriyi ve testi de kapatır. Tam yol, platformu ve LLM katmanını başkasına devredebileceğin hale getirir.

## Kavram

Her modülün sonunda bir kontrol listesi vardır. Kutular bu tarayıcıda, `localStorage` içinde tutulur. Başka bilgisayara taşınmaz. Bu kasıtlıdır: ilerleme kişiseldir, depoda sahte bir "tamamlandı" rozeti birikmesin.

```mermaid
flowchart TD
  A["Yol seç"] --> B["Modül oku"]
  B --> C["Labı çalıştır"]
  C --> D{"Kontrol listesi yeşil mi?"}
  D -->|Hayır| B
  D -->|Evet| E["Capstone'a artefakt ekle"]
  E --> B
```

Nasıl okunur? Lab çalışmadan kontrol listesi kapanmaz. Her kapanan modül capstone dizinine bir dosya veya karar bırakır.

![Modül 00 kapak şeridi](assets/svg/s00-banner.svg)

*Şekil. Modül şeritleri aynı yerleşimi kullanır: numara, süre, düzey.*

## Üç yol

### Hızlı yol

Yaklaşık altı hafta, haftada on saat. Sıra: [00](00-baslarken/index.md), [01](01-giris/index.md), [02](02-temeller/index.md), [03](03-sistem-tasarimi/index.md), [06](06-deney-takibi/index.md), [07](07-orkestrasyon/index.md), [09](09-cicd-ct/index.md), [10](10-serving/index.md), [12](12-izleme/index.md). Capstone'da tasarım, tek model, sağlık ucu ve bir alarm yeter. Feature Store ve GitOps'u standart yola bırakabilirsin; bırakırken design doc'a "şimdilik batch dosya" diye yaz.

### Standart yol

00'dan 14'e kadar, capstone'un veri kapısı, registry ve canary adımları dahil. Platform ekibine aday olan kişi GPU modülünü de ekler. LLM modülleri isteğe bağlıdır ama mülakatta RAG işletimi soruluyorsa 17'yi atlama.

### Tam yol

Tüm modüller. 15 ve 16, ekibin self-service yolunu anlatır. 17-19, eval kapısını ve gateway bütçesini capstone'un ikinci ürününe bağlar. 20, bu sistemi portfolyo cümlesine çevirir.

## Uygulama

Depoyu klonladıktan sonra:

```bash
uv sync
make doctor
make serve
```

`make serve` siteyi `http://127.0.0.1:8000` adresinde açar. GitHub Pages adresi `https://birdalugur.github.io/mlops-engineering-tutorial/` olur. Yerelde arama da Türkçe kök bulucuyla çalışır: "dağılım", "ölçü", "eğitim" gibi sözcükler dene.

Lab kodu `labs/` altındadır ve site derlemesinden bağımsız test edilir:

```bash
python -m pytest -q labs capstone
```

!!! warning "Sık yapılan hata"
    `uv sync` yerine rastgele `pip install mlflow` ile başlamak. Kilit dosyası bozulunca bir ay sonraki "aynı metrik" iddiası düşer. İkinci hata, kontrol kutusunu lab çalışmadan işaretlemektir.

!!! tip "Bulutta yapmak"
    Aynı komutlar bir Codespaces veya benzeri devcontainer içinde de geçerlidir. `.devcontainer/devcontainer.json` Python ve Docker aracını tarif eder. Bulut GPU'sunu 16. modüle kadar açma.

## Kontrol

- [ ] Bir yol seçtim ve ilk iki haftanın modüllerini takvime yazdım
- [ ] Yerelde site açıldı veya canlı siteyi gezdim
- [ ] Capstone dizinine bakıp teslim şeklini gördüm

## Daha fazlası

- [Modül 00 kurulum](00-baslarken/kurulum.md)
- [Katkı rehberi](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/CONTRIBUTING.md)
