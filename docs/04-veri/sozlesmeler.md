---
title: "Modül 04.4 — Veri sözleşmeleri"
description: "Üreten ekip ile model arasındaki sütun, tazelik ve sahip ilanını sınanabilir bir sözleşmeye çevirir."
tags: [sozlesme, sla, sahiplik]
level: temel
duration: "25 dk"
---

# Modül 04.4 — Veri sözleşmeleri

!!! abstract "Bu bölümde"

    - Sütun adının aynı kalıp anlamın değiştiği gün modeli nasıl kırdığını görürsünüz.
    - Sözleşmede tür, tazelik, sahip ve değişiklik kuralını yazarsınız.
    - İhlali model skorundan önce, üretici ile tüketici arasında bir olay yaparsınız.

## Neden

Veri ekibi `tutar` sütununu kuruştan liraya çevirir, adı aynı bırakır. Model bir gecede yüz kat büyük değer görür ve herkesi riskli sayar. Sohbette 'haber vermiştik' denir. Model tarafında ilan yoktur, tazelik sözü yoktur, sahip adı yoktur. Değişiklik bir sürüm değil, sessiz bir kırımdır.

Sözleşme bu ilanı dosya yapar. Üretici sütunun türünü, birimini, tazeliğini ve değişiklik biçimini yazar. Tüketici modeli bu dosyaya bağlar. Dosya değişmeden anlam değişirse kapı kırmızıdır. Değişiklik gerekiyorsa yeni sürüm açılır ve model bilerek güncellenir.

## Kavram

Sözleşme bir arayüzdür. Arayüzün alanları ad, tür, birim, boş olabilirlik, tazelik ve sahip takımıdır. Tazelik, satırın karar anından ne kadar eski olabileceğidir. Sahip, kural kırıldığında aranacak ekiptir. Sahipsiz sütun, kimsenin kapısı değildir.

Değişiklik kuralı sözleşmenin yarısıdır. Uyumlu ekleme, eski tüketiciyi bozmayan yeni sütundur. Kırıcı değişiklik, tür, birim veya ad değişimidir. Kırıcı değişiklik yeni sürüm ister. Eski sürüm, ilan edilen süre boyunca durur. Süre, iki ekibin SLO'sudur (hizmet düzeyi hedefi): üretici o süre boyunca eski anlamı korur.

Sözleşme testi, üreticinin kendi çıkışında çalışır. Model eğitimi ikinci bir kez aynı kuralları okur. İki kapı aynı dosyayı kullanır. Üreticide yeşil, tüketicide kırmızı ise dosya iki yerde kopyalanmış demektir. Tek dosya, tek kaynaktır.

İhlal bir olaydır. Olay, sütun adı, ölçülen değer, eşik ve sahip taşır. Model ekibi skoru yorumlamadan önce olayın açık olup olmadığına bakar. Açık olay varken yapılan yayın, bilinen bozuk girdiye model sürmektir.

```mermaid
sequenceDiagram
  participant Ureten as "Üretici"
  participant Sozlesme as "Sözleşme"
  participant Kapı as "Kalite kapısı"
  participant Model as "Model ekibi"
  Ureten->>Sozlesme: "sürüm ilanı"
  Ureten->>Kapı: "çıkış tablosu"
  Kapı->>Sozlesme: "kural oku"
  Kapı-->>Model: "geçti veya olay"
```

**Nasıl okunur?** Üretici yeni bir sözleşme sürümü ilan eder ve çıkış tablosunu kapıya verir. Kapı kuralları sözleşmeden okur. Model ekibi skor üretmeden önce geçti ya da olay cevabını görür.

![Veri sorunları piramidi](../assets/svg/s04-3-veri-piramidi.svg)

*Şekil. Sözleşme ihlali, piramidin tabanındaki şema ve birim kırılmalarına aittir.*


Kapının teknik hali [kalite](kalite.md) sayfasındadır. Özellik düzeyindeki sahip, [Feature Store sahipliği](../05-feature-store/sahiplik.md) ile devam eder. Hukuki bir veri işleme sözleşmesi bu dosyanın konusu değildir; burada teknik arayüz yazılır.

## Uygulama

Sözleşme, birimi ve sahibi boş bırakmaz. Tüketici, ilan edilen birimden başkasını kabul etmez.

=== "Yerel"

    ```python
    from pydantic import BaseModel, Field


    class SutunSozlesmesi(BaseModel):
        ad: str
        tur: str
        birim: str = Field(min_length=1)
        sahip: str = Field(min_length=3)
        tazelik_dakika: int = Field(ge=0)
        kirici: bool = False
    ```

=== "Kayıt"

    ```yaml
    sozlesme: odeme-islem@3
    sutunlar:
      - ad: tutar
        tur: double
        birim: lira
        sahip: odeme-veri
        tazelik_dakika: 5
        kirici: false
    uyumluluk_suresi_gun: 30
    ```

`odeme-islem@3` üçüncü kırıcı olmayan ilandır. Birim kuruştan liraya dönecekse `kirici: true` yeni bir numara ister ve eski numara otuz gün durur. Model, numara değişmeden eğitim kümesini yenilemez.

!!! warning "Sık yapılan hata"

    Birim değişimini ad aynı kaldığı için uyumlu saymak, modeli yüz katlık bir ölçek kaymasına sokar.

    Sözleşmeyi wiki sayfasında tutup kapının başka bir kopyayı okuması, üretici yeşilken tüketiciyi kör bırakır.

!!! tip "Bulutta yapmak"

    Katalog aracı sözleşmeyi arayüz olarak gösterebilir. Eğitim işi yine de repodaki dosyanın özetini parametre alır. Katalog ile dosya ayrışırsa kaynak dosyadır. Sahip alanı, olay biletinin atandığı gruptur.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Her sütunda birim, sahip ve tazelik yazıyor.
- [ ] Kırıcı değişiklik yeni sürüm numarası açıyor ve eski sürüm ilan edilen süre kadar duruyor.
- [ ] Kalite kapısı kuralları sözleşme dosyasından okuyor.

## Daha fazlası

- [OpenLineage belgesi](https://openlineage.io/docs/)
- [Great Expectations belgesi](https://docs.greatexpectations.io/)
