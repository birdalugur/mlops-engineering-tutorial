---
title: "Modül 15.2 — İç geliştirici platformu"
description: "Backstage portalında iskelet üretici, servis kataloğu ve sahip kaydıyla iç geliştirici platformunu kurar."
tags: [backstage, katalog, şablon]
level: ileri
duration: 25 dk
---

# Modül 15.2 — İç geliştirici platformu

!!! abstract "Bu bölümde"

- İç geliştirici platformunun portal, şablon ve katalogdan oluştuğunu görürsünüz.
- İskelet üreticinin depo açarken sahip kaydını nasıl yazdığını izlersiniz.
- Katalog kaydı olmayan hizmetin operasyonda nasıl kaybolduğunu ayırırsınız.

## Neden

Yeni işe başlayan biri skor hizmetinin gecikmesini inceliyordu. Depo bulundu, pano bulundu, sahibi bulunamadı. README son çeyreğin takma adını taşıyordu. Nöbet kanalında üç kişi etiketlendi, ikisi başka ekibe geçmişti. Hizmet ayaktaydı. Müdahale, doğru insanın bulunmasını bekledi. Katalog satırı olsaydı sahip, yedek ve yaşam döngüsü aynı sayfada duracaktı.

İç geliştirici platformu, ekiplerin şablon ve katalog üzerinden iş aldığı portaldır. Kısa adı IDP olarak geçer. Backstage, CNCF altında gelişen açık kaynak geliştirici portalıdır. İskelet üretici, scaffolder, şablon sorularından depo ve dizin ağacı üreten sihirbazdır. Servis kataloğu, sahip, yaşam döngüsü ve bağımlılığı tutan envanterdir. Üçü birlikte durunca yeni hizmet bir sohbet konusu olmaktan çıkar, kayıtlı bir ürün parçası olur.

## Kavram

Katalog kaydı en az üç alan taşır. Ad, hizmetin kalıcı kimliğidir. Sahip, ekibin grup adıdır. Yaşam döngüsü deneysel, üretim veya emekli diye okunur. Bağımlılık, bu hizmetin hangi özellik deposuna ve hangi modele baktığını söyler. Alanlardan biri boşsa kayıt taslaktır. Taslak üretim nöbetine çıkmaz.

Şablon, altın yolun forma dökülmüş halidir. Sorduğu sorular azdır. Ad, sahip ve ortam yeter. Gerisi varsayılandır. Şablon çalışınca depo, CI iş akışı, deney dizini ve yayın girişi aynı anda oluşur. CI, birleşmeden önce çalışan sürekli bütünleştirme işidir. Şablon katalog kaydını yazmadan biterse sahip yine kaybolur. İki yazım aynı işlemde durur.

Küme işi çalıştırır. Portal işin sözleşmesini ve sahibini gösterir. Kubernetes üzerindeki hizmete konan kimlik notu, katalog kaydı ile çalışma zamanını birbirine bağlar. Not yoksa pano yeşildir, sahip sayfası boştur. Bağ, müdahale süresini kısaltan kayıttır.

Şablon deposu da bir ürün parçasıdır. Şablonun sahibi platform ekibidir. Şablon değişince mevcut projelerin güncellenmesi ayrı bir karardır. Güncelleme penceresi, kullanımdan kaldırma sayfasındaki duyuru düzeniyle aynı dile gelir. Sessiz şablon değişikliği, ekiplerin kopya depoda kalmasına yol açar. Değişiklik notu, kalkan bayrağı ve gelen varsayılanı söyler. Şablonun deneme sürümü önce platform ekibinin kendi projesinde açılır. Kırık bir varsayılan, bütün yeni ekiplerin ilk saatini uzatır.

```mermaid
sequenceDiagram
  participant Gel as Geliştirici
  participant Por as Portal
  participant Sca as İskelet üretici
  participant Kat as Katalog
  Gel->>Por: Şablon seçer
  Por->>Sca: Parametreleri iletir
  Sca-->>Gel: Depo adresini döner
  Sca->>Kat: Sahip kaydını açar
  Kat-->>Por: Kaydı tamamlar
```

Nasıl okunur? Dikey ok, geliştiricinin portalda şablon seçtiğini ve iskelet üreticinin depoyu geri verdiğini gösterir. Aynı üretici kataloğa sahip kaydını yazar, portal kaydın bittiğini görür.

![Geliştirici portalının platform katmanlarındaki yeri](../assets/svg/s15-1-platform-katman.svg)

*Şekil. Portal üst katmandadır. Şablon, katalog ve sahip bu katmanda durur. Alt katmanlar işi çalıştırır.*

## Uygulama

Yerel fonksiyon, ad, sahip ve yaşam döngüsü boşsa kaydı reddeder. Kubernetes hizmeti, katalog kimliğini bir not olarak taşır. Bulut sekmesi, şablonun sorduğu parametreleri ve kataloğa yazma isteğini aynı belgede tutar. Sürüm pinlerini sürüm tablosundan alın.

=== "Yerel"

    ```python
    def katalog_kaydi(ad: str, sahip: str, yasam: str) -> dict[str, str]:
        if not ad or not sahip or not yasam:
            raise ValueError("ad, sahip ve yasam zorunlu")
        return {"ad": ad, "sahip": sahip, "yasam": yasam}
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Service
    metadata:
      name: skor-api
      namespace: skor-ekibi
      annotations:
        backstage.io/kubernetes-id: skor-api
    spec:
      selector:
        app: skor-api
      ports:
        - name: http
          port: 80
          targetPort: 8080
    ```

=== "Bulut"

    ```yaml
    sablon: ml-proje
    parametreler:
      ad: skor-api
      sahip: risk-ekibi
      yasam: deneysel
    depo: skor-api
    kataloga_yaz: true
    ```


!!! warning "Sık yapılan hata"

- Şablonun depo açıp katalog kaydını atlaması. Dizin vardır, sahip yoktur.
- Sahip alanına kişisel takma ad yazmak. Kişi ekip değiştirince hizmet sahipsiz kalır.

!!! tip "Bulutta yapmak"

Yönetilen portalla küme aynı kimlik sağlayıcıyı kullanır. Grup adı katalogda ve rol bağında aynı yazılır. Kişisel hesap sahip alanına girmez. Şablon parametrelerinin adları ortamlarda değişmez.

## Kontrol

- [ ] Katalog kaydında ad, grup olarak sahip ve yaşam döngüsü alanlarını doldurdum.
- [ ] Şablonun depo ile sahip kaydını aynı akışta yazdığını kontrol ettim.
- [ ] Kümedeki hizmet notunun katalog kimliğiyle eşleştiğini doğruladım.

## Daha fazlası

- [Backstage nedir](https://backstage.io/docs/overview/what-is-backstage)
- [Backstage servis kataloğu](https://backstage.io/docs/features/software-catalog/)
- [Platform API](platform-api.md)
