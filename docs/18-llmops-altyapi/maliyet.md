---
title: "Modül 18.8 — Maliyet"
description: "Token başına maliyeti GPU saati ve doluluk ile karşılaştırıp başabaş noktasını yazmak."
tags: [llmops, maliyet, finops]
level: ileri
duration: 30 dk
---

# Modül 18.8 — Maliyet

!!! abstract "Bu bölümde"

    - Birim maliyeti token ve GPU saati cinsinden yazarsınız.
    - Başabaş hesabını doluluk varsayımıyla birlikte koyarsınız.
    - Göreli grafiği fiyat listesi sanmazsınız.

## Neden

Ay kapandı, asistan faturası iki kalemde geldi: sağlayıcı tokenı ve boş bekleyen bir GPU. İkisi de 'model maliyeti' diye tek satırda toplanmıştı. Boş GPU, düşük trafikte kendi barındırmanın sabit yüküdür. Token kalemi, trafikle yürür. Tek satır, hangi yükün hangi kararı değiştireceğini gizledi.

Şekil, göreli aylık çubuklar gösterir: düşük trafik API, orta API, yüksek API ve kendi GPU. Dipnot, başabaşın GPU saati ve doluluğa bağlı olduğunu söyler. Bu sayfa dolar yazmaz. Sizin bölgenizdeki saat fiyatı ve ölçtüğünüz token hızı hesabın girdisidir. Grafiği fiyat listesi sanmak, yanlış bölgede yanlış karar üretir.

## Kavram

Token başına maliyet, girdi ve çıktı fiyatının kullanımla çarpımıdır. Sağlayıcı bu fiyatı yayınlar. Sizin iziniz gerçek girdi ve çıktı sayısını verir. İkisi çarpılınca ekip bazında gider çıkar. Önbellek isabeti, satın alınmayan token olarak aynı raporda durur. İsabeti düşen bir damga değişimi, ertesi günkü faturayı açıklar.

GPU saati, kartın ayakta durduğu süredir. Doluluk, o sürenin ne kadarında yararlı token üretildiğidir. Düşük dolulukta saat fiyatı az tokena bölünür ve birim maliyet şişer. Yüksek dolulukta sabit saat, token başına incelir. Başabaş, kendi barındırmanın birim maliyeti ile API birim maliyetinin eşitlendiği trafik noktasıdır. Nokta, tek bir evrensel sayı değildir.

Hesap üç senaryo yazar: düşük, beklenen, yüksek. Her senaryoda TTFT SLO'su hâlâ tutulur. Maliyet için SLO'yu delmek, ucuz ama kullanılamaz bir servis üretir. Yedek rota ve eval koşuları da token yakar. Onları üretim trafiğinin dışındaki bir kalemde göstermek, birim maliyeti şişiren gizli yükü görünür kılar.

FinOps, bu sayıları ekip bütçesine bağlamaktır. Aylık tavan ve uyarı eşiği gateway ile aynıdır. Taşma, yeni işin durması veya daha küçük modele inmesi olarak önceden yazılır. Sürpriz taşma, ay sonunda tartışılır ve o tartışma kapasite artırmaz. Destek platformunda klasik modelin CPU maliyeti ayrı satırdır. GPU satırına karışmaz.

```mermaid
flowchart LR
  A["Token izi"] --> B["API birim"]
  C["GPU saati"] --> D["Doluluk"]
  D --> E["Kendi birim"]
  B --> F["Basabas notu"]
  E --> F
```

Nasıl okunur? Token izi API birim maliyetini, GPU saati dolulukla kendi birim maliyeti üretir. İkisi başabaş notunda yan yana durur.

![API ve kendi barındırma göreli maliyeti](../assets/svg/s18-4-breakeven.svg)

*Şekil. Çubuklar görelidir. Başabaş, GPU saati ve doluluğa bağlıdır.*

## Uygulama

Birim hesap, fiyatları parametre alır. Fonksiyon fiyat uydurmaz.

```python
def birim(token: int, gpu_saat: float, saat_fiyati: float, doluluk: float) -> float | None:
    if token < 1 or doluluk <= 0:
        return None
    return (gpu_saat * saat_fiyati) / (token * doluluk)
```

`saat_fiyati` bölgenizin güncel liste fiyatından gelir ve rapora tarih olarak yazılır. `None` dönüş, eksik girdiyi sıfır maliyet sanmamak içindir. Rapor üç senaryoyu ve SLO notunu aynı sayfada tutar. Karar, tek çubuğun en kısa olmasıyla değil, SLO tutan senaryonun birimiyle verilir.

!!! warning "Sık yapılan hata"

    Göreli çubuğu fatura sanmak. Çubuk, sizin saat fiyatınızı ve doluluğunuzu içermez.

    Boş GPU saatini token maliyetinin içine gizlice gömmek. Sabit yük ile değişken yük ayrı satırdır.

!!! tip "Bulutta yapmak"

    Bulut faturası kalemleri hazır gelir. Hangi kalemin asistan, hangisinin eval koşusu olduğu sizin etiketlemenize bağlıdır. Etiketsiz fatura, başabaş hesabına giremez.

## Kontrol

- [ ] API birim maliyeti ile GPU birim maliyeti ayrı satırda.
- [ ] Doluluk ve saat fiyatının tarihi raporda yazıyor.
- [ ] Üç senaryoda TTFT SLO'su hâlâ belirtilmiş.

## Daha fazlası

Hesap, Modül 16 FinOps disipliniyle aynı etiketi kullanır.

- [vLLM 0.35.0](https://docs.vllm.ai/en/v0.35.0/)
- [LiteLLM](https://docs.litellm.ai/docs/)
