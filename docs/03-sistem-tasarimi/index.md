---
title: "Modül 03 — ML Sistem Tasarımı"
description: "İş hedefini metrik, mimari ve hizmet düzeyi hedefiyle bir tasarım dokümanına bağlar."
tags: [tasarim, slo, mimari, metrik]
level: temel
duration: "20 dk"
---

# Modül 03 — ML Sistem Tasarımı

!!! abstract "Bu bölümde"

    - Doğru skorun yanlış kararda nasıl zarar yazdığını bir yayın sahnesinde görürsünüz.
    - Problem, metrik, mimari, gecikme ve maliyet kararlarının tek dokümanda birleştiğini öğrenirsiniz.
    - Modül sonunda üç sayfalık bir tasarım dokümanı ve karar kaydı hedefini netleştirirsiniz.

## Neden

Öneri ekibi çevrimdışı AUC değerini iki puan yükseltir ve modeli aynı hafta yayar. Ürün yöneticisi ertesi hafta sepete ekleme oranının düştüğünü söyler. Model, sık tıklanan ucuz ürünleri öne çıkarmıştır. Gecikme bütçesi de aşılmıştır çünkü özellik okuması istek yoluna senkron konmuştur. Kimse iş hedefini, koruma metriğini ve gecikme tavanını aynı sayfada yazmamıştır.

Bu modül o sayfayı zorunlu kılar. İş hedefi bir öğrenme hedefine, hedef bir metriğe, metrik bir mimariye bağlanır. SLO (hizmet düzeyi hedefi) gecikme ve kullanılabilirlik için sayısal tavan yazar. Maliyet, hızlandırıcı ile işlemci seçimini aynı dokümana koyar. Karar kaydı, seçilmeyen yolu da saklar. Sonraki veri ve servis modülleri bu dokümanın cümlelerine oturur.

## Kavram

Sistem tasarımı, modeli seçmeden önce sistemin işini tanımlar. Girdi, karar, gecikme, hata bedeli ve geri bildirim döngüsü yazılır. Model, bu çerçevenin içindeki bir bileşendir. Çerçeve yoksa her iyileştirme, ölçülen skorun yönünde sistemi iter ve işi ters yöne götürebilir.

Dört kalite birlikte istenir: güvenilirlik, ölçek, bakım ve uyarlanabilirlik. Güvenilirlik, hatalı kararın bedelini sınırlar. Ölçek, yük arttığında gecikmenin ilan edilen bantta kalmasıdır. Bakım, başka bir ekibin sistemi altı ay sonra değiştirebilmesidir. Uyarlanabilirlik, veri dağılımı kayınca sistemin bunu görmesi ve yeniden eğitilebilmesidir. Drift (verinin veya ilişkinin zamanla kayması) bu son maddenin izleme adıdır.

Mimari, kararın ne zaman üretildiğini seçer. Toplu skor gece yazılır, istek anında okunur. Çevrimiçi skor istek yolunda hesaplanır. Akış, olay geldikçe ara durumu günceller. Seçim, etiketin ne kadar geç geldiğine ve yanlış kararın anlık bedeline bağlıdır. Tek bir desen her probleme giydirilmez.

Tasarım dokümanı bu kararların tek yüzüdür. Problem, metrik, veri, mimari, SLO, maliyet, risk ve açık sorular aynı metinde durur. Karar kaydı, 'neden bu yol' sorusunun kısa halidir. İkisi de koddan önce incelenir. Kod, dokümanın uygulanmasıdır.

```mermaid
flowchart LR
  A["İş hedefi"] --> B["Öğrenme hedefi"]
  B --> C["Metrik"]
  C --> D["Mimari"]
  D --> E["SLO"]
  E --> F["Tasarım dokümanı"]
```

**Nasıl okunur?** Ok, iş hedefinin öğrenme hedefine, oradan metriğe, mimariye ve hizmet düzeyi hedefine indiğini gösterir. Tasarım dokümanı bu zincirin yazıldığı yerdir.

![Modül 03 kapak görseli](../assets/svg/s03-banner.svg)

*Şekil. Sistem tasarımı, iş hedefinden hizmet düzeyi hedefine giden karar hattını tek kapakta toplar.*

![Modülün kurstaki yeri](../assets/svg/s03-konum.svg)

*Şekil. Modül 03, mühendislik temellerinden sonra ve veri yönetiminden önce durur.*

![Gecikme bütçesi](../assets/svg/s03-1-gecikme-butcesi.svg)

*Şekil. İstek süresi ağ, özellik okuma, model ve son işlem arasında paylaşılır.*


Parçalar ayrı sayfalardadır: [problem çerçeveleme](problem-cerceveleme.md), [gereksinimler](gereksinimler.md), [metrikler](metrikler.md), [mimari desenler](mimari-desenler.md), [gecikme ve SLO](gecikme-slo.md). Doküman şablonu [design doc](design-doc.md) sayfasında, kapanış [kontrol listesinde](kontrol-listesi.md) durur. Terimler [sözlüğe](../ek/sozluk.md) bakar.

## Uygulama

Aşağıdaki kayıt, bir kararın seçilmeyen yolunu da saklar. Alanlar boşsa doküman incelemesi açılmaz.

=== "Yerel"

    ```python
    from pydantic import BaseModel, Field


    class KararKaydi(BaseModel):
        baslik: str = Field(min_length=8)
        sorun: str
        karar: str
        secilmeyen: str
        sonuc: str
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: slo-butce
    data:
      p99_ms: "120"
      uygunluk: "0.995"
    ```

`p99_ms` isteğin yüzde doksan dokuzunun altında kalacağı milisaniye tavanıdır. Uygunluk, aylık başarılı istek oranının hedefidir. İkisi de tasarım dokümanındaki cümleyle aynı sayıyı taşır. Sayı, kod sabiti olarak dağınık yerlerde yeniden tanımlanmaz.

!!! warning "Sık yapılan hata"

    Çevrimdışı skoru yükseltti diye modeli yaymak, koruma metriği ve gecikme tavanı yazılmadan iş hedefini tersine çevirebilir.

    Karar kaydına yalnız seçilen yolu yazmak, altı ay sonra aynı tartışmayı aynı eksik bilgiyle yeniden açar.

!!! tip "Bulutta yapmak"

    Doküman repoda kalır. Yönetilen bir model hizmeti, aynı SLO sayılarını izleme panosunun eşiği yapar. Bulut seçimi, dokümandaki maliyet satırı yazıldıktan sonra gelir. Yerelde hesaplanan gecikme bütçesi, uzak hizmetin p99 grafiğiyle aynı parçalara ayrılır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] İş hedefi, öğrenme hedefi ve tek bir birincil metrik aynı sayfada yazıyor.
- [ ] Gecikme tavanı ve uygunluk hedefi sayı olarak duruyor.
- [ ] En az bir karar kaydı, seçilmeyen yolu ve gerekçesini içeriyor.

## Daha fazlası

- [Makine öğrenmesi sistem tasarımı](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
- [Google SRE: SLO](https://sre.google/sre-book/service-level-objectives/)
