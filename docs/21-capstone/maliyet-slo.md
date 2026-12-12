---
title: "Modül 21.10 — Maliyet ve SLO"
description: "İki yolun hata bütçesini ve birim maliyetini aynı raporda ayırmak."
tags: [capstone, slo, maliyet]
level: ileri
duration: 30 dk
---

# Modül 21.10 — Maliyet ve SLO

!!! abstract "Bu bölümde"

    - Klasik p95 ile RAG ilk token SLO'sunu ayrı yazarsınız.
    - Token ve CPU maliyetini ayrı satır yaparsınız.
    - Bilinmeyen fiyatı sıfır diye kodlamazsınız.

## Neden

Aylık rapor tek satırdı: platform gideri. İçinde boş bir GPU denemesi, asistan tokenı ve ucuz bir CPU skoru vardı. Hangisinin SLO için gerekli olduğu görünmedi. Ayrı satır, hangi yükün büyüdüğünü söyler.

SLO ihlali de tek sayaca yazılıyordu. Skor yolu yavaşlayınca asistan hata bütçesi de eridi. İki bütçe, iki kullanıcı acısına aittir. Biri dolunca diğeri durmak zorunda kalmaz.

## Kavram

Klasik SLO, p95 gecikme ve kritik dilim F1'dir. Örnek gecikme eşiği seksen milisaniyedir. Hata bütçesi, bu eşiğin ayda ne kadar süre aşılabileceğidir. RAG SLO, ilk token süresi, faithfulness ve ret oranıdır. Ret oranının sıfır olması başarı değildir. Kaynak yokken ret, doğru davranıştır.

Maliyet satırları CPU saati, GPU saati, sağlayıcı tokenı ve eval koşusudur. GPU yoksa satır 'yok' yazar, sıfır ücret uydurmaz. Doluluk ve fiyat tarihi bilinmiyorsa birim maliyet 'bilinmiyor' kalır. Göreli başabaş grafiği bu raporun yerine geçmez.

Bütçe tavanı gateway ile aynı anahtardadır. Asistan tavanı dolunca araştırma veya yük testi durur, skor yolu durmaz. Eval tokenı üretim tokenından ayrı sayılır. Aksi halde kapıyı koşturmak, kullanıcı bütçesini yer.

Rapor, capstone sunumunun bir sayfasıdır. Karar cümlesi şöyledir: hangi SLO tutuluyor, hangi maliyet büyüyor, gelecek iterasyonda ne küçülecek. Cümle yoksa sayılar yığındır.

Hata bütçesi tükenince yeni canary açılmaz, mevcut skor yolu ayakta kalır. Bu kural, bütçeyi bir ceza gibi tüm platformu kapatmak için kullanmaz. RAG token tavanı dolunca politika soruları kısa bir meşgul cevabı alır, öncelik skoru üretilmeye devam eder. İki karar runbook'ta ayrı satırdır. Maliyet raporu ay sonunda bu satırlarla karşılaştırılır. Tavan hiç dolmadıysa ve fatura yine büyüdüyse ya tavan yüksektir ya sayaç yanlış etiketlidir. Sayaç düzeltmesi, bir sonraki ayın ilk işidir. Düzeltme yapılmadan yeni GPU talebi yazılmaz.

```mermaid
flowchart LR
  A["Klasik SLO"] --> C["Hata butcesi"]
  B["RAG SLO"] --> D["Token tavani"]
  C --> E["Maliyet satirlari"]
  D --> E
```

Nasıl okunur? Klasik SLO kendi hata bütçesine, RAG SLO kendi token tavanına gider. İkisi maliyet satırlarında yan yana yazılır, tek sayıda birleşmez.

![Pano, SLO'nun canlı halidir](../assets/svg/s21-4-dashboard.svg)

*Şekil. Dört kutu, maliyet raporunun hangi sinyalden beslendiğini gösterir.*

## Uygulama

Rapor, eksik fiyatı sıfır yapmaz.

```python
def satir(ad: str, tutar: float | None) -> dict:
    return {"ad": ad, "tutar": tutar, "biliniyor": tutar is not None}
```

Dört çağrı yeter: cpu, gpu, token, eval. `biliniyor` yanlışsa sunum o satırı 'ölçülmedi' diye okur. SLO sözlüğü ayrıdır ve tutar alanı taşımaz. Gecikme ile ücret aynı anahtarda birleşmez.

!!! warning "Sık yapılan hata"

    İki SLO'yu tek hata bütçesine koymak. Biri ihlal edince diğeri de tükenmiş görünür.

    Bilinmeyen GPU fiyatını sıfır yazmak. Sıfır, ücretsiz demek değildir.

!!! tip "Bulutta yapmak"

    Bulut faturası etiketliyse satırlar hazır gelir. Etiket yoksa yerel JSON aynı ayrımı taşır.

## Kontrol

- [ ] Klasik p95 bütçesi ile RAG token tavanı ayrı.
- [ ] Dört maliyet satırından bilinmeyenler açıkça işaretli.
- [ ] Eval tokenı üretim tokenından ayrı sayılıyor.

## Daha fazlası

Birim maliyetin hesabı Modül 18'deki doluluk formülüyle aynıdır.

- [Prometheus](https://prometheus.io/docs/introduction/overview/)
- [labs/18-vllm](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/18-vllm)
