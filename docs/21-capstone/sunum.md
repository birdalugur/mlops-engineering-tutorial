---
title: "Modül 21.11 — Sunum ve tatbikat"
description: "Demo, mimari ve bilinçli bir arıza tatbikatıyla platformu anlatmak."
tags: [capstone, sunum, tatbikat]
level: ileri
duration: 30 dk
---

# Modül 21.11 — Sunum ve tatbikat

!!! abstract "Bu bölümde"

    - Demo'yu iki yol ve bir kapı üzerine kurarsınız.
    - Tatbikatta panodaki bir alarmı gerçekten üretirsiniz.
    - Anlatıyı rubrik eksenlerine bölersiniz.

## Neden

Sunum, slaytta on araç logosuyla açıldı. İzleyici, biletin nereye gittiğini göremedi. Demo, bir sentetik biletle başlayınca öncelik sınıfı ve kaynaklı cevap aynı ekranda göründü. Logo değil, yol ikna etti.

Tatbikat atlandı. 'Alarm kurulu' cümlesi, alarmın düştüğünü göstermedi. Bilinçli bir PSI kayması veya eval düşüşü, runbook'un çalıştığını kanıtlar. Anlatı ekseni bu kanıta bakar.

## Kavram

Demo üç dakikadır. Birinci dakika mimari: iki kutu, tek kayıt. İkinci dakika mutlu yol: kritik sınıf ve kaynak kimliği. Üçüncü dakika kapı: eşiğin altında yayın durur veya kaynak yoksa ret döner. Uzun bir tur, ölçü cümlesini yer.

Tatbikat bir alarm seçer. Klasik yolda sentetik PSI kayması, RAG yolunda bilerek düşük bir eval raporu. İkisi birden şart değildir. Seçilen alarmın düştüğü saat, kuyruğa giden mesaj ve geri almanın yapılmadığı veya yapıldığı not edilir. Üretim verisi bozulmaz. Sentetik iş biter bitmez geri alınır.

Konuşma rubriğin beş eksenini sırayla söyler: tasarım, otomasyon, güvenilirlik, güvenlik, anlatı. Her eksende bir kanıt ve bir sınır vardır. Sınır gizlenirse soru gelince dağılır. Agent yoksa 'yok' denir ve ADR gösterilir.

Soru provası iki tanedir. Biri drift, biri prompt kapısı. Cevap, sınır, tasarım ve ölçü sırasını izler. Saldırı metni anlatılmaz.

İzleyici sorusu gelince araç adı saymak yerine bir eşiği açarsınız. Örneğin 'faithfulness düşünce hangi dosya birleşmeyi durduruyor' sorusuna CI işinin adı ve son kırmızı koşunun bağlantısıyla cevap verirsiniz. Bağlantı yoksa 'henüz bağlamadım' dersiniz. Bu cümle, uydurma bir yeşil koşudan daha çok puan taşır çünkü anlatı ekseni dürüstlüğü ölçer. Tatbikatı demo'nun içine sıkıştırmayın. Demo mutlu yolu ve bir kapıyı gösterir. Tatbikat ayrı iki dakikadır ve panodaki alarmın saatini okur. İkisini tek videoda eritirseniz saat kaybolur, not da kaybolur.

```mermaid
sequenceDiagram
  participant Iz as "Izleyici"
  participant Demo as "Demo"
  participant Pano as "Pano"
  participant Not as "Tatbikat notu"
  Iz->>Demo: "Sentetik bilet"
  Demo->>Pano: "Sinif ve kaynak"
  Pano->>Not: "Alarm dustu"
  Not-->>Iz: "Geri alma"
```

Nasıl okunur? İzleyici sentetik bilet ister. Demo pano üzerinde sınıf ve kaynak gösterir. Tatbikat notu, alarmın düştüğünü ve geri almayı bağlar.

![Demo'da açık olması gereken panolar](../assets/svg/s21-4-dashboard.svg)

*Şekil. Tatbikat, bu kutulardan birinin alarmını gerçekten üretir.*

## Uygulama

Not, dört alanı boş bırakmaz.

```python
def tatbikat_notu(alarm: str, saat: str, geri_alma: str) -> dict:
    return {"alarm": alarm, "saat": saat, "geri_alma": geri_alma, "veri": "sentetik"}
```

`veri` alanı sentetik kalır. Gerçek müşteri kimliği bu söze girmez. Sunum dosyası bu notun yolunu ve demo senaryosunun üç dakikasını listeler. Eksik alan, anlatı ekseninde açık söylenir.

!!! warning "Sık yapılan hata"

    Tatbikatı slayt cümlesi olarak bırakmak. Alarmın düştüğü saat notta durur.

    Demo'da gerçek müşteri bileti açmak. Sentetik kayıt yeterlidir.

!!! tip "Bulutta yapmak"

    Demo yerel kümede veya kayıtlı bir videoda yapılır. Canlı bulut hesabı sunum şartı değildir.

## Kontrol

- [ ] Demo iki yolu ve bir kapıyı gösteriyor.
- [ ] Tatbikat notunda alarm adı, saat ve geri alma var.
- [ ] Konuşma beş eksenin her birinde bir sınır söylüyor.

## Daha fazlası

Rubrik bir sonraki sayfada puanı sayıya bağlar.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [Prometheus](https://prometheus.io/docs/introduction/overview/)
