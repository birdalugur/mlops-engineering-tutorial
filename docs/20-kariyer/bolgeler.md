---
title: "Modül 20.2 — Bölgesel notlar"
description: "Hollanda, Almanya, Kuzey Avrupa, İrlanda, Birleşik Krallık ve Kanada ilanlarında tekrar eden dil ve beceri notları."
tags: [kariyer, bolge, ilan]
level: giris
duration: 25 dk
---

# Modül 20.2 — Bölgesel notlar

!!! abstract "Bu bölümde"

    - İlanın çalışma dilini ve araç tekrarını okursunuz.
    - Bölgeyi tek bir maaş veya kolaylık hikâyesine indirgemezsiniz.
    - Yasal süreç sorusunu bu kursun dışında bırakırsınız.

## Neden

Aday, tek bir şehir listesini 'doğru pazar' sandı ve ilanları okumadan özgeçmişi o şehre göre süsledi. Görüşmede ekip tamamen İngilizce çalışıyordu, özgeçmiş ise başka bir piyasadaki araç kısaltmalarıyla doluydu. Bölge notu, süs değil okuma listesidir.

Bu sayfa çalışma izni, oturma veya göç adımı vermez. Verdiği, hedeflediğiniz şehirlerde ilanların hangi dille yazıldığı ve hangi beceriyi sık andığıdır. Güncel metin, şirketin kendi kariyer sayfasındadır. Buradaki cümleler 2026 başı için yön duygusudur ve ilanın yerine geçmez.

## Kavram

Hollanda ilanlarında İngilizce sık görülür. Amsterdam, Rotterdam ve Eindhoven ürün ve platform ekiplerinde MLOps ile Kubernetes birlikte anılabilir. Almanca bilmek bazı Almanya ilanlarında artıdır. Berlin ve Münih örneklerinde platform mühendisliği ile model hattı aynı ekipte veya komşu ekiplerde durur. İsveç, Finlandiya ve Estonya ürün şirketlerinde İngilizce çalışma dili yaygındır. İskandinav ilanları çoğu zaman yazılım mühendisliği temeline LLM maddesini ekler.

İrlanda ilanlarında çok uluslu teknoloji ofislerinin İngilizce metinleri görülür. Birleşik Krallık'ta Londra yoğun olmakla birlikte uzaktan yazılmış roller de çıkar. Kanada'da Toronto, Montreal ve Vancouver sık anılır. Montreal çevresinde Fransızca bir ilan çıkabilir. İngilizce ilan da boldur. Her ülkede kamu, finans ve ürün şirketi farklı regülasyon kelimesi kullanır. Kelimeyi ilandan kopyalayıp anlamadan özgeçmişe yazmak, görüşmede dağılır.

Araç vurgusu şekille öğreticidir: Python, Docker, Kubernetes, CI/CD, bulut, LLM. Çubuklar anket değildir, müfredat önceliğidir. Kendi taramanızda sıra değişebilir. Değişirse capstone'un derin eksenini o sıraya göre anlatırsınız. Örneğin bir ilan küme operatörü istiyorsa yayın ve GitOps sayfanız öne çıkar. Başka bir ilan eval istiyorsa RAG kapınız öne çıkar.

Ücret, yan hak ve çalışma biçimi ilanın ve görüşmenin konusudur. Bu kurs rakam uydurmaz. Güncel aralık, ilanın kendisinde veya şirketin yayınladığı bantta durur. Uzaktan çalışma kuralı da ilana aittir. Bölge notunu bir taşınma planı sanmayın. Not, hangi dili çalışır halde tutacağınız ve hangi artefaktı hazırlayacağınızdır.

```mermaid
flowchart LR
  A["Hedef sehir"] --> B["Guncel ilan"]
  B --> C["Calisma dili"]
  C --> D["Tekrar eden arac"]
  D --> E["Capstone anlatisi"]
```

Nasıl okunur? Hedef şehir güncel ilana gider. İlan çalışma dilini ve tekrar eden aracı söyler. Capstone anlatısı o araca göre sıralanır.

![İlanlarda araç vurgusu, öğretici çubuklar](../assets/svg/s20-3-arac-talebi.svg)

*Şekil. Çubuklar bir anket değildir. Müfredatın önceliğini hatırlatır.*

## Uygulama

Okuma notu, uydurma istatistik taşımaz.

```python
def bolge_notu(sehir: str, dil: str, araclar: list[str]) -> dict:
    return {"sehir": sehir, "dil": dil, "araclar": araclar[:5], "kaynak": "ilan"}
```

`kaynak` alanı ilan bağlantısı olmadan 'genel' kalır. Genel not özgeçmişe rakam olarak yazılmaz. Beş araç, capstone README'sindeki 'neden bu yığın' paragrafıyla eşleşir.

!!! warning "Sık yapılan hata"

    Bölge notunu güncel ilan okumadan özgeçmişe gömmek. Metin değişir, süs eski kalır.

    Çubuk yüzdelerini pazar payı diye alıntılamak. Şekil, müfredat önceliğidir.

!!! tip "Bulutta yapmak"

    Şirket kariyer sayfaları ve kamuya açık ilanlar güncel kaynağınızdır. Bu hazırlık için bulut hesabı açmanız gerekmez.

## Kontrol

- [ ] Hedef bölgemden en az üç güncel ilanın dilini ve üç aracını not ettim.
- [ ] Notlarımda ücret veya yasal süreç uydurmadım.
- [ ] Capstone anlatısının sırası o araçlarla örtüşüyor.

## Daha fazlası

Şekil müfredat önceliğidir. Güncel ilan, şirket sayfasındadır.

- [CNCF sertifika](https://www.cncf.io/training/certification/)
- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
