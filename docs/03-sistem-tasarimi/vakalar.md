---
title: "Modül 03.9 — Vaka çalışmaları"
description: "Öneri, dolandırıcılık, talep tahmini ve belge aramasını aynı tasarım sorularıyla yan yana okur."
tags: [vaka, oneri, dolandiricilik, rag]
level: temel
duration: "35 dk"
---

# Modül 03.9 — Vaka çalışmaları

!!! abstract "Bu bölümde"

    - Dört işin neden dört farklı desen ve metrik istediğini aynı soru listesiyle görürsünüz.
    - Her vaka için tazelik, etiket gecikmesi, koruma metriği ve maliyeti çıkarırsınız.
    - Kendi işinizi bu dört kalıptan birine yaslayıp eksik kalan soruyu işaretlersiniz.

## Neden

Aynı şirket dört model ister ve dördüne de çevrimiçi skor servisi kurulur. Talep tahmini günde bir karar verir, belge araması ise her sorguda bir bağlam seçer. Ortak servis, talep işini pahalı, arama işini yavaşlatır. Ekipler 'biz de modeliz' diye aynı SLO'yu kopyalamıştır.

Vaka çalışması, kopyalamadan önce soruları tekrarlatır. Karar ne zaman verilir, etiket ne zaman gelir, yanlış kararın bedeli nedir, hangi metrik korumadır, hesap nereye gider. Dört iş bu sorulara dört cevap verir. Sizin işiniz de aynı soruları boş bırakmadan yanıtlar.

## Kavram

Öneri, kullanıcının bir sonraki etkileşimini sıralar. Etiket, tıklama veya satın alma olarak saatler içinde gelebilir. Geri besleme güçlüdür: gösterilmeyen ürün öğrenilemez. Melez desen yaygındır. Aday kümesi toplu, sıra çevrimiçi üretilir. Koruma metriği, marj veya şikayet oranıdır. Birincil metrik tıklama tek başına bırakılmaz.

Dolandırıcılık, işlem anında onay veya red ister. Tazelik saniye düzeyindedir, desen çevrimiçidir. Etiket geç gelebilir; olgunlaşma süresi yazılır. Yanlış negatif ile yanlış pozitifin bedeli ayrıdır. Koruma metriği, meşru işlemin gereksiz reddidir. Özellik, karar anından sonraki bilgiyi taşıyamaz.

Talep tahmini, mağaza ve gün için bir sayı üretir. Karar penceresi uzundur, desen topludur. İşlemci çoğu zaman yeter. Metrik, hata miktarının iş birimine çevrilmiş halidir. Stok maliyeti ile elde kalma maliyeti simetrik olmayabilir. Bu asimetri, tek bir hata karesinin altında gizlenir ve ayrıca yazılır.

Belge araması, sorgunun yanına konacak parçaları seçer. Çevrimdışı metrik, doğru parçanın ilk beş içinde olup olmadığıdır. Çevrimiçi metrik, kullanıcının cevabı kabul etmesidir. Gecikme bütçesi, arama ile üretimi birlikte taşır. Maliyet, gömme dizininin belleği ve üretim çağrısının birim fiyatıdır. Bu vaka, üretken sistemin değerlendirmesine köprü olur; burada yalnız kararın yeri ve metriği yazılır.

```mermaid
sequenceDiagram
  participant Is as "İş kararı"
  participant Tasarim as "Tasarım soruları"
  participant Desen as "Desen"
  participant Koruma as "Koruma metriği"
  Is->>Tasarim: "tazelik ve etiket"
  Tasarim->>Desen: "toplu, çevrimiçi veya melez"
  Desen->>Koruma: "bozulmaması gereken sınır"
  Koruma-->>Is: "yayın kuralı"
```

**Nasıl okunur?** Her iş aynı soru dizisine girer. Cevap bir desen ve bir koruma metriği üretir. Yayın kuralı, desenin skorundan önce korumanın bantta kalmasını ister.

![Metrik hunisi](../assets/svg/s03-2-metrik-hunisi.svg)

*Şekil. Dört vaka da aynı huniyi kullanır; değişen, huninin üstündeki iş sonucudur.*


Soruların kaynak sayfaları [problem çerçeveleme](problem-cerceveleme.md), [mimari desenler](mimari-desenler.md) ve [metrikler](metrikler.md) dosyalarıdır. Belge aramasının işletmesi üretken sistem modüllerine kalır. Bu sayfa o modüllerin öncesinde, kararın yerini sabitler.

## Uygulama

Dört vaka aynı şemaya oturur. Eksik alan, o işin tasarımının açık sorusudur.

=== "Yerel"

    ```python
    from pydantic import BaseModel, Field


    class Vaka(BaseModel):
        ad: str
        desen: str
        etiket_gecikme: str
        birincil: str
        koruma: str = Field(min_length=3)
    ```

=== "Kayıt"

    ```yaml
    vakalar:
      - ad: oneri
        desen: melez
        etiket_gecikme: saat
        birincil: donusum
        koruma: marj
      - ad: dolandiricilik
        desen: cevrimici
        etiket_gecikme: 14g
        birincil: yakalama_tutari
        koruma: gereksiz_red
      - ad: talep
        desen: toplu
        etiket_gecikme: 1g
        birincil: stok_sapmasi
        koruma: elde_kalma
      - ad: belge
        desen: cevrimici
        etiket_gecikme: geri_bildirim
        birincil: kabul
        koruma: p99_ms
    ```

Kendi işinizi beşinci satır olarak ekleyin. `koruma` boşsa model kodu yazılmaz. Satır, [design doc](design-doc.md) içindeki vaka bölümüne aynen taşınır.

!!! warning "Sık yapılan hata"

    Dört işe aynı SLO ve aynı çevrimiçi servisi kopyalamak, günlük kararı saniyelik bütçeye zorlar.

    Öneride tıklamayı tek başına birincil yapmak, marjı korumasız bırakır ve ucuz ürünleri öne iter.

!!! tip "Bulutta yapmak"

    Vaka satırı, kullanılacak yönetilen hizmeti seçtirir. Toplu talep bir zamanlanmış iş, çevrimiçi dolandırıcılık bir servis, belge araması bir dizin artı üretim çağrısıdır. Hizmet kataloğu satırdan sonra açılır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Dört vakanın desen, etiket gecikmesi, birincil ve koruma alanları dolu.
- [ ] Kendi işiniz beşinci satır olarak aynı şemada yazılmış.
- [ ] Koruma alanı boş olan hiçbir satır için model kodu açılmamış.

## Daha fazlası

- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
- [Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)
