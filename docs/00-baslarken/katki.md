---
title: "Modül 00.6 — Katkı ve sorun bildirme"
description: "İçerik düzeltmesi, lab hatası ve terim tutarlılığı için katkı yolu."
tags: [katki, topluluk]
level: giris
duration: 20 dk
---

# Katkı ve sorun bildirme

Açık eğitim, okurun düzelttiği eğitimdir. Sürüm değişir, yasa metni güncellenir, bir lab komutu bir yamada kırılır. Katkı, bu üçüne de aynı kapıdan girer: sorun kaydı veya küçük bir pull request.

!!! abstract "Bu bölümde"
    - Hangi değişikliğin sorun, hangisinin PR olduğu
    - Terimlerin neden sözlüğe bağlı olduğu
    - Davranış kuralları

## Neden

Bir okur, Airflow komutunun yeni ana sürümde taşındığını sayfanın yorumuna yazar. Yorum kaybolur. Aynı not bir sorun kaydında kalır ve bir sonraki sürüm tablosuna işlenir. İkinci sahne, iyi niyetli bir çeviridir: "Feature Store" yerine her sayfada başka bir Türkçe karşılık. Arama bozulur, mülakat adayı terimi tanımaz. Sözlük bu dağılmayı durdurur.

## Kavram

Küçük düzeltme, yazım ve kırık iç bağlantı bir PR'dır. Yeni modül, lisans değişikliği ve hukuki iddia önce sorun kaydıdır. Hukuki sayfalara madde numarası ekliyorsan kaynağın resmi gazete veya kurum sayfası olması gerekir. Blog özeti kaynak değildir.

Terimler `tools/glossary` ve [sözlük](../ek/sozluk.md) üzerinden gider. İlk geçen İngilizce terimin Türkçe açıklaması o sayfada durur, sonraki sayfalar sözlüğe link verir. Yeni terim uydurmak yerine mevcut kaydı genişlet.

Kod katkısı labı veya şekil betiğini hedefler. SVG dosyasını elle yamamak yetmez. `tools/visuals/build_all.py` değişir, betik yeniden çalışır. Site derlemesi `--strict` ile geçer.

```mermaid
flowchart LR
  A["Sorun"] --> B{"Kapsam kucuk mu?"}
  B -->|Evet| C["PR"]
  B -->|Hayir| D["Tartisma"]
  C --> E["Strict build"]
  E --> F["Inceleme"]
```

Nasıl okunur? Küçük iş doğrudan PR olur. Büyük iş önce tartışılır. Yeşil strict build incelemenin ön şartıdır.

![Modül şeridi](../assets/svg/s00-banner.svg)

*Şekil. Katkı da bu modülün parçasıdır. Belge, kod kadar ürün sayılır.*

## Uygulama

Sorun açarken şunları yaz:

```text
Sayfa yolu:
Beklenen:
Görülen:
Sürüm tablosundaki ilgili satır:
make doctor çıktısı (lab ise):
```

PR başlığı conventional commit'e uyar: `docs: airflow 3 gorev adini duzelt`. İçerik lisansı CC BY-SA 4.0, kod MIT'tir. Katkı bu iki lisansı kabul eder.

Davranış: [CODE_OF_CONDUCT.md](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/CODE_OF_CONDUCT.md). Teknik tartışma sert olabilir, kişiye yönelik olmaz.

!!! warning "Sık yapılan hata"
    Tüm menüyü tek PR'da yeniden yazmak. İnceleme imkânsızlaşır. İkinci hata, ekran görüntüsünü sürüm bağımlı araçtan kopyalamaktır. Şekil çizilir, arayüz fotoğrafı bayatlar.

!!! tip "Bulutta yapmak"
    Şirket içi fork'ta katkı akışı aynıdır. Pages adresi değişir, `site_url` fork'a göre güncellenir. Upstream'e hukuki metin yollamadan kaynağını kontrol et.

## Kontrol

- [ ] Bir yazım hatasını sorun şablonuyla tarif edebiliyorum
- [ ] Sözlüğün neden tek kaynak olduğunu biliyorum
- [ ] SVG değişiminin betikten geçtiğini biliyorum

## Daha fazlası

- [Katkı rehberi](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/CONTRIBUTING.md)
- [Sözlük](../ek/sozluk.md)
- [GitHub Issues](https://github.com/birdalugur/mlops-engineering-tutorial/issues)
