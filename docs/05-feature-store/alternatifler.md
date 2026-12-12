---
title: "Modül 05.5 — Alternatifler"
description: "Tecton, Hopsworks ve bulut özellik depolarını, depo açmama seçeneğiyle birlikte karşılaştırır."
tags: [tecton, hopsworks, secim]
level: orta
duration: "25 dk"
---

# Modül 05.5 — Alternatifler

!!! abstract "Bu bölümde"

    - Her modele ayrı bir özellik deposu kurmanın işletme yükünü görürsünüz.
    - Paylaşılan tanım, çevrimiçi okuma ve yönetilen hizmet kriterlerini yan yana koyarsınız.
    - Depo açılmayacaksa gerekçeyi karar kaydına yazarsınız.

## Neden

Üç model aynı müşteri tablosunu okur. Biri ambar sorgusu, biri dosya, biri yönetilen bir özellik hizmeti kullanır. Üçü de 'son otuz gün harcama' der. Yeni bir ülke eklendiğinde yalnız biri güncellenir. Araç tartışması, tanım dağınıklığının üstünü örter.

Seçim, ürün broşürüyle değil üç soruyla yapılır. Tanım birden fazla model tarafından paylaşılacak mı. Karar anında düşük gecikmeli okuma var mı. Ekip bir kayıt ve materyalizasyon işini işletecek mi. Üçüne de hayırsa depo açılmaz, fonksiyon paylaşılır. Biri evetse depo açılır ve araç bu gereksinime göre seçilir.

## Kavram

Açık kaynak çizgide Feast, tanımı repoda tutar ve depoyu sizin seçtiğiniz çevrimdışı ile çevrimiçi çiftine bağlar. İşletme sizdedir. Bu, laboratuvar ve kendi kümesini kuran ekip için anlaşılır bir sınırdır. Sürüm pin'i tablodadır.

Tecton ve Hopsworks, materyalizasyon, izleme ve çevrimiçi servisi daha bütün bir ürün olarak sunar. Kazanım, işletme yükünün ürüne geçmesidir. Bedel, lisans ve veri yerleşimidir. Avrupa ve Kanada yerleşimi varsa, verinin hangi bölgede materyalize olduğu sözleşmenin parçasıdır. Ürün adı, bölge sorusunu silmez.

Bulutun kendi özellik deposu, aynı sağlayıcıdaki eğitim ve servisle kısadır. Hesap, kimlik ve tablo aynı duvarın içindedir. Duvarın dışına çıkacak bir model varsa, tanım o duvarda kilitlenir. Çok bulut veya kendi kümeniz varsa, repodaki tanım daha taşınabilir bir kaynaktır.

Depo açmamak da bir karardır ve yazılır. Tek toplu model, eğitim ile skor aynı fonksiyonda, çevrimiçi okuma yok. O zaman fonksiyon testi, deponun yerine geçen kapıdır. Karar kaydı, 'ileride lazım olur' cümlesini gerekçe saymaz. Gerekçe, yukarıdaki üç sorunun cevabıdır.

```mermaid
flowchart TD
  A["Tanım paylaşılacak mı"] -->|evet| B["Kayıt aç"]
  A -->|hayır| C["Çevrimiçi okuma var mı"]
  C -->|evet| B
  C -->|hayır| D["Fonksiyonu paylaş"]
```

**Nasıl okunur?** Paylaşılan tanım veya çevrimiçi okuma varsa kayıt açılır. İkisi de yoksa fonksiyon paylaşılır ve ayrı bir depo kurulmaz. İki yol da karar kaydına yazılır.

![Skew noktaları](../assets/svg/s05-2-skew.svg)

*Şekil. Araç değişse de skew, iki tüketicinin tanımı paylaşmadığı yerde oluşur.*


Feast laboratuvarı [Feast](feast.md) sayfasındadır. Karar kaydının biçimi [design doc](../03-sistem-tasarimi/design-doc.md) içindeki ADR düzenidir. Veri yerleşimi gizlilik sayfasının teknik kapısıyla birlikte okunur: [gizlilik](../04-veri/gizlilik.md). Bu karşılaştırma hukuki tavsiye değildir.

## Uygulama

Karar kaydı üç soruyu boş bırakmaz. Üçü de hayırsa araç alanı `yok` olur.

=== "Yerel"

    ```python
    def depo_gerekli(paylasim: bool, cevrimici: bool, ekip_isletebilir: bool) -> str:
        if paylasim or cevrimici:
            if not ekip_isletebilir:
                return "yonetilen"
            return "feast"
        return "yok"
    ```

=== "Kayıt"

    ```yaml
    adr: 0012
    sorun: uc model ayni harcama penceresini ayri sql ile uretiyor
    karar: feast
    secilmeyen: her modelin kendi gece tablosu
    sonuc: tek FeatureView, uc FeatureService
    ```

`depo_gerekli` yönetilen yolu, ekip materyalizasyonu işletmeyecekse seçer. ADR, seçilmeyen gece tablosunu da saklar. Araç adı değişince FeatureView'ın penceresi yeniden yazılmaz, kayıt yeri değişir.

!!! warning "Sık yapılan hata"

    Üç soruya bakmadan bulutun varsayılan özellik deposunu açmak, tek toplu modele bir işletme yüzeyi ekler.

    Veri bölgesini sormadan yönetilen materyalizasyonu seçmek, satırın hangi ülkede çoğaldığını belirsiz bırakır.

!!! tip "Bulutta yapmak"

    Yönetilen hizmet seçildiyse tanımın kaynak kopyası yine repoda durur veya ürünün kendi sürüm kaydına kilitlenir. İki kopya birden serbestçe düzenlenmez. Servis hesabı, çevrimiçi depoyu okur, çevrimdışı yazma ayrı bir roldedir.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Üç sorunun cevabı bir karar kaydında yazıyor.
- [ ] Depo açılmıyorsa paylaşılacak fonksiyonun testi var.
- [ ] Yönetilen seçenekte veri bölgesi ve seçilmeyen yol kayıtlı.

## Daha fazlası

- [Feast belgesi](https://docs.feast.dev/)
- [Hopsworks belgesi](https://docs.hopsworks.ai/)
