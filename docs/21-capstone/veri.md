---
title: "Modül 21.3 — Veri hattı"
description: "Sentetik destek biletini sürümlemek, kalite kapısından geçirmek ve indeks kaynağından ayırmak."
tags: [capstone, veri, dvc]
level: ileri
duration: 30 dk
---

# Modül 21.3 — Veri hattı

!!! abstract "Bu bölümde"

    - Bilet tablosu ile bilgi tabanı belgesini ayrı sürümlerlersiniz.
    - Kalite kapısını şema ve kişisel veri taramasına bağlarsınız.
    - Sentetik veriyi gerçek dökümün yerine koyarsınız.

## Neden

Eğitim dosyasına bir temsilci gerçek bir müşteri e-postasını yapıştırdı. Model o adresi ezberledi, demo günü cevapta göründü. Kalite kapısı e-posta kalıbını reddetseydi dosya birleşmezdi. Capstone verisi sentetiktir. Gerçek döküm bu depoya girmez.

Aynı hafta politika sayfası eğitim CSV'sine kopyalandı. Sayfa değişince model eski süreyi söylemeye devam etti, indeks ise günceldi. İki kaynak çelişti. Bilet tablosu öncelik modeli içindir. Politika belgesi RAG içindir. Aynı dosyada birleşmezler.

## Kavram

Bilet tablosunun şeması sabittir: kimlik, açılış zamanı, kanal, metin, öncelik etiketi. Etiket dört sınıftan biridir. Eksik etiket eğitim setine girmez. Zaman damgası, sızıntıyı kesmek için özelliklerin yalnızca o andan öncesini kullanmasını sağlar. DVC veya eşdeğer bir sürüm, dosya hash'ini commit'e bağlar.

Kalite kapısı satır sayısı, boş oran, etiket dağılımı ve kişisel veri kalıbını tarar. Eşik aşılırsa iş kırmızı biter. Dağılım raporu M2 kanıtıdır. Bilgi tabanı ayrı bir dizindedir. Her belgenin sürümü ve hash'i vardır. Belge değişince indeks işi tetiklenir, eğitim işi tetiklenmez.

Eğitim, doğrulama ve test zamanla ayrılır. Gelecek bilet, geçmiş modele sızmaz. Test seti eşik hesabında bir kez kullanılır, eşik ayarlamak için tekrar tekrar okunmaz. Ayar, doğrulama dilimindedir.

Saklama notu, sentetik verinin üretildiğini ve gerçek müşteri içermediğini yazar. Bu not hukuki tavsiye değildir. İşletim karşılığı, tarayıcının kırmızı yanmasıdır.

Üretim hattı, hash'i commit'te durmayan dosyayı okumaz. Bu kural, dizüstü makinedeki 'son.csv' kopyasını eğitimin dışında bırakır. Yeni sentetik örnek eklemek de bir sürümdür. Ekleyen kişi, etiket dağılımının nasıl değiştiğini kalite raporuna bir cümle yazar. Cümle yoksa kapı, dağılım sıçramasını kişisel veri kadar ciddiye alır ve işi durdurur. Bilgi tabanı belgesinde madde numarası değiştiyse hash değişir ve indeks kuyruğu dolar. Eğitim CSV'sinin satır sayısı aynı kalır. İki sayının birlikte artması, politika metninin yeniden eğitim etiketine sızdığını gösterir ve M2 kanıtı başarısız olur.

```mermaid
flowchart LR
  A["Sentetik bilet"] --> B["Sema"]
  B --> C["Kisisel veri tarama"]
  C --> D["Surum"]
  E["Politika belgesi"] --> F["Belge hashi"]
  F --> G["Indeks isi"]
```

Nasıl okunur? Sentetik bilet şema ve taramadan geçerek sürümlenir. Politika belgesi ayrı hash ile indeks işine gider. İki ok birleşmez.

![M2 veri taşı, sonraki taşların zeminidir](../assets/svg/s21-2-milestone.svg)

*Şekil. Veri kalitesi atlanırsa model taşı rubrikte zayıf görünür.*

## Uygulama

Tarayıcı, e-posta kalıbı görürse dosyayı reddeder.

```python
import re

EPOSTA = re.compile(r"[^\s]+@[^\s]+")


def temiz_mi(metin: str) -> bool:
    return EPOSTA.search(metin) is None
```

Kalıp kasıtlı olarak geniştir. Şüpheli satır eğitime girmez. Bilgi tabanı belgesi bu işlevden de geçer. Hash'i değişen belge indeks kuyruğuna yazılır, eğitim CSV'sine eklenmez.

!!! warning "Sık yapılan hata"

    Gerçek bilet dökümünü repoya koymak. Sentetik üretim bu capstone için yeterlidir.

    Politika sayfasını eğitim etiketine kopyalamak. Sayfa, indeksin kaynağıdır.

!!! tip "Bulutta yapmak"

    Sürümleme aracı yerel depoda çalışır. Yönetilen bir nesne deposu şart değildir.

## Kontrol

- [ ] Bilet şeması ve belge dizini ayrı.
- [ ] E-posta kalıbı içeren satır kapıda reddediliyor.
- [ ] Belge hash'i değişince indeks işi tetikleniyor, eğitim işi tetiklenmiyor.

## Daha fazlası

Veri sürümleme aracı DVC belgesindedir. Ağaç capstone dizinindedir.

- [DVC](https://dvc.org/doc)
- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
