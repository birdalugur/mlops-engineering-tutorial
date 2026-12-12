---
title: "Modül 17.4 — RAG işletimi"
description: "Belge alımı, parçalama, gömme, hibrit arama ve indeks yenilemeyi işletmek."
tags: [llmops, rag, vektor]
level: ileri
duration: 40 dk
---

# Modül 17.4 — RAG işletimi

!!! abstract "Bu bölümde"

    - Belge alımını sürüm damgasıyla bir boru hattına bağlarsınız.
    - Parça boyu, gömme modeli ve hibrit aramayı birlikte seçersiniz.
    - İndeksi bayat bırakmadan yeniden kurmanın kapısını yazarsınız.

## Neden

Politika sayfası pazartesi güncellendi. Asistan çarşamba hâlâ eski iade süresini söyledi. Gömme işi elle çalıştırılıyordu ve kimse takvime bağlamamıştı. Sayfa doğru depodaydı, vektör deposundaki parça ise önceki hash'i taşıyordu. Kullanıcı ikisini ayırt edemez. İşletim ayırt eder.

Arama kalitesi de aynı hafta düştü. Parça boyu sekiz bin karaktere çıkarılmış, her parça birkaç politika birden içeriyordu. İlk beş sonuçtan üçü alakasızdı, model yine de akıcı bir birleşim yazdı. Faithfulness düşünce kök neden model değil, getirme oldu. RAG işletimi, indeksin taze ve parçanın tek konulu olmasıdır.

## Kavram

Alım hattı kaynağı okur, metni normalize eder, parçar ve gömer. Her parçanın kimliği, belge yolu, belge sürümü ve hash'i vardır. Aynı hash ikinci kez yazılmaz. Silinen belge, indeksten de silinir. Bu iş bir orkestrasyon görevidir: başarısız adım yeniden denenebilir, yarım indeks okunmaz. Destek bilgi tabanında kaynaklar politika sayfası, runbook ve sürüm notudur. E-posta taslağı ve kişisel not varsayılan kaynak değildir.

Parçalama, anlamı bozmadan sığdırma işidir. Başlıkla birlikte parça, başlıksız parçadan daha iyi bulunur. Örtüşme, cümlenin kesildiği yerde bağlamı taşır. Çok büyük parça birden fazla konuyu karıştırır ve yeniden sıralamayı zorlar. Çok küçük parça koşulu ile sonucunu ayırır. Boyut, eval kümesindeki context recall ile seçilir. Gömme modeli değişince tüm indeks yeniden yazılır. Eski vektörle yeni vektör aynı uzayda karşılaştırılmaz. Model adı indeks damgasının parçasıdır.

Vektör deposu pgvector, Qdrant, Milvus veya Weaviate olabilir. pgvector, Postgres içinde kalmak isteyen ekip için sade bir yoldur. Ayrı bir motor, filtre ve ölçek ihtiyacı büyüyünce gündeme gelir. Hibrit arama, vektör benzerliğine anahtar kelime eşleşmesini ekler. Politika numarası ve ürün kodu kelime eşleşmesinde daha güvenilirdir. Yeniden sıralama modeli, ilk geniş listeyi daraltır. Üretime giden bağlam, yeniden sıralanmış ilk birkaç parçadır. Hepsi modele yapıştırılmaz.

Yeniden indeksleme iki hızda yürür. Artımlı iş, değişen hash'i yazar. Tam iş, gömme modeli veya parçalama ayarı değişince indeksi baştan kurar ve damgayı çevirir. Okuma, yeni damga hazır olana kadar eski damgayı kullanır. Böylece yarım indeks trafik görmez. Eval, damga değişiminde aynı altın kümeden bir kez daha geçer. Context recall düşerse yeni damga üretim takma adını almaz.

```mermaid
sequenceDiagram
  participant Kaynak as "Belge deposu"
  participant Hat as "Alim hatti"
  participant Indeks as "Vektör indeksi"
  participant Sorgu as "Sorgu"
  Kaynak->>Hat: "Yeni surum"
  Hat->>Indeks: "Parca ve hash"
  Sorgu->>Indeks: "Hibrit ara"
  Indeks-->>Sorgu: "Sirali parcalar"
  Sorgu->>Sorgu: "Eval damgasi"
```

Nasıl okunur? Belge deposu alım hattına sürüm verir, hat indekse parça yazar. Sorgu ancak bu yazımdan sonra hibrit arama yapar ve dönen parçalar eval damgasıyla birlikte okunur.

![RAG hattı adımları](../assets/svg/s17-1-rag.svg)

*Şekil. Parça, gömme, indeks, getirme ve üretim aynı damgayı paylaşır.*

## Uygulama

Parçalama, başlık sınırını koruyan küçük bir işlevle başlar. Boyut karakter cinsindendir ve eval ile kalibre edilir.

```python
def parcala(metin: str, boyut: int = 800, ortusme: int = 120) -> list[str]:
    parcalar: list[str] = []
    bas = 0
    while bas < len(metin):
        bit = min(bas + boyut, len(metin))
        parcalar.append(metin[bas:bit])
        if bit == len(metin):
            break
        bas = bit - ortusme
    return parcalar
```

Her parçanın kaydı `belge_surumu` ve `gomme_modeli` alanlarını taşır. Sorgu filtresi üretim damgasını zorunlu kılar. pgvector kullanıyorsanız sürüm kolonu üzerinde süzgeç, vektör uzaklığından önce uygulanır. Qdrant kullanıyorsanız aynı süzgeç payload filtresidir. İkisi de 'en yakın komşu eski sayfayı getirsin' serbestliğini kapatır.

!!! warning "Sık yapılan hata"

    Gömme modelini değiştirip eski vektörleri yerinde bırakmak. Uzaylar karışır, benzerlik skoru anlamsızlaşır.

    İlk yirmi parçayı olduğu gibi bağlama yazmak. Alakasız parça, modelin uydurma birleştirmesine malzeme olur.

!!! tip "Bulutta yapmak"

    Yönetilen vektör deposu yedek ve ölçeği üstlenir. Parça şeması, damga ve eval kapısı sizin hattınızdadır. Bulut panosundaki hazır sohbet, hash'i değişen sayfayı kendiliğinden yeniden gömmez.

## Kontrol

- [ ] Örnek bir parçanın belge sürümü ve gömme modeli alanları dolu.
- [ ] Artımlı indeks ile tam yeniden kurma arasındaki farkı bir cümleyle ayırabiliyorum.
- [ ] Hibrit aramanın ürün kodu gibi belirteçlerde neden işe yaradığını örnekliyorum.

## Daha fazlası

Getirmenin ölçümü bir sonraki sayfada altın küme ile bağlanır. Laboratuvar ağacı pgvector veya Qdrant hattını taşır.

- [pgvector](https://github.com/pgvector/pgvector)
- [Qdrant belgesi](https://qdrant.tech/documentation/)
