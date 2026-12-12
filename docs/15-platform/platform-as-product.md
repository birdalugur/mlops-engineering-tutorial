---
title: "Modül 15.1 — Platform as a Product"
description: "Kullanıcı araştırması, altın yol, geliştirici deneyimi ve benimseme metriğiyle platformu ürün gibi işletir."
tags: [platform, benimseme, araştırma]
level: ileri
duration: 25 dk
---

# Modül 15.1 — Platform as a Product

!!! abstract "Bu bölümde"

- İç platformu bir araç yığını olarak durdurup ürün işletimine alırsınız.
- Görüşme, gölge izleme ve ilk saat sürtünmesini yol kaydına çevirirsiniz.
- Benimseme oranını özellik sayısından ayrı bir ölçü olarak okursunuz.

## Neden

Platform ekibi çeyrek boyunca on iki ekran ekledi. Yeni bir skor projesi açan araştırmacı ilk saatte yine üç kişiye yazdı. Şablon menüsü duruyordu. İlk soru, hangi şablonun üretim sayıldığı, cevapsızdı. Araştırmacı menüyü kapattı ve geçen çeyreğin deposunu kopyaladı. Kopya depoda kota etiketi, değerlendirme kapısı ve sahip alanı yoktu. Ekran sayısı artmış, ilk başarılı eğitim gecikmişti.

Platform as a Product, platformun iç müşteriye ürün gibi sunulmasıdır. İç müşteri, model üreten ekiptir. Ürünün vaadi altın yoldur. Altın yol, golden path, destek kuyruğu olmadan izlenen varsayılan sıradır. Geliştirici deneyimi, kısa adıyla DevEx, işin bitme süresi, el değiştirme sayısı ve yeniden deneme sayısıdır. Bu üçü bir slaytta yan yana durunca yol haritası özellik listesinden çıkar, sürtünme listesine oturur.

## Kavram

Kullanıcı araştırması üç kanıt toplar. Görüşme, ekibin kendi cümlesiyle tıkanan adımı söyler. Gölge izleme, yeni projenin ilk saatini sessizce kaydeder. Bilet dökümü, hangi sorunun tekrar ettiğini sayar. Üç kanal aynı cümleyi veriyorsa sürtünme gerçektir. Tek bir anket, tek başına yol değiştirmez. Not, bir sonraki şablon sorusuna veya silinen bir alana dönüşünce araştırma kapanır.

Benimseme metrikleri şablonun kullanılıp kullanılmadığını söyler. Yeni projelerin kaçı altın yoldan açıldı. İstek ile ilk eğitim işi arasındaki süre ne kadar. Proje başına destek bileti kaç. Şablonu açıp yarıda bırakan kaç ekip var. Özellik sayacı ayrı bir sayıdır. Radar, altın yol, kendi kendine hizmet, güvenilirlik, maliyet, güvenlik ve belgeler eksenlerinde hedefi ile erken hali yan yana koyar.

Yol haritası şimdi, sıradaki ve sonra diye üç cebe ayrılır. Şimdi, ölçülen sürtünmeyi azaltan tek iştir. Sıradaki, benimseme eşiği geçilince açılır. Sonra, çekirdek yolu kalabalıklaştırmadan bekler. Her madde bir sahip, bir ölçü ve bir vazgeçme koşulu taşır. Vazgeçme koşulu yazılmamış madde vitrinde kalır. Ürün sahibi bu cebi platform nöbetinden ayrı tutar.

Altın yol kısa olmak zorundadır çünkü ilk saat sabrı kısadır. Zorunlu soru sayısı, ekibin kopya depo açma isteğinden küçük tutulur. İsteğe bağlı gelişmiş ayar, varsayılanın altında gizlenir. Varsayılan, kota, sahip, deney alanı ve yayın girişini birlikte getirir. Ekip varsayılanı bilinçli değiştirirse katalogda sapma notu durur.

```mermaid
flowchart TD
  A["Görüşme"] --> B["Sürtünme kaydı"]
  B --> C["Altın yol"]
  C --> D["Şablon"]
  D --> E["Benimseme ölçümü"]
  E --> F["Yol haritası"]
```

Nasıl okunur? Yukarıdan aşağı ok, araştırmanın sürtünme kaydına, oradan şablona ve ölçüye indiğini gösterir. Yol haritası ölçünün altına oturur, ekran sayısının üstüne çıkmaz.

![Altın yol, hizmet, güvenilirlik, maliyet, güvenlik ve belgeler radarı](../assets/svg/s15-3-platform-radar.svg)

*Şekil. Hedef çokgen ile erken platform çokgeni aynı eksenlerde okunur. Benimseme, eksenlerin ortak sonucudur.*

## Uygulama

Yerel fonksiyon, altın yoldan açılan proje oranını hesaplar ve eşiğe göre yolu sürdürme kararını döndürür. Eşik, organizasyonun kendi kaydıdır. Bu sayfa hazır bir yüzde uydurmaz. Kubernetes kaydı yolun adımlarını tutar. Bulut olayı, süre ve el değiştirme ölçümünü aynı şemayla taşır.

=== "Yerel"

    ```python
    def benimseme_orani(altin_yol: int, toplam: int) -> float:
        if toplam <= 0:
            raise ValueError("toplam proje sifirdan buyuk olmali")
        if altin_yol < 0 or altin_yol > toplam:
            raise ValueError("altin yol sayisi toplam ile celisir")
        return altin_yol / toplam


    def karar(oran: float, esik: float) -> str:
        if oran >= esik:
            return "yolu_surdur"
        return "surdunmeyi_azalt"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: altin-yol
      namespace: platform
    data:
      adimlar: |
        depo
        deney
        egitim
        kayit
        yayin
        izleme
    ```

=== "Bulut"

    ```yaml
    olay: proje_olustu
    kaynak: sablon
    ekip: risk
    yol: altin
    olcum:
      sure: true
      el_degisimi: true
    ```


!!! warning "Sık yapılan hata"

- Özellik sayısını benimseme saymak. Kullanılmayan şablon, yol haritasında tamamlanmış görünür.
- Görüşme notunu bir şablon değişikliğine bağlamadan yeni portal ekranı eklemek.

!!! tip "Bulutta yapmak"

Yönetilen portalda olay adını yereldekiyle aynı tutun. Kullanıcı kimliğini olay etiketine yazmayın. Ekip, şablon adı ve süre yeter. Ham not, nesne deposunda erişim sınırıyla durur. Pano kimliği altyapı kodundadır.

## Kontrol

- [ ] Görüşme, gölge izleme ve bilet dökümünden en az bir kanıt cümlesi yazdım.
- [ ] Benimseme için oran, süre ve bilet sayısını ayrı ayrı adlandırdım.
- [ ] Yol haritasında şimdi maddesine bir ölçü ve bir vazgeçme koşulu ekledim.

## Daha fazlası

- [CNCF platform beyaz kitabı](https://tag-app-delivery.cncf.io/whitepapers/platforms/)
- [Team Topologies](https://teamtopologies.com/)
- [İç geliştirici platformu](idp.md)
