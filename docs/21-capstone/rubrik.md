---
title: "Modül 21.12 — Rubrik"
description: "Beş eşit eksende puanlayıp seksen puan eşiğiyle tamamlanmayı okumak."
tags: [capstone, rubrik]
level: ileri
duration: 25 dk
---

# Modül 21.12 — Rubrik

!!! abstract "Bu bölümde"

    - Tasarım, otomasyon, güvenilirlik, güvenlik ve anlatıyı yirmişer puan okursunuz.
    - Toplam seksenin tamamlanma eşiği olduğunu yazarsınız.
    - Eksik ekseni sunumda gizlemezsiniz.

## Neden

Bir proje güzel bir demo gösterdi ve 'bitti' dendi. Eval kapısı yoktu, kart yoktu, tatbikat yoktu. Demo, anlatının bir parçasıdır, beş eksenin tamamı değildir. Rubrik, bitişi sayıya bağlar ki tartışma kişisel zevke kalmasın.

Şekil beş ekseni eşit çizer ve seksenin üstünü tamamlanmış sayar. Eşitlik, bir eksende yirmi, diğerinde sıfır alıp ortalamayı şirin göstermeyi zorlaştırır. Dört eksen tam, biri sıfırsa toplam seksen olur ve tek bir eksiğe daha yer kalmaz. Bu aritmetik, zayıf taşı görünür kılar.

## Kavram

Tasarım yirmi puandır. Problem, iki SLO, ADR ve iki yolun ayrımı burada durur. Belge yoksa bu eksen düşük kalır. Otomasyon yirmi puandır. CI kapıları, tekrar koşan eğitim ve GitOps eşitlemesi burada durur. Elle yayın, bu ekseni düşürür.

Güvenilirlik yirmi puandır. Canary, dilim alarmı, PSI'nın eğitim kuyruğuna bağlanması ve tatbikat burada durur. Grafik var, alarm yoksa puan tam değildir. Güvenlik yirmi puandır. Sırların repoda olmaması, maske, şema, rota testi ve kart burada durur. Kart hukuki tavsiye değildir. Exploit anlatısı puan kazandırmaz.

Anlatı yirmi puandır. README sırası, demo, tatbikat notu ve dürüst sınır burada durur. Çalışmayan özelliği gizlemek bu ekseni düşürür. Toplam yüzdür. Tamamlanma, toplamın en az seksen olmasıdır. Öz değerlendirme ile dış okuma aynı rubriği kullanır. İkisi ayrı sayıdaysa kanıt gösterilir, yüksek olan otomatik kazanmaz.

İleri uzantı, çok kiracılık veya agent eklemektir. Uzantı, seksenin yerine geçmez. Çekirdek eksikse uzantı puan taşımaz. Agent eklendiyse trajectory, bütçe ve onay güvenlik ve güvenilirlik ekseninin içine yazılır, altıncı eksen açılmaz.

Öz değerlendirme tablosu her eksenin yanında tek cümlelik kanıt ve tek cümlelik sınır taşır. Sınır boşsa yirmi puan yazılmaz, on altı üstü de yazılmaz. Dış okur aynı tabloyu doldurur. Fark üç puandan büyükse iki taraf kanıt yolunu birlikte açar. Yol açılmıyorsa düşük puan kalır. Toplam seksene bu düzeltmeden sonra bakılır. Düzeltme öncesi seksen, tamamlanma ilan etmez. Agent veya çok kiracılık satırı tablonun altında 'ek' diye durur ve toplama eklenmez. Ek satırı çekirdeği yeşile boyamaz.

```mermaid
flowchart LR
  A["Tasarim 20"] --> F["Toplam"]
  B["Otomasyon 20"] --> F
  C["Guvenilirlik 20"] --> F
  D["Guvenlik 20"] --> F
  E["Anlati 20"] --> F
  F --> G{"En az 80"}
```

Nasıl okunur? Beş eksen yirmişer puanla toplama girer. Toplam en az seksense çalışma tamamlanmış sayılır. Eksenler eşit ağırlıktadır.

![Değerlendirme rubriği](../assets/svg/s21-3-rubrik.svg)

*Şekil. Beş eksen eşit ağırlıklıdır. Seksen ve üzeri tamamlanmış sayılır.*

## Uygulama

Toplam, beş sayının yüzü aşmasına izin vermez.

```python
EKSEN = ("tasarim", "otomasyon", "guvenilirlik", "guvenlik", "anlati")


def toplam(puan: dict) -> int | None:
    degerler = [puan[e] for e in EKSEN]
    if any(d < 0 or d > 20 for d in degerler):
        return None
    return sum(degerler)


def tamam(puan: dict) -> bool:
    sonuc = toplam(puan)
    return sonuc is not None and sonuc >= 80
```

Aralık dışı puan `None` döner ve tamam sayılmaz. Öz değerlendirme dosyası her eksenin bir kanıt cümlesini de taşır. Kanıtsız yirmi puan yazılmaz.

!!! warning "Sık yapılan hata"

    Demo'yu beş eksenin yerine koymak. Anlatı en fazla yirmi puandır.

    Bir ekseni boş bırakıp diğerlerini şişirerek seksen yazmak. Kanıtsız puan, dış okumada düşer.

!!! tip "Bulutta yapmak"

    Puan dosyası depoda durur. Ayrı bir sınav sistemi şart değildir.

## Kontrol

- [ ] Beş eksenin her biri 0 ile 20 arasında ve kanıt cümlesi var.
- [ ] Toplamın seksen eşiği dosyada yazıyor.
- [ ] Agent veya çok kiracılık, çekirdek eksikken puan istemiyor.

## Daha fazlası

Şekil eşiğin görselidir. Ağaç, kanıtların yeridir.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [labs/19-agent](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/19-agent)
