---
title: "Modül 15 — Kontrol listesi"
description: "Şablonun tek akışta depo, CI, deney ve yayın iskeleti ürettiğini gözlenen kanıtla tamamlar."
tags: [kontrol, kanıt, iskelet]
level: ileri
duration: 20 dk
---

# Modül 15 — Kontrol listesi

!!! abstract "Bu bölümde"

- Tamamlanmayı dosya listesi, süre kaydı ve sahip alanıyla gözlersiniz.
- Tek akışın elle eklenen parçadan ayrıldığını denetlersiniz.
- Eksik yol varken tamamlandı kutusunun boş kaldığını yazarsınız.

## Neden

Çeyrek kapanışında platform hazır ilan edildi. Slaytta şablon, katalog ve kota vardı. Ertesi gün yeni ekip komutu çalıştırdı. Deney dizini oluşmadı. Yayın girişi başka bir depodan kopyalandı. Süre not edilmedi. İlan, ekran görüntüsüne dayanıyordu. Gözlenen ağaç, ilandan kısaydı. Tamamlanma, izleyenin gördüğü dosyayla ölçülünce ilan ile durum ayrıldı.

Bu listenin bittiği yer tek cümledir. Şablon tek akışta iskelet üretir. Tek akış, bir komutun depo metnini, proje dosyasını, CI iş akışını, deney alanını, eğitim girişini ve yayın girişini birlikte yazmasıdır. Gözlem üç kanıttır. Dosya listesi. Duvar saati kaydı. Sahip alanı. Üçü duruyorsa kutu dolar. Biri eksikse kutu boş kalır. Boş kutu bir başarısızlık ilanı olarak durmaz, eksik yolun notudur.

## Kavram

Dosya listesi altı yolu sayar. README. Proje dosyası. CI iş akışı. Deney dizini. Eğitim girişi. Yayın girişi. Fonksiyon, eksik yolu döndürür. Boş liste, ağacın tam olduğunu söyler. Dolu liste, tamamlandı cümlesini durdurur. Elle eklenen altıncı dosya, komut yeniden çalışınca yine eksikse tek akışa yazılmaz.

Süre kaydı iki satırdır. Kurulum ayrıdır. İskelet üretimi ayrıdır. On beş dakika, üretim satırının üst sınır hedefidir. Kayıt hedefin altında ve dosya listesi boşsa hedef tutmuştur. Kayıt üstündeyse yol haritasına sürtünme maddesi yazılır ve kutu boş kalır. Bu liste, ölçülmemiş süreyi geçmiş saymaz.

Sahip alanı grup adıdır. Kişisel takma ad sahip sayılmaz. Kota ve ağ sınırı kiracı kaydında durur. Destek penceresi, mesai ve gece şiddetini ayırır. Bu üçü güvenilirlik ve kiracılık sayfalarının özetidir. Listede durmalarının nedeni, iskeletin sahipsiz ve tavansız açılmasını tamamlanma saymamaktır.

Açık birleşim seçildiyse kanıt araç logosundan bağımsızdır. Yönetilen hizmet seçildiyse de aynı altı yol veya onların eşdeğer adresleri listelenir. Seçenek değişince kanıt türü değişmez. Dosya, süre ve sahip yerinde kalır. Fiyat ve sürüm numarası bu listede boş kalır. Numara, sürüm tablosundadır. Kanıtın tarihi ve yazan grup da satırdadır. Tarihsiz liste, slaytla aynı boşlukta kalır.

```mermaid
mindmap
  root((Tamamlanma))
    Tek akış
      Depo
      CI dosyası
      Deney alanı
      Eğitim girişi
      Yayın girişi
    Gözlem
      Dosya listesi
      Süre kaydı
      Sahip
    Güvenilirlik
      Kota
      Ağ sınırı
      Destek penceresi
```

Nasıl okunur? Kök tamamlanmadır. Tek akış dalı üretilen yolları, gözlem dalı dosya, süre ve sahibi, güvenilirlik dalı kota ve destek penceresini sayar. Üç dal dolmadan kutu işaretlenmez.

![Kontrol listesinin kurulum seçenekleriyle ilişkisi](../assets/svg/s15-2-build-buy.svg)

*Şekil. Kendin kur, açık birleşim, yönetilen ve uçtan uca ürün aynı kanıta bağlanır. Biten iş, gözlenen iskelettir.*

## Uygulama

Yerel fonksiyon çıktı dizinini tarar ve eksik yolları döndürür. Boş dönüş, dosya kanıtının tam olduğunu söyler. Kubernetes kaydı kanıt adlarını platform ad alanında tutar. Bulut belgesi aynı üç kanıtı hesap etiketine bağlar. Liste yerel dizinde de kapanır. Hesap etiketi isteğe bağlı bir izdir.

=== "Yerel"

    ```python
    from pathlib import Path

    ZORUNLU = (
        "README.md",
        "pyproject.toml",
        ".github/workflows/ci.yml",
        "experiments",
        "src/train.py",
        "serving/app.py",
    )


    def eksikler(kok: Path) -> list[str]:
        return [yol for yol in ZORUNLU if not (kok / yol).exists()]
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: iskelet-kontrol
      namespace: platform
    data:
      tek_akis: "true"
      kanit: |
        dosya-listesi
        sure-kaydi
        sahip
    ```

=== "Bulut"

    ```yaml
    tamamlanma: gozlenen
    tek_akis: true
    kanit:
      - dosya_listesi
      - sure_kaydi
      - sahip
    ```


!!! warning "Sık yapılan hata"

- Slaytı veya ekran görüntüsünü tamamlanma saymak. Kanıt, dosya listesi ve süre kaydıdır.
- Eksik yayın girişini elle ekleyip tek akış kutusunu işaretlemek.

!!! tip "Bulutta yapmak"

Yönetilen projede de aynı üç kanıtı yazın. Dosya yolu veya artefakt adresi, dakika kaydı, grup adı. Saatlik ücret ve ürün sürümü bu kayda girmez. Sürüm gerekiyorsa sürüm tablosundan kopyalayın.

## Kontrol

- [ ] Tek komutun ardından altı yolun listede birlikte durduğunu gördüm.
- [ ] Eksik yol varsa tamamlandı kutusunu boş bıraktım ve yolu not ettim.
- [ ] Süre kaydını kurulum ve iskelet üretimi diye ayırdım. Sahip alanına grup adı yazdım.

## Daha fazlası

- [Copier belgesi](https://copier.readthedocs.io/en/stable/)
- [Backstage yazılım şablonları](https://backstage.io/docs/features/software-templates/)
- [Laboratuvar](lab.md)
