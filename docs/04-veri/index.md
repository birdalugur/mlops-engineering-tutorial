---
title: "Modül 04 — Veri Yönetimi"
description: "Veriyi sürümler, kalite kapısından geçirir ve eğitim kümesinin kökenini izlenebilir kılar."
tags: [veri, dvc, kalite, sozlesme]
level: temel
duration: "20 dk"
---

# Modül 04 — Veri Yönetimi

!!! abstract "Bu bölümde"

    - Dün çalışan bir eğitimin bugün neden başka bir tabloyu okuduğunu görürsünüz.
    - Sürüm, kalite kapısı, sözleşme ve bölme kararının aynı hattı kurduğunu öğrenirsiniz.
    - Bir değişiklik kapıda durmazsa modülün kapanmadığını baştan kabul edersiniz.

## Neden

Gece eğitimi yeşil biter, F1 üç puan düşer. Kimse kodu değiştirmemiştir. Kaynak tabloda bir sütun yüzde olarak gelmeye başlamış, boş müşteri kimlikleri dolmuş, etiket penceresi bir gün kaymıştır. Eğitim işi 'en güncel dosya' yolunu okuduğu için hangi satırın skoru bozduğu da kayıt dışıdır.

Veri yönetimi, kodda kurduğumuz sözleşmeyi tabloya taşır. Her eğitim kümesinin bir sürümü, bir şeması, bir kalite sonucu ve bir bölme kuralı vardır. Değişiklik bu kapılardan birine takılır. Takılmazsa skor farkı modele aitmiş gibi yorumlanır. Bu modül o yanlış yorumu kapatır.

## Kavram

Eğitim verisi bir artefakttır. Artefaktın kimliği, içeriğin özeti ve onu üreten işin kimliğidir. Dosya adı kimlik değildir. 'son.csv' her gün başka bir bayttır. Kimlik, içeriğe göre hesaplanır ve deney kaydına yazılır.

Kalite, kimliğin yanında duran bir kapıdır. Şema, boşluk oranı, değer aralığı ve beklenmedik kategori bu kapının kurallarıdır. Kural kırılırsa eğitim başlamaz. Başlayan bir eğitim, kuralı geçmiş bir sürüme bağlıdır. Böylece skor, bilinen bir kümenin üstündedir.

Sözleşme, üreten ekip ile tüketen model arasındaki ilandır. Sütun adı, tür, tazelik ve sahip yazılır. İlan değişecekse model tarafı bunu sürüm olarak görür. Sessiz değişim, skew'in veri katmanındaki halidir. Training-serving skew kavramı sistem tasarımında açıldı; burada kapı olarak uygulanır.

Bölme ve etiket, aynı artefaktın dürüstlük kurallarıdır. Zaman serisinde rastgele satır bölmek, geleceği eğitime sızdırır. Geç gelen etiket, olgunlaşmadan negatife yazılırsa seyrek olay silinir. Gizlilik ise bu artefaktın kimlik bilgisini eğitim kümesine taşımamasını ister. Dört kural da sürümle birlikte saklanır.

```mermaid
flowchart LR
  A["Kaynak"] --> B["Sürüm"]
  B --> C["Kalite kapısı"]
  C --> D["Bölme"]
  D --> E["Eğitim kümesi"]
  E --> F["Deney kaydı"]
```

**Nasıl okunur?** Kaynak önce sürümlenir, sonra kalite kapısından geçer ve bölme kuralıyla eğitim kümesi olur. Deney kaydı, kümenin kimliğini skorun yanına yazar.

![Modül 04 kapak görseli](../assets/svg/s04-banner.svg)

*Şekil. Veri yönetimi, kaynağı sürüm ve kalite kapısından geçirerek eğitim kümesine bağlar.*

![Modülün kurstaki yeri](../assets/svg/s04-konum.svg)

*Şekil. Modül 04, sistem tasarımından sonra ve Feature Store öncesinde durur.*

![Veri sızıntısı zaman çizelgesi](../assets/svg/s04-1-leakage.svg)

*Şekil. Karar anından sonraki bilginin eğitim satırına girmesi, sızıntının zaman çizelgesindeki yeridir.*


Parçalar [ingestion](ingestion.md), [versiyonlama](versiyonlama.md), [kalite](kalite.md), [sözleşmeler](sozlesmeler.md) ve [bölme](bolme.md) sayfalarındadır. Kapanış [kontrol listesinde](kontrol-listesi.md), uygulama [lab](lab.md) dosyasındadır. Terimler [sözlükte](../ek/sozluk.md) durur.

## Uygulama

Küme kimliği, dosya baytlarının özetidir. Özet yoksa eğitim başlamaz.

=== "Yerel"

    ```python
    import hashlib
    from pathlib import Path


    def kume_kimligi(yol: Path) -> str:
        ozet = hashlib.sha256()
        with yol.open("rb") as akis:
            for blok in iter(lambda: akis.read(1 << 20), b""):
                ozet.update(blok)
        return ozet.hexdigest()
    ```

=== "Kayıt"

    ```yaml
    egitim_kumesi:
      kimlik_alani: sha256
      kalite_kapisi: zorunlu
      bolme: zaman
    ```

Kimlik, deney kaydına parametre olarak yazılır. Aynı kod iki farklı özette çalıştıysa skorlar karşılaştırılmaz. Kapı sonucu da aynı kaydın yanına eklenir.

!!! warning "Sık yapılan hata"

    'en-guncel' dosya adını kimlik sanmak, dünkü skorun hangi baytlarla üretildiğini siler.

    Kalite kuralı kırmızıysa eğitimi uyarıyla devam ettirmek, bozuk sütunu modele ait bir gerileme gibi gösterir.

!!! tip "Bulutta yapmak"

    Özet, nesne deposundaki nesnenin kendi özetiyle aynı algoritmayı kullanır. Yönetilen bir katalog bu özete etiket basabilir. Katalog yoksa da kimlik dosyanın yanındaki manifestoda durur. Eğitim işi manifestoyu okumadan kovadaki son nesneyi almaz.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Eğitim kümesinin sha256 kimliği deney kaydında görünüyor.
- [ ] Kalite kapısı kırmızıysa eğitim süreci açılmıyor.
- [ ] Bölme kuralı zaman veya grup olarak manifestoda yazıyor.

## Daha fazlası

- [DVC belgesi](https://dvc.org/doc)
- [Parquet belgesi](https://parquet.apache.org/docs/)
