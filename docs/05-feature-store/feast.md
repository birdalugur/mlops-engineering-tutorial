---
title: "Modül 05.4 — Feast"
description: "Feast ile varlık, FeatureView ve FeatureService tanımlayıp iki okuma yüzeyini aynı repoda kurar."
tags: [feast, feature-view, redis]
level: orta
duration: "35 dk"
---

# Modül 05.4 — Feast

!!! abstract "Bu bölümde"

    - Tanımı iki depoda ayrı ayrı yazmanın Feast projesinde neden yeri olmadığını görürsünüz.
    - Entity, FeatureView, FeatureService ve materyalizasyon çağrısını sırayla kurarsınız.
    - Geçmiş ve çevrimiçi okumayı aynı özellik adıyla yan yana çalıştırırsınız.

## Neden

Özellik SQL'i ambar biletinde, servis kodu ise bir sözlüktedir. İkisi de 'işlem sayısı' der. Feast projesi bu ikiliyi tek Python tanımına çeker. Aralık 2026 çizgisinde kullanılacak sürüm Feast 0.69.0'dır. Ayrıntı [sürüm tablosundadır](../ek/surum-tablosu.md). Sürüm, tanımın davranışını kilitler; bu sayfa pin uydurmaz.

Yerel laboratuvar çevrimdışı yüzeyi dosyada, çevrimiçi yüzeyi Redis uyumlu bir bellekte tutar. İkisi de aynı FeatureView adını okur. Eğitim `get_historical_features`, servis `get_online_features` çağırır. Ad değişirse iki çağrı da kırılır. Bu, skew'e karşı kasıtlı bir sürtünmedir.

## Kavram

Varlık, birleştirme anahtarıdır. FeatureView, bir kaynağın şeması, zaman alanı ve tazelik süresidir. FeatureService, modelin görmesine izin verilen FeatureView dilimidir. Model, depodaki her sütunu görmez. Servis, model kartındaki özellik listesinin çalışan halidir.

Kaynak, dosya veya bir sorgu olabilir. Zaman alanı olmadan geçmiş birleştirme yapılamaz. Zaman alanı ilan edilir. İstek anında hesaplanan bir türev varsa o, çevrimiçi yolun açık bir fonksiyonudur ve eğitimde de aynı fonksiyon çağrılır. Fonksiyon yalnız serviste durursa iki yüzey yine ayrışır.

Materyalizasyon, bir zaman aralığını çevrimiçi depoya yazar. Aralık yazılmazsa iş 'şimdi'nin belirsiz bir haline bağlanır. Aralık, eğitimde kullanılan pencereyle çelişmeyecek şekilde seçilir. İtme (push) yolu, akıştan gelen satırı aynı FeatureView'a basar. İtme, toplu materyalizasyonun yerine geçecekse ikisinin şeması özdeştir.

Kayıt dosyası, projenin hangi çevrimdışı ve çevrimiçi depoyu kullandığını söyler. Depo adresleri yapılandırmadır, imaja gömülü sır değildir. Yerel dosya deposu laboratuvar içindir. Üretim adresi değişince tanım kodu değişmez.

```mermaid
sequenceDiagram
  participant Tanim as "FeatureView"
  participant Kayit as "Registry"
  participant Offline as "Çevrimdışı"
  participant Online as "Çevrimiçi"
  Tanim->>Kayit: "uygula"
  Kayit->>Offline: "geçmiş okuma"
  Tanim->>Online: "materyalize et"
  Online-->>Kayit: "damga"
```

**Nasıl okunur?** FeatureView kayıt defterine uygulanır. Geçmiş okuma çevrimdışı depodan, materyalizasyon çevrimiçi depoya gider. Çevrimiçi depo, yazdığı değerin damgasını kayıtla birlikte izlenebilir bırakır.

![Feast komut özeti](../assets/svg/cs-feast.svg)

*Şekil. Uygula, materyalize et ve oku komutları aynı FeatureView adı üzerinde döner.*


Zaman kuralının gerekçesi [point-in-time](point-in-time.md) sayfasındadır. Akıştan itme [streaming](streaming.md) bölümündedir. Komutların çalıştığı ağaç [lab](lab.md) ve GitHub'daki `labs/05-feast` yoludur. Model kaydıyla bağ [sahiplik](sahiplik.md) sayfasında kurulur.

## Uygulama

Aşağıdaki tanım Feast 0.69.0 çizgisinin alan adlarını kullanır. Mağaza, repo kökündeki laboratuvar dizinini gösterir.

=== "Yerel"

    ```python
    from datetime import timedelta

    from feast import Entity, FeatureView, Field, FileSource
    from feast.types import Float64, Int64

    musteri = Entity(name="musteri", join_keys=["musteri_id"])
    kaynak = FileSource(path="data/islem.parquet", timestamp_field="olay_zamani")
    islemler = FeatureView(
        name="islem_ozellikleri",
        entities=[musteri],
        ttl=timedelta(hours=1),
        schema=[
            Field(name="islem_sayisi_1s", dtype=Int64),
            Field(name="tutar_ort", dtype=Float64),
        ],
        source=kaynak,
        online=True,
    )
    ```

=== "Kayıt"

    ```yaml
    project: dolandiricilik
    provider: local
    registry: data/registry.db
    online_store:
      type: redis
      connection_string: ${REDIS_URL}
    offline_store:
      type: file
    entity_key_serialization_version: 3
    ```

`timestamp_field` olmadan geçmiş okuma açılmaz. `ttl` bir saattir ve özellik adındaki `1s` ile aynı pencereyi söyler. `REDIS_URL` çalışma anında bağlanır, dosyaya parola yazılmaz. Geçmiş çağrı `get_historical_features`, çevrimiçi çağrı `get_online_features` adını taşır.

!!! warning "Sık yapılan hata"

    `artifact_path` benzeri eski bir alan uydurmak veya zaman alanını boş bırakmak, geçmiş birleştirmeyi en yeni satıra düşürür.

    FeatureService kullanmadan her modele depodaki bütün sütunları açmak, modelin görmemesi gereken bir özelliği isteğe bağlar.

!!! tip "Bulutta yapmak"

    Aynı FeatureView, çevrimdışı deposunu bir ambar tablosuna, çevrimiçi deposunu yönetilen bir anahtar-değer hizmetine çevirir. Kod değişmez, `feature_store.yaml` değişir. Üretim adresi laboratuvar Redis'i değildir. Sürüm yine 0.69.0 satırından okunur.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] FeatureView zaman alanı, şema ve ttl ile kayıtlı.
- [ ] Geçmiş ve çevrimiçi okuma aynı özellik adını kullanıyor.
- [ ] Bağlantı dizesi ortamdan geliyor, depo dosyasında parola yok.

## Daha fazlası

- [Feast belgesi](https://docs.feast.dev/)
- [Feast kavramları](https://docs.feast.dev/getting-started/concepts)
