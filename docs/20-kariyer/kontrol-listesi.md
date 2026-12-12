---
title: "Modül 20 — Kontrol listesi"
description: "Yayınlanmış bir portfolyo sayfası ve yazılı prova için tamamlanma kanıtı."
tags: [kariyer, kontrol, portfolyo]
level: giris
duration: 20 dk
---

# Modül 20 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Herkese açık bir README'nin açıldığını doğrularsınız.
    - İki provanın dört alanını gösterirsiniz.
    - Sertifika notunuzun resmi URL içerdiğini kontrol edersiniz.

## Neden

Modül, ilan okudum diye tamamlanmaz. Tamamlanma, başkasının açabildiği bir portfolyo sayfası ve yazılı iki mülakat provasıdır. İkisi yoksa hazırlık kişisel not olarak kalır.

Sayfa capstone README'sidir. Ayrı bir site şart değildir. Prova, aynı depoda bir dosyadır. Sertifika satırı varsa kod alanı 'resmi sayfadan doğrula' diye durur, ezber bir kod taşımaz.

## Kavram

Portfolyo maddesi, problem paragrafı, diyagram, ölçü, sınır ve kurulumun bir yabancı tarafından bulunmasını ister. Demo maddesi, bir kapının durum değiştirdiğini gösterir. Bağlantı açılmıyorsa madde açıktır.

Prova maddesi iki sorudur. Biri klasik yol, biri LLM yoludur. Her birinde sınır ve ölçü vardır. Ölçü 'ölçülmedi' olabilir, uydurma sayı olamaz. Güvenlik provası saldırı metni içermez.

Bölge maddesi, üç güncel ilanın dil ve araç notudur. Not, yasal süreç tavsiyesi içermez. Sertifika maddesi, en az bir resmi URL ve kodun sayfadan doğrulanacağı cümlesidir. Özgeçmiş maddesi, üç satırın bağlantısını ister.

Eksik madde capstone anlatı ekseninde açık söylenir. Vitrin haftası bu listeyi kapatmak içindir. Liste yeşil görünmeden rubrikte anlatı tam puan yazılmaz.

Tamamlanma gününde üç URL'yi tarayıcıda veya git komutuyla açın: README, prova dosyası, resmi sertifika sayfası. Üçü de açılıyorsa madde kapanır. Biri 404 veriyorsa madde açık kalır ve özgeçmişteki ilgili satır çıkarılır. Sertifika sayfasında gördüğünüz kod, notunuzdaki kod alanına ancak o gün kopyalanır. Alan boşsa 'resmi sayfadan doğrula' cümlesi durur. Ezber bir kod, sayfa açılsa bile yazılmaz. Bu kontrol, görüşmeden önceki son geçiştir. Görüşmede kırık bağlantı, rubrikteki anlatı puanını da düşürür çünkü capstone ile özgeçmiş çelişir.

İlan notunuz ayrı bir dosyadadır ve en az üç ilanın dilini söyler. Not, ücret tahmini ve yasal süreç içermez. İçeriyorsa dosya vitrinden çıkar, beceri notu kalır. Böylece kariyer modülü, capstone'un dürüst sınır cümlesiyle aynı tonda biter. Üç ilanın tarihi de notta durur ki eski metin güncel sanılmasın.

```mermaid
stateDiagram-v2
  [*] --> ReadmeAcik
  ReadmeAcik --> ProvaYazildi: "iki soru"
  ProvaYazildi --> ResmiUrl: "sertifika notu"
  ResmiUrl --> Tamam: "baglantilar aciliyor"
```

Nasıl okunur? README açıldıktan sonra iki prova yazılır. Sertifika notu resmi URL taşır. Bağlantılar açılınca durum tamam olur.

![Radar, listenin iddia ettiği eksenleri hatırlatır](../assets/svg/s20-1-radar.svg)

*Şekil. Tamamlanma, radardaki her eksende uzmanlık iddiası değildir. Kanıtı olan eksendir.*

## Uygulama

Üç bayrak birden gerekir.

```python
def tamam_mi(kanit: dict) -> bool:
    return bool(kanit.get("readme_url") and kanit.get("prova") == 2 and kanit.get("resmi_sertifika_url"))
```

`readme_url` açılan capstone sayfasıdır. `prova` tam olarak ikidir. `resmi_sertifika_url` CNCF, HashiCorp veya seçilen bulutun sertifika sayfasıdır. Kod bu sözlükte yoktur.

!!! warning "Sık yapılan hata"

    Kırık bağlantıyı tamam saymak. Açılmayan URL kanıt değildir.

    Prova dosyasına doğrulanmamış sınav kodu yazmak.

!!! tip "Bulutta yapmak"

    Herkese açık git barındırıcısı bu listenin yeridir. Ücretli portfolyo ürünü şart değildir.

## Kontrol

- [ ] Capstone README'si bir yabancıya açılıyor ve bölüm sırası tamam.
- [ ] İki prova dosyasında ölçü alanı var.
- [ ] Sertifika notu resmi URL içeriyor ve sınav kodu uydurulmamış.

## Daha fazlası

Güncel kodu resmi sayfadan doğrulayın.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [HashiCorp sertifika](https://www.hashicorp.com/certification)
