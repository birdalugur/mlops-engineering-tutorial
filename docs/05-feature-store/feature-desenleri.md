---
title: "Modül 05.1 — Feature engineering desenleri"
description: "Sayısal, kategorik, zaman serisi ve metin özelliklerini karar anına bağlı desenler olarak yazar."
tags: [ozellik, zaman-serisi, kategorik]
level: orta
duration: "30 dk"
---

# Modül 05.1 — Feature engineering desenleri

!!! abstract "Bu bölümde"

    - Ham sütunu olduğu gibi modele vermenin neden hem sızıntı hem kırılganlık ürettiğini görürsünüz.
    - Dört özellik ailesinin pencere, sözlük ve boş değer sözleşmesini ayırırsınız.
    - Her aileyi, eğitim ile servisin aynı fonksiyonla üretebileceği bir tanıma bağlarsınız.

## Neden

Bir deneme, tutarı, ülkeyi ve son otuz günün ortalamasını notebook hücresinde ayrı ayrı üretir. Servis yalnız tutarı ham haliyle alır, ülke kodunu o haftanın sözlüğünden çevirir, ortalamayı ise gece tablosundan okur. Üç aile üç kader yaşar. Skor farkının hangi aileden geldiği görülemez.

Desen, aileyi tek bir üretim fonksiyonuna bağlar. Sayısal ölçek, kategorik sözlük, zaman penceresi ve metin vektörü kendi sözleşmesini taşır. Sözleşme, karar anından sonraki bilgiyi fonksiyona sokmaz. Böylece Feature Store tanımı, hücrenin değil fonksiyonun etrafında kurulur.

## Kavram

Sayısal desen, ölçek ve uç değeri ilan eder. Ortalama ve sapma, eğitim penceresinden hesaplanır ve o pencerenin kimliğiyle saklanır. Servis, o anki satırdan yeni bir ortalama uydurmaz. Eksik değerin doldurulması da aynı sabiti kullanır. Her koşuda yeniden hesaplanan bir ortalama, iki yüzeyi ayırır.

Kategorik desen, sonlu bir sözlüktür. Bilinmeyen kategori bir kovaya düşer ve kovaya düşme oranı izlenir. Sözlük, eğitimdeki rastgele bir kodlamadan değil, ilan edilen sürümden gelir. Yeni bir ülke, sözlük sürümünü artırır. Eski model eski sözlükte kalır.

Zaman serisi deseni bir penceredir. Pencerenin bitişi, karar anıdır. Son bir saat, son yedi gün, bir önceki aynı gün ayrı tanımlardır ve adları pencereyi söyler. Pencere, olay zamanına göre kayar. Takvim gününe göre gece kesilen bir toplam, 'son yirmi dört saat' adını taşıyamaz.

Metin ve gömme deseni, ham metni karar anındaki haliyle vektöre çevirir. Vektörün modeli ve boyutu sürümün parçasıdır. Sorgu metni ile belge metni farklı ön işlemden geçiyorsa iki vektör aynı uzayda değildir. Bu aile, [gömme](embedding.md) sayfasında vektör deposuyla ilişkilendirilir. Burada üretim kuralı yazılır.

```mermaid
mindmap
  root((Ozellik))
    Sayisal
    Kategorik
    Pencere
    Metin
```

**Nasıl okunur?** Kök, dört özellik ailesini yan yana koyar. Her aile kendi sözlüğünü, penceresini veya vektör sürümünü taşır. Aileler aynı karar anı kuralına bağlıdır.

![Özellik yaşam döngüsü](../assets/svg/s05-3-feature-yasam.svg)

*Şekil. Desen, tanımın yaşamında ilk adımdır; sonra sürüm, materyalizasyon ve emeklilik gelir.*


Pencerenin zamanda doğru birleşmesi [point-in-time](point-in-time.md) sayfasındadır. Sözlük sürümü veri sözleşmesiyle aynı disipline uyar: [sözleşmeler](../04-veri/sozlesmeler.md). Boş değer eşiği [kalite kapısına](../04-veri/kalite.md) yazılır.

## Uygulama

Pencere fonksiyonu, bitiş anından sonraki olayı toplama almaz. Sözlük, bilinmeyeni tek kovaya koyar.

=== "Yerel"

    ```python
    def pencere_toplam(olaylar: list[tuple[int, float]], bitis: int, genislik: int) -> float:
        bas = bitis - genislik
        return sum(deger for an, deger in olaylar if bas <= an <= bitis)


    def kategori(kod: str, sozluk: dict[str, int]) -> int:
        return sozluk.get(kod, sozluk["__bilinmeyen__"])
    ```

=== "Kayıt"

    ```yaml
    ozellikler:
      - ad: tutar_1s
        aile: pencere
        genislik_saniye: 3600
      - ad: ulke
        aile: kategorik
        sozluk: ulke@3
        bilinmeyen: __bilinmeyen__
    ```

`pencere_toplam` sağ ucu karar anına kapatır. `__bilinmeyen__` sözlükte yoksa fonksiyon hata verir; sessiz sıfır, yeni ülkeyi eğitimdeki bir ülkeyle birleştirir.

!!! warning "Sık yapılan hata"

    Ölçek istatistiğini her istekte yeniden hesaplamak, eğitimde kullanılan sabiti serviste yok sayar.

    Kategorik sözlüğü model dosyasının içine gömüp sürümlemeden bırakmak, yeni kategoriyi eski kodun içine düşürür.

!!! tip "Bulutta yapmak"

    Aynı fonksiyonlar yönetilen bir dönüşüm işinde de çalışır. Sözlük nesne deposunda sürüm numarasıyla durur. İş, `ulke@3` dosyasını okumadan kategori basamaz. İstek yolu sözlüğü yeniden üretmez, sürümü yükler.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Her pencere özelliğinin genişliği ve bitiş kuralı adıyla birlikte yazıyor.
- [ ] Kategorik sözlüğün sürümü ve bilinmeyen kovası var.
- [ ] Sayısal doldurma sabiti eğitim penceresinin kimliğiyle saklanıyor.

## Daha fazlası

- [Feast belgesi](https://docs.feast.dev/)
- [scikit-learn tuzaklar](https://scikit-learn.org/stable/common_pitfalls.html)
