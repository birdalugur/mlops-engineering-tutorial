---
title: "Modül 15 — ML Platform"
description: "ML platformunu altın yol, portal, kiracılık ve güvenilirlik ile tek iç ürün olarak kurar."
tags: [platform, altın-yol, self-service]
level: ileri
duration: 30 dk
---

# Modül 15 — ML Platform

!!! abstract "Bu bölümde"

- Altın yolun yeni ekibi hangi sırayla iskelete çıkardığını okursunuz.
- Portal, orkestrasyon, hesaplama ve depolama katmanlarının işini ayırırsınız.
- Süre iddiasını laboratuvar kaydına ve kontrol listesine bağlarsınız.

## Neden

Skor ekibi modeli üç ayda yayına aldı. Depo adı, deney alanı, eğitim işi, imaj ve pano ayrı sohbetlerde çözüldü. İkinci ekip aynı soruları yeniden sordu. Platform ekibi cevap yazdı, tekrarlanabilir bir sıra bırakmadı. Üçüncü ekip kendi kümesini açtı. O küme kendi panosunu çalıştırdı. Ortak kota, sahip kaydı ve geri alma başka bir yerde kaldı. Her yeni model aynı sürtünmeyle başladı.

ML platformu, model üreten ekiplerin ortak ürünüdür. Altın yol, İngilizce adıyla golden path, yeni ekibin destek kuyruğuna girmeden izlediği varsayılan üretim sırasıdır. Kendi kendine hizmet, kısa adıyla self-service, bu sırayı portaldan alabilmek demektir. Çok kiracılık, aynı kümede ekiplerin kota ve ağ sınırıyla ayrılmasıdır. Modül bu sözleşmeleri katman katman açar. Laboratuvar süreyi kronometre ve dosya listesiyle kaydeder.

## Kavram

Geliştirici portalı şablonu, kataloğu ve sahibi gösterir. Kayıt, kimin hangi hizmetten sorumlu olduğunu taşır. Şablon, depo adını ve dizinleri tek seferde yazar. Katalog, yaşam döngüsü ile bağımlılığı yan yana tutar. Portal bir vitrin olarak kalırsa ekip yine sohbetten ilerler. Portal, altın yolun görünen yüzüdür.

Orkestrasyon eğitim hattını, model kayıt defterini ve değerlendirmeyi bağlar. Kayıt defteri, İngilizce adıyla registry, modelin sürümünü, sahibini ve hangi veri diliminden geldiğini saklar. Hat, işi bir kez tanımlar ve yeniden çalıştırılabilir tutar. Değerlendirme, yayın kapısının sayısal eşiğini aynı kayıtta bırakır.

Hesaplama kuyruğu, hızlandırıcıyı ve ad alanını taşır. Ad alanı, Kubernetes içinde kaynakların mantıksal sınırıdır. Depolama nesne dosyasını, özellik değerini ve gömme vektörünü saklar. Özellik deposu, eğitim anı ile yayın anının aynı tanımı okuduğu yerdir. Dört katmanın her birinin ayrı bir işi vardır. Biri tıkanınca üst katman onu gizlemez, kayıtta görünür.

Modülün sayfaları aynı ürünün parçalarıdır. Ürün sayfası araştırmayı ve benimseme ölçüsünü, portal sayfası kataloğu, mimari sayfası katman sözleşmesini işler. Kiracılık kotayı, not defteri oturumu, komut satırı tek girişi anlatır. Kurulum kararı kalemleri sayar. Güvenilirlik hedefi ve kullanımdan kaldırma penceresini yazar. Organizasyon ekibin yol haritasını tutar. Laboratuvar bu sırayı tek komutta gözler.

```mermaid
flowchart LR
  A["Ekip isteği"] --> B["Altın yol"]
  B --> C["Şablon"]
  C --> D["Depo"]
  D --> E["Eğitim"]
  E --> F["Tahmin hizmeti"]
  F --> G["İzleme"]
```

Nasıl okunur? Soldan sağa akış, isteğin şablona, depoya, eğitime ve tahmin hizmetine geçtiğini gösterir. İzleme, yayın anından sonraki işletme sözleşmesidir.

![Modül 15 ML platform kapak görseli](../assets/svg/s15-banner.svg)

*Şekil. Modül, kendi kendine hizmeti ve çok kiracılığı aynı ürün yüzeyinde toplar.*

![Modül 15'in kurs haritasındaki yeri](../assets/svg/s15-konum.svg)

*Şekil. Platform, hat ve yayın pratiğinin üstünde ekiplerin ortak çalışma yüzeyidir.*

![Portal, orkestrasyon, hesaplama ve depolama katmanları](../assets/svg/s15-1-platform-katman.svg)

*Şekil. Portal şablonu ve sahibi gösterir. Alttaki katmanlar işi, kaynağı ve artığı taşır.*

## Uygulama

Aşağıdaki iskelet, altın yolun zorunlu adımlarını yerel bir fonksiyonda sayar. Kubernetes örneği ekip ad alanını etiketler. Bulut örneği aynı sahip ve hizmet listesini yönetilen projeye taşır. Bağımlılık sürümlerini kursun sürüm tablosundan okuyun. Bu sayfa sürüm numarası yazmaz.

=== "Yerel"

    ```python
    from dataclasses import dataclass


    @dataclass(frozen=True)
    class AltinYol:
        ad: str
        adimlar: tuple[str, ...]


    YOL = AltinYol(
        ad="skor-servisi",
        adimlar=("depo", "deney", "egitim", "kayit", "yayin", "izleme"),
    )


    def eksik_adim(yol: AltinYol) -> tuple[str, ...]:
        zorunlu = ("depo", "egitim", "yayin")
        return tuple(adim for adim in zorunlu if adim not in yol.adimlar)
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Namespace
    metadata:
      name: skor-ekibi
      labels:
        platform.ml/tenant: skor
        platform.ml/yol: altin
    ```

=== "Bulut"

    ```yaml
    proje: skor-ekibi
    sahip: risk
    bolge_etiketi: veri-yerlesimine-gore
    hizmetler:
      - egitim
      - kayit
      - yayin
    izleme: acik
    ```


!!! warning "Sık yapılan hata"

- Her ekibe ayrı küme açıp ortak kayıt defterini boş bırakmak. Parça yüzey, sahibi olmayan model biriktirir.
- Altın yolu bir duyuruyla ilan edip şablonu, kotayı ve geri almayı aynı akışa bağlamamak.

!!! tip "Bulutta yapmak"

Yönetilen hesapta proje kimliğini, sahip etiketini ve kota tavanını yereldeki ad alanıyla aynı şemada tutun. Bölge seçimini veri yerleşimi kararına bağlayın. Pano ve depo kimliğini altyapı kodunda saklayın ki ortamlar arasında kaybolmasın.

## Kontrol

- [ ] Altın yolun depo, eğitim ve yayın adımlarını sırayla yazdım.
- [ ] Portal, orkestrasyon, hesaplama ve depolama için ayrı bir iş cümlesi kurdum.
- [ ] Süre iddiasını laboratuvar kaydına bıraktım, bu sayfada tamamlandı demedim.

## Daha fazlası

- [CNCF platform beyaz kitabı](https://tag-app-delivery.cncf.io/whitepapers/platforms/)
- [Backstage nedir](https://backstage.io/docs/overview/what-is-backstage)
- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/15-platform)
- [Ürün olarak platform](platform-as-product.md)
