---
title: "Modül 10.9 — Batch scoring"
description: "Toplu skoru bölüm bölüm, üzerine yazarak ve tekrar çalışınca çoğaltmadan üretir."
tags: ["batch", "idempotency", "onbellek"]
level: ileri
duration: "25 dk"
---

# Modül 10.9 — Batch scoring

!!! abstract "Bu bölümde"

    - İkinci koşunun skor dosyasını ikiye katladığı bir geceyi görürsünüz.
    - Bölüm yolunu model sürümü ve gün ile kurarsınız.
    - Aynı girdinin önbellekten dönmesinin koşulunu yazarsınız.

## Neden

Gece işi skorları tabloya `INSERT` eder. İş yarıda kesilir, yeniden başlar, aynı müşteriler ikinci kez yazılır. Sabah liste iki katıdır, bazı müşteriler iki skor taşır, rapor birini seçer. Seçim rastgeledir. Çevrimiçi servis bu dosyayı okumaz, dosya yine de kampanyayı belirler. Hata bir API gecikmesi değildir, yazmanın kimliğidir.

İkinci konu önbellektir. Aynı müşteri aynı model sürümüyle gün içinde bin kez skorlanır. Her çağrı modeli yeniden çalıştırır. Önbellek, anahtarı model sürümü ve girdi özeti olan bir sonuçtur. Model sürümü değişince anahtar değişir, eski skor dönmez.

## Kavram

Toplu skor bir bölümdür. Yol, gün ve model numarasını içerir. Yazma, o yolu tamamen değiştirir. İkinci koşu aynı yolu üretir, satır eklemez. Çıktı tablosu da aynı anahtarla `MERGE` veya bölüm değişimi kullanır. `INSERT` yalnızca boş bir ilk yazmadır ve retry'da kapanır. İş, başarıyı dosyanın varlığıyla değil, satır sayısının girdi sayısıyla aynı olmasıyla biter.

Önbellek, çevrimiçi yolda da toplu yolda da aynı anahtarı kullanır: model sürümü, özellik sürümü, girdi özeti. Sürüm yoksa önbellek champion değişince eski skoru vermeye devam eder. TTL, sürümün yerine geçmez. TTL, aynı sürüm içinde tazeliği sınırlar. Kişisel veri önbellekte düz metin anahtar olmaz. Özet yeter.

Toplu işin SLO'su bitiş saatidir. Saat kaçar, bölüm yazılmazsa kampanya eski bölümle kalır ve bu açık bir alarmdır. Sessizce kısmi dosyayı yayınlamak, yarım skorun üretime çıkmasıdır. Kısmi dosya ölü mektup önekine gider. Bu kural orkestrasyon modülündeki idempotent yazma ile aynıdır, skorun çıktısına uygulanır.

```mermaid
flowchart LR
  A["Girdi bölümü"] --> B["Model sürümü"]
  B --> C["Skor yolu"]
  C --> D["Üzerine yaz"]
  D --> E["Satır sayısı kontrolü"]
```

Nasıl okunur? Girdi ve model sürümü birlikte skor yolunu kurar. Yazma o yolu değiştirir. Satır sayısı kontrolü en sondadır. Kontrol yoksa ikinci koşu çoğaltmayı gizler.

![Toplu skorun araç haritasındaki yeri](../assets/svg/s10-3-serving-harita.svg)

*Şekil. Toplu iş, çevrimiçi sunucunun replikasını tutmaz. Aynı model numarasını okur, yazmayı bölüme yapar.*

## Uygulama

Yol, gün ve model numarasını taşır. Numara veya gün boşsa yazılmaz. Önbellek anahtarı aynı ikiliyi ve girdi özetini kullanır.

```python
def skor_yolu(gun: str, model: str) -> str:
    if not gun or not model:
        raise ValueError("gun ve model zorunlu")
    return f"s3://ml-skor/churn/gun={gun}/model={model}/part.parquet"


def onbellek_anahtari(model: str, girdi_ozet: str) -> str:
    if not model or not girdi_ozet:
        raise ValueError("anahtar eksik")
    return f"{model}:{girdi_ozet}"
```

Aynı gün ve model ikinci kez aynı yolu döndürür, yazma o nesneyi değiştirir. Model numarası 19 olunca yol değişir, 18'in skorları durur. Önbellek anahtarı numara değişince eski skoru döndürmez. Satır sayısı girdiyle eşit değilse iş başarılı sayılmaz.

!!! warning "Sık yapılan hata"

    - Retry'da `INSERT` ile skor eklemek. İkinci koşu müşteriyi çoğaltır. Yazma, bölüm yolunu değiştirir.
    - Önbellek anahtarına model sürümünü koymamak. Champion değişince eski skor yeni model diye döner.

!!! tip "Bulutta yapmak"

    Bulutun batch transform işi çıktıyı bir öneke yazar. Önekin yaşam kuralı champion bölümünü silmez. Önbellek olarak kullanılan bellek hizmeti, anahtarda kişisel veriyi düz tutmaz. İşin ücreti süre ile ölçülür, boşta replika ile değil.

## Kontrol

- [ ] Aynı gün ve model numarasıyla ikinci koşu satır sayısını artırmaz.
- [ ] Çıktı satır sayısı girdi satır sayısına eşittir, değilse iş kırmızıdır.
- [ ] Önbellek anahtarı model sürümünü içerir.

## Daha fazlası

- [Kubernetes Job](https://kubernetes.io/docs/concepts/workloads/controllers/job/)
- [Nesne depolama yaşam döngüsü kavramı](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html)
