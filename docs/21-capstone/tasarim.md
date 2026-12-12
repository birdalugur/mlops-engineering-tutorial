---
title: "Modül 21.1 — Tasarım"
description: "Destek platformu için problem, SLO, veri bölgesi ve ADR setini yazmak."
tags: [capstone, tasarim, adr]
level: ileri
duration: 30 dk
---

# Modül 21.1 — Tasarım

!!! abstract "Bu bölümde"

    - Problemi iki kullanıcı acısı olarak yazarsınız.
    - Klasik yol ile RAG yolunun SLO'larını ayırırsınız.
    - Seçilmeyen mimariyi ADR'de bırakırsınız.

## Neden

Ekip koda geçti, birinci hafta sonunda 'neden iki servis var' sorusu açıldı. Tasarım notu olmadığı için cevap kişilere göre değişti. Biri asistanın önceliği de söylemesini, diğeri modelin politika ezberlemesini istiyordu. Not olsaydı sınır birinci günde kapanırdı.

SLO da yazılmamıştı. Klasik skorun p95 hedefi ile asistanın ilk token hedefi aynı cümlede 'hızlı' diye geçiyordu. Tatbikat günü hangi sayının ihlal olduğu tartışıldı. Tasarım, sayıyı baştan ayırır.

## Kavram

Tasarım belgesi bir sayfada problemi, kullanıcıyı, başarı ölçüsünü ve kapsam dışını yazar. Kullanıcı temsilcidir. Müşteri metni sentetiktir. Başarı, kritik biletin daha kısa kuyrukta beklemesi ve politika cevabının kaynak kimliği taşımasıdır. Kapsam dışı, gerçek ödeme almak ve hukuki sonuç iddia etmektir. Belge hukuki tavsiye değildir.

SLO iki satırdır. Klasik skor yolu için p95, şekildeki örnekte seksen milisaniyenin altıdır. Bu sayı sizin ölçümünüzle güncellenir, posterden kopyalanıp fetişleştirilmez. RAG yolu için ayrı bir ilk token süresi ve bir faithfulness eşiği yazılır. İkisi aynı grafikte eritilmez. Hata bütçesi, ayda tolere edilen ihlal süresidir.

ADR seti en az şunları içerir: neden sınıflandırıcı RAG'den ayrı, neden bilgi tabanı pgvector veya seçtiğiniz motor, neden agent yok veya var, hangi bölgede metin işleniyor. Her ADR, seçilmeyen yolu da söyler. Bölge ADR'si hukuki yorum yapmaz. Rota kuralını yazar.

M1 taşı bu belgelerdir. Belge yoksa veri hattı başlasa da taş tamam değildir. Rubriğin tasarım ekseni bu dosyalara bakar. Sözlü 'kafamda net' cümlesi puan taşımaz.

Belgeyi bir kişi yazsa da ikinci bir okur eksik başlığı işaretler. Okur, klasik p95 ile RAG ilk tokenunun aynı sayıda olup olmadığına bakar. Aynı sayıysa belge geri döner. ADR'lerde seçilmeyen yolun bir cümlelik maliyeti de durur: neden tek sohbet kutusu reddedildi, neden agent ertelendi. Maliyet cümlesi yoksa karar, tercih gibi görünür ve rubriğin tasarım ekseni eksik sayılır. M1 dosyaları capstone/docs altında durur. Kod dizini bu dosyalar yokken de derlenebilir. Derlenmesi, taşın bittiği anlamına gelmez.

```mermaid
flowchart TD
  A["Problem"] --> B["Iki SLO"]
  B --> C["ADR seti"]
  C --> D["M1 bitti"]
```

Nasıl okunur? Problem iki SLO'yu zorunlu kılar. SLO'lar ADR setine gider. M1 ancak belgeler durunca biter.

![Referans mimari, tasarımın çizimidir](../assets/svg/s21-1-referans-mimari.svg)

*Şekil. Çizim, ADR'de gerekçelenmeyen kutuyu taşımaz.*

## Uygulama

Belge kontrolü, zorunlu başlıkları arar.

```python
GEREKLI = ("problem", "slo_klasik", "slo_rag", "adr_ayrim", "adr_bolge")


def m1_tamam(belge: dict) -> bool:
    return all(belge.get(k) for k in GEREKLI)
```

`slo_klasik` bir milisaniye hedefi, `slo_rag` bir ilk token hedefi ve bir eval eşiği içerir. `adr_bolge` hukuki tavsiye cümlesi taşımaz. Rota allowlist'ini adlandırır.

!!! warning "Sık yapılan hata"

    İki SLO'yu tek 'hızlı olsun' cümlesinde bırakmak. Tatbikatta hangi sayının kırıldığı bilinmez.

    ADR yazmadan kodlamak. Seçilmeyen yol bir hafta sonra yeniden tartışılır.

!!! tip "Bulutta yapmak"

    Belge depoda markdown olarak durur. Yönetilen bir wiki şart değildir.

## Kontrol

- [ ] Problem, iki SLO ve en az iki ADR dosyası duruyor.
- [ ] Klasik p95 ile RAG ilk token hedefi ayrı satırda.
- [ ] Bölge ADR'si rota kuralı yazıyor ve hukuki tavsiye vermiyor.

## Daha fazlası

Tasarım belgesi şablonu kursun ek bölümündedir. Ağaç capstone dizinindedir.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [Kubernetes Deployment](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
