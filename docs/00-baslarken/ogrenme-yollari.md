---
title: "Modül 00.2 — Öğrenme yolları"
description: "Hızlı, standart ve tam yolun modül sırası ve haftalık temposu."
tags: [yol, plan]
level: giris
duration: 20 dk
---

# Öğrenme yolları

Üç yol aynı capstone'a çıkar, aynı derinliğe değil. Hızlı yol bir servisi ölçer. Standart yol veriyi ve testi de sisteme katar. Tam yol, başkasının kendi projesini senin platformunda açabildiği yere kadar gider.

!!! abstract "Bu bölümde"
    - Hangi modülün hangi yolda zorunlu olduğu
    - Haftalık temponun nasıl kurulduğu
    - Atlanan modülün capstone'da bırakacağı boşluk

## Neden

"Hepsini sırayla okuyacağım" planı on ikinci haftada dağılır. Dağılan plan, Feature Store'u yarım, izlemeyi hiç bırakır. Yol, atlanacak şeyi bilinçli seçtirir. Atlanan modül design doc'ta bir cümledir: "online özellik yok, batch dosya var, skew riski kabul." Sessiz atlama, sonradan "model bozuldu" diye geri gelir.

## Kavram

Hızlı yol yaklaşık altmış saattir: 00, 01, 02, 03, 06, 07, 09, 10, 12 ve capstone'un çekirdeği. Burada deney izi, bir orkestratör, CI, bir online servis ve bir alarm vardır. Veri versiyonu ve Feature Store yoktur. Bunu yazmadan canlıya çıkma. Çıkacaksan sınır, karttadır.

Standart yol yaklaşık yüz yirmi saattir ve 00-14'ü kapsar. Kalite kapısı, registry alias'ı, canary ve uyum dosyası bu yoldadır. Çoğu üretim rolü bu derinliği sorar.

Tam yol yaklaşık yüz yetmiş saattir. 15-16 platform ve GPU maliyetini, 17-19 prompt, RAG, eval, vLLM ve agent işletimini ekler. 20, sistemi iş başvurusuna çevirir.

```mermaid
gantt
  title Ornek tempo, hafta
  dateFormat YYYY-MM-DD
  section Hizli
  Temel :2026-01-05, 14d
  Hat ve servis :2026-01-19, 21d
  section Tam
  Veri :2026-01-05, 21d
  Platform ve LLM :2026-02-02, 28d
```

Nasıl okunur? Çubuklar örnek takvimdir. Senin haftalık saatin değişirse çubuk uzar, sıra değişmez. Veri, servisten önce gelir.

![Yaşam döngüsünde temel blok](../assets/svg/s00-konum.svg)

*Şekil. Yol seçmek, vurgulu durağı değiştirmez. Vurgu, o hafta okuduğun modüldedir.*

## Uygulama

Bir kâğıda üç sütun çiz: bu hafta, açık lab, capstone'a eklenen dosya. Hızlı yolun ilk haftası şuna benzer.

```text
Hafta 1: 00, 01 ve doctor
Hafta 2: 02 paket + 03 design doc
Hafta 3: 06 MLflow ve 07 DAG
```

Design doc boş şablonla değil, capstone'un destek talebi problemiyle doldurulur. Şablon [templates/ml-design-doc.md](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/ml-design-doc.md) dosyasındadır.

!!! warning "Sık yapılan hata"
    Tam yolu seçip 04'ü "veri sıkıcı" diye atlamak. İkinci hata, gantt'ı taahhüt sanmaktır. Tempo kişiseldir. Sıra değildir.

!!! tip "Bulutta yapmak"
    İşyerinde yalnızca hızlı yola vakit varsa 12. modüldeki alarmı yine yaz. İzlemesiz hızlı yol, demo'dur.

## Kontrol

- [ ] Bir yol seçtim
- [ ] İlk üç haftanın modüllerini yazdım
- [ ] Atlayacaksam design doc'a sınırı yazacağımı biliyorum

## Daha fazlası

- [Nasıl kullanılır](../nasil-kullanilir.md)
- [Capstone](../21-capstone/index.md)
- [Kariyer planı](../20-kariyer/plan.md)
