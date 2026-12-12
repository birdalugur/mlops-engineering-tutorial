---
title: "Modül 11.6 — Bulut ML platformları"
description: "SageMaker, Vertex AI ve Azure ML ile açık yığının iş bölümünü karşılaştırır."
tags: ["sagemaker", "vertex-ai", "azure-ml"]
level: ileri
duration: "25 dk"
---

# Modül 11.6 — Bulut ML platformları

!!! abstract "Bu bölümde"

    - Yönetilen uç ile kendi KServe'inizin aynı modeli iki kez tuttuğunu görürsünüz.
    - Üç bulutun eğitim, kayıt ve uç kaynaklarını açık karşılığıyla eşlersiniz.
    - Fiyatı konsola bırakıp kararı işletme yüküne bağlarsınız.

## Neden

Ekip hem SageMaker eğitim işi hem kendi kümesinde KServe açar. İkisi de champion olduğunu söyler. Uç nokta bir numarayı, KServe başka bir URI'yi okur. Müşteri iki skordan birini görür, hangisini gördüğü yük dengeleyiciye kalmıştır. Yönetilen hizmet kurmamak için değil, ikinci bir kaynak olmamak için seçilir.

Platformun vaadi kontrol düzlemini, ölçeği ve bir miktar güvenliği devralmasıdır. Bedeli, kavramların o bulutun kaynak adlarına kilitlenmesi ve çıkışın iş olmasıdır. Açık yığın tersini yapar: kavram sizde kalır, işletme de sizde kalır. İkisini birden prod kaynağı yapmak en pahalı işletmedir. Bu sayfa birim fiyat yazmaz.

## Kavram

Üç hizmet aynı üç işi farklı adla sunar. Eğitim işi, model kaydı ve uç nokta. SageMaker'da training job, model registry ve endpoint. Vertex AI'da custom job, model registry ve endpoint. Azure ML'de job, model ve online endpoint. Açık karşılık, orkestratördeki eğitim, MLflow alias'ı ve KServe InferenceService'tir. Görsel bu eşlemeyi tutar. Birini seçince diğerinin adı ayna olarak belgede kalır, ikinci bir champion açmaz.

Ne zaman yönetilen hizmet. Ekip küme işletmeyecekse, iş tek bölgede kalacaksa ve çıkış planı yazılıysa yönetilen uç sadeleşir. Ne zaman açık yığın. Birden fazla bölge veya şirket içi küme aynı manifesti kullanacaksa, KServe ve GitOps o manifesti taşır. Karışık model de olur: eğitim yönetilen işte, servis kendi kümenizde. O zaman registry tek kaynaktır ve uç, o kaydın numarasını okur. İki kayıt iki gerçekliktir.

Fiyat modeli kabaca üç kalemdir: eğitim süresi, uçta ayakta duran çekirdek veya kart, depolama. Sayılar bölgeye ve güne göre değişir. Karar notu konsoldaki güncel tabloya bağlantı verir, rakamı kopyalamaz. Çıkış ücreti, veriyi başka bölgeye skorlatınca oluşur. Bu yüzden kova, eğitim ve uç aynı bölgededir. Ayrıntılı pin [sürüm tablosundadır](../ek/surum-tablosu.md).

```mermaid
flowchart LR
  A["Eğitim işi"] --> B["Tek kayıt"]
  B --> C["Uç nokta"]
  B --> D["KServe"]
```

Nasıl okunur? Eğitim tek kayda yazar. Uç nokta veya KServe o kaydı okur. İkisine birden giden ok, ikisinin birden champion olması anlamına gelmez. Biri seçilir.

![Bulut ML hizmetleri ve açık karşılıkları](../assets/svg/s11-2-bulut-matris.svg)

*Şekil. Sütunlar eğitim, kayıt ve ucu eşler. Açık satır MLflow ve KServe'dir.*

## Uygulama

Fonksiyon tek bir servis kaynağı seçer. İki bayrak birden doğruysa hata verir. İkisi de yanlışsa henüz karar yok demektir.

```python
def servis_kaynagi(yonetilen: bool, kserve: bool) -> str:
    if yonetilen and kserve:
        raise ValueError("iki champion kaynagi")
    if yonetilen:
        return "yonetilen-uc"
    if kserve:
        return "kserve"
    raise ValueError("kaynak secilmedi")
```

Yalnızca KServe doğruysa `kserve` döner. İkisi birden doğruysa istisna, prod'da iki ucun açık olduğunu söyler. Yönetilen uç seçildiyse KServe namespace'i o model için kapanır. Eğitim işi yine yönetilen olabilir, kayıt tek kaldığı sürece fonksiyon itiraz etmez. Fiyat karşılaştırması bu dönüşe rakam gömmez.

!!! warning "Sık yapılan hata"

    - Yönetilen uç ile KServe'i aynı alias için açık bırakmak. İstemci iki skor görür. Kaynak tektir.
    - Fiyat tablosunu belgeye kopyalamak. Tablo değişir. Belge, konsol bağlantısını ve karar gerekçesini tutar.

!!! tip "Bulutta yapmak"

    SageMaker, Vertex AI ve Azure ML bu sayfanın üç örneğidir. Seçilen birinin bölgesi, kovanın bölgesiyle aynı olur. Çıkış, skorun başka bölgeye gitmesiyle oluşur ve tasarım notunda ayrı satırdır. Saatlik sayı yazılmaz.

## Kontrol

- [ ] Prod modelinin tek bir servis kaynağı vardır: yönetilen uç veya KServe.
- [ ] Eğitim, kayıt ve uç aynı bölgededir.
- [ ] Karar notunda fiyat rakamı yoktur, konsolun güncel sayfasına işaret vardır.

## Daha fazlası

- [Amazon SageMaker](https://docs.aws.amazon.com/sagemaker/)
- [Vertex AI](https://cloud.google.com/vertex-ai/docs)
