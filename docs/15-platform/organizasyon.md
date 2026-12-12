---
title: "Modül 15.9 — Organizasyon"
description: "Platform ekibinin yol haritasını Team Topologies etkileşim biçimleriyle akış hizalı ekiplere bağlar."
tags: [ekip, yol-haritası, topoloji]
level: ileri
duration: 25 dk
---

# Modül 15.9 — Organizasyon

!!! abstract "Bu bölümde"

- Platform ekibini bilet kuyruğundan ayırıp ürün ekibi olarak okursunuz.
- Dört ekip türünü ve üç etkileşim biçimini yerleştirirsiniz.
- Yol haritasının şimdi, sıradaki ve sonra ceplerini görünür tutarsınız.

## Neden

Platform kanalı bir kuyruk oldu. Her soru bir biletti. Şablon iyileştirmesi iki aydır sıradaydı çünkü nöbet, kopya depo sorularını yanıtlıyordu. Akış hizalı skor ekibi bekledi, sonra kendi kümesini açtı. Platform ekibi meşguldü, ürünü ilerlemiyordu. Kuyruk doluluğu, yol haritasının yerini almıştı.

Team Topologies, ekiplerin iş akışına göre dizildiği organizasyon modelidir. Dört ekip türü vardır. Akış hizalı ekip, ürün değerini uçtan uca taşır. Platform ekibi, altın yolu hizmet olarak sunar. Kolaylaştırıcı ekip, geçici yardımla bir yeteneği yerleştirir ve çekilir. Karmaşık alt sistem ekibi, özellik deposu gibi dar bir uzmanlığı işletir. Etkileşim biçimi, bu ekiplerin nasıl konuştuğunu sabitler.

## Kavram

Üç etkileşim biçimi yeter. İş birliği, iki ekibin kısa süre aynı işin başında durmasıdır. Kolaylaştırma, bir ekibin diğerine öğretip çıkmasıdır. Hizmet olarak sunum, İngilizce adıyla X-as-a-service, tüketen ekibin kuyruğa girmeden hazır yolu kullanmasıdır. Altın yol bu üçüncü biçimdir. Her iş birliği uzun sürerse platform yine kuyruk olur. Hizmet yüzü, şablon ve komuttur.

Platform ekibi küçüktür ve ürün sahibi vardır. Ürün sahibi iç müşterinin sürtünmesini önceler. Nöbet, yolu ayakta tutar. Yol haritası nöbetten ayrı bir artefakttır. Şimdi cebi tek bir ölçülü iş taşır. Sıradaki, benimseme eşiğinden sonra açılır. Sonra, sanal küme gibi ağır sınırları bekletir. Cepler görünür olunca skor ekibi neyi beklediğini bilir.

Kolaylaştırıcı ekip, yeni bir değerlendirmenin ilk kurulumunda yanına oturur, belgesini bırakır ve çıkar. Karmaşık alt sistem ekibi özellik tanımının doğruluğundan sorumludur. Skor panosu akış hizalı ekibin işidir. Akış hizalı ekip modelin iş metriğinin sahibidir. Sınırlar yazılmazsa herkes her bilete bakar. Yazılınca radarın belgeler ve altın yol eksenleri dolmaya başlar.

Ekip türü bir unvan listesi olarak kalmaz. Etkileşim, katalogdaki sahip alanına da yansır. Platformun sahip olduğu şey şablon, katalog ve kota kaydıdır. Skor ekibinin sahip olduğu şey model ve iş eşiğidir. Karışıklık, güvenilirlik sayfasındaki yanlış uyanmanın organizasyon halidir. Ürün sahibi cepleri düzenli gözden geçirir. Dolu nöbet, cebi ertelemek için tek başına gerekçe olmaz.

```mermaid
mindmap
  root((Organizasyon))
    Platform ekibi
      Yol haritası
      Altın yol
      Destek saati
    Akış hizalı ekip
      Ürün değeri
      Kısa kuyruk
    Kolaylaştırıcı ekip
      Geçici yardım
    Karmaşık alt sistem
      Dar uzmanlık
    Etkileşim
      İş birliği
      Hizmet olarak
      Kolaylaştırma
```

Nasıl okunur? Kök, organizasyondur. Dallar platform ekibini, akış hizalı ekibi, kolaylaştırıcıyı, karmaşık alt sistemi ve etkileşim biçimlerini ayırır. Hizmet olarak sunum, altın yolun etkileşim adıdır.

![Ekip olgunluğunun belgeler ve altın yol eksenleri](../assets/svg/s15-3-platform-radar.svg)

*Şekil. Belgeler ve altın yol zayıfsa ekip kuyrukla çalışıyordur. Hedef çokgen bu iki ekseni doldurur.*

## Uygulama

Yerel sözlük dört ekip türünü etkileşim adına bağlar. Kubernetes etiketi platform ad alanını hizmet olarak işaretler. Bulut belgesi şimdi, sıradaki ve sonra ceplerini yazar. Cepler tarih uydurmaz. Ölçü, benimseme sayfasındaki oran ve süredir.

=== "Yerel"

    ```python
    ETKILESIM = {
        "akis_hizali": "isbirligi",
        "platform": "hizmet_olarak",
        "kolaylastirici": "kolaylastirma",
        "karmasik_altsistem": "kolaylastirma",
    }


    def hizmet_yuzu(ekip: str) -> str:
        return ETKILESIM[ekip]
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Namespace
    metadata:
      name: platform
      labels:
        team.topology/type: platform
        team.topology/interaction: hizmet-olarak
    ```

=== "Bulut"

    ```yaml
    sahip: platform-ekibi
    simdi:
      - altin-yol
    siradaki:
      - kota-panosu
    sonra:
      - sanal-kume
    ```


!!! warning "Sık yapılan hata"

- Platform ekibini yalnızca bilet yanıtlayan bir kuyruk olarak bırakmak. Altın yol sırada bekler.
- Kolaylaştırıcı ekibi kalıcı işletmeci yapmak. Geçici yardım, sahiplik olarak kalır.

!!! tip "Bulutta yapmak"

Yönetilen portalda grup adlarını ekip türüyle etiketleyin. Şablonun sahibi platform grubudur. Model kaydının sahibi akış hizalı gruptur. Aynı kişiyi iki gruba yazmak gerekiyorsa etkileşim süresi katalogda görünür olsun.

## Kontrol

- [ ] Dört ekip türünü ve üç etkileşim biçimini kendi cümlemle yazdım.
- [ ] Yol haritasında şimdi, sıradaki ve sonra ceplerini ayırdım.
- [ ] Şablonun sahibi ile modelin sahibini ayrı gruplar olarak kaydettim.

## Daha fazlası

- [Team Topologies](https://teamtopologies.com/)
- [CNCF platform beyaz kitabı](https://tag-app-delivery.cncf.io/whitepapers/platforms/)
- [Ürün olarak platform](platform-as-product.md)
