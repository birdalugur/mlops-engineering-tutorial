---
title: "Modül 21.9 — Uyumluluk"
description: "Model kartı, risk notu ve saklama kuralını işletim dosyası olarak yazmak. Hukuki tavsiye değildir."
tags: [capstone, uyumluluk, model-kart]
level: ileri
duration: 30 dk
---

# Modül 21.9 — Uyumluluk

!!! abstract "Bu bölümde"

    - İki yol için ayrı model kartı yazarsınız.
    - Kişisel veri, saklama ve eğitim kopyasını ayırırsınız.
    - Hukuki sonucu dosyanın dışında bırakırsınız.

## Neden

Demo günü bir izleyici, bilet metninin nerede durduğunu sordu. Cevap 'loglarda bir yerde' oldu. Süre, amaç ve bölge yazılmamıştı. Kart olsaydı üç kova bir tabloda dururdu: istek, metrik, eğitim. Capstone bu tabloyu ister.

Başka bir soru, asistanın tıbbi veya hukuki tavsiye verip vermediğiydi. Ürün destek politikası cevaplar. Kart, kapsam dışını yazar. Bu sayfa ve kart hukuki tavsiye değildir. Avukatlık iddiası taşımaz.

## Kavram

Model kartı, amaç, veri, metrik, sınır ve iletişim alanlarını içerir. Klasik modelin kartı etiket dağılımını ve kritik hatırlamayı yazar. RAG kartı, belge kaynaklarını, eval profilini ve ret davranışını yazar. İki kart birleşmez. Birinin sınırı diğerine kopyalanınca yanlış güven oluşur.

Risk notu, yanlış önceliğin kuyruk gecikmesi ve yanlış politika cümlesinin hatalı taahhüt olduğunu söyler. Azaltma, dilim alarmı, kaynak zorunluluğu ve guardrails'tir. Not, bir uygunluk rozeti değildir. İşletim kontrolünün listesidir. AB veya başka bir çerçevedeki sınıf tayini, yetkili metin ve hukuk danışmanlığı ister. Burada tayin yapılmaz.

Saklama, izleme sayfasındaki kovalarla aynıdır. Ham sentetik metin kısa kalır. Metrik uzun kalabilir. Eğitim kopyası ayrı onay ister. Gerçek kişisel veri capstone'da yoktur. Tarayıcı yine de kapıdadır, çünkü kötü bir örnek sonradan eklenebilir.

Güvenlik ekseni bu dosyalara bakar. Dosya ile çalışan sistem çelişirse puan, dosyaya değil çalışan sisteme ve dürüst fark notuna bakar. Çelişkiyi gizlemek puanı düşürür.

Kartın iletişim alanı, soru soracak kişinin ekip kanalını yazar, kişisel telefon yazmaz. Veri alanı, sentetik üreticinin adını ve gerçek dökümün repoda olmadığını söyler. Metrik alanı, hangi eşiğin hangi raporda durduğunu bağlar. Bağlantı kırıkssa kart tamam sayılmaz. İki kartı aynı günde güncellersiniz. Biri eski SLO'yu taşıyorsa demo ile çelişir ve güvenlik puanı, güzel yazılmış olsa bile düşer. Çelişkiyi dipnotta söylemek, gizlemekten iyidir. Dipnot, hangi sayının geçerli olduğunu da seçer. Seçim yoksa okur iki belge arasında kalır.

```mermaid
flowchart LR
  A["Klasik kart"] --> C["Risk notu"]
  B["RAG kart"] --> C
  C --> D["Saklama kovalari"]
  D --> E["Hukuki tavsiye degildir"]
```

Nasıl okunur? İki kart risk notunda buluşur, not saklama kovalarına iner. Son kutu, belgenin hukuki tavsiye olmadığını hatırlatır.

![Güvenlik ekseni, kartın rubrikteki yeridir](../assets/svg/s21-3-rubrik.svg)

*Şekil. Beş eksen eşittir. Uyumluluk dosyası güvenlik puanının parçasıdır.*

## Uygulama

Kart, kapsam dışı cümlesi yoksa tamam sayılmaz.

```python
def kart_tamam(kart: dict) -> bool:
    gerekli = ("amac", "veri", "metrik", "sinir", "hukuki_tavsiye_degil")
    return all(kart.get(k) for k in gerekli) and kart["hukuki_tavsiye_degil"] is True
```

İki yol için işlev iki kez çağrılır. `sinir` alanı, asistanın ödeme başlatmadığını ve öncelik modelinin politika ezberlemediğini yazar. Bölge listesi rota ADR'si ile aynıdır.

!!! warning "Sık yapılan hata"

    Tek kartta iki yolu anlatmak. Sınırlar karışır, eval eşiği silinir.

    Kartı uygunluk belgesi gibi sunmak. Kart, işletim notudur. Hukuki tavsiye değildir.

!!! tip "Bulutta yapmak"

    Dosya depoda markdown kalır. Yönetilen bir envanter aracı şart değildir.

## Kontrol

- [ ] Klasik ve RAG kartları ayrı duruyor.
- [ ] Saklama kovalarının süresi yazıyor.
- [ ] Her kart hukuki tavsiye olmadığını söylüyor.

## Daha fazlası

Risk çerçevesinin güncel adları OWASP sayfasındadır. Bu sayfa hukuki tavsiye değildir.

- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
