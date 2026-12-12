---
title: "Modül 03.2 — Gereksinimler"
description: "Güvenilirlik, ölçek, bakım ve uyarlanabilirliği sayısal gereksinim cümlelerine çevirir."
tags: [gereksinim, guvenilirlik, olcek]
level: temel
duration: "25 dk"
---

# Modül 03.2 — Gereksinimler

!!! abstract "Bu bölümde"

    - Sözlü 'hızlı ve doğru olsun' isteğinin neden tasarım üretemediğini görürsünüz.
    - Dört kaliteyi ölçülebilir gereksinim cümlesine çevirirsiniz.
    - Çelişen gereksinimleri aynı tabloda görünür kılar, seçimi karar kaydına bırakırsınız.

## Neden

Tasarım toplantısı 'sistem güvenilir, ölçeklenebilir ve kolay bakım yapılır olsun' cümlesiyle kapanır. Altı hafta sonra gece yarısı modeli güncellemek iki kişilik bir nöbet ister, çünkü eğitim kodu tek bir dizüstü yoluna bağlıdır. Yük iki katına çıkınca p99 üç saniyeye çıkar. Uyarlanabilirlik ise hiç yazılmamıştır; etiket dağılımı kayınca kimse bunu bir gereksinim ihlali saymaz.

Gereksinim, sıfat değil, sınanabilir cümledir. Kim, hangi yükte, hangi sürede, hangi hata payıyla, hangi değişiklik maliyetini kabul eder. Bu cümleler yazılınca mimari seçimi tartışması kısalır. Yazılmazsa her inceleme kişisel tercihe döner.

## Kavram

Güvenilirlik, sistemin hatalı veya geç kararı ne sıklıkla ve ne bedelle ürettiğidir. İstek başarısız olunca son iyi skorun kullanılması, isteğin düşmesi veya kurala geri dönülmesi ayrı gereksinimlerdir. Hangisinin seçildiği, yanlış kararın bedeline bağlıdır. Bedel yüksekse sistem sessizce eski skoru basmaz, açık bir geri dönüş yolu yazar.

Ölçek, yük arttığında ilan edilen gecikme ve doğruluk bandının korunmasıdır. Yük, istek sayısı, olay sayısı veya gece işinin satır sayısı olarak yazılır. 'Büyüyebilir' cümlesi ölçek değildir. İki kat yükte p99 tavanının aynı kalması ölçek cümlesidir.

Bakım, başka bir ekibin sistemi değiştirebilme maliyetidir. Tasarım dokümanı, tek komutluk eğitim, sürüm kaydı ve karar kaydı bu maliyeti düşürür. Bakım gereksinimi, 'yeni bir özellik tanımı bir incelemede yayına çıkar' gibi bir süreyle yazılır. Süre, umut olarak değil, mevcut ekip düzeniyle sınanır.

Uyarlanabilirlik, dağılım kayınca sistemin bunu görmesi ve yeni bir sürümün kapıdan geçebilmesidir. Gereksinim, izlenecek sinyali ve yeniden eğitimin başlama koşulunu adlandırır. Koşul yazılmazsa Drift grafiği bir pano süsü olarak kalır. Dört gereksinim çelişebilir: çok sık yeniden eğitim, bakım yükünü ve maliyeti artırır. Çelişki tabloda durur, karar kaydı birini seçer.

```mermaid
mindmap
  root((Gereksinim))
    Guvenilirlik
    Olcek
    Bakim
    Uyarlanabilirlik
```

**Nasıl okunur?** Kök, dört kaliteyi yan yana koyar. Her dal, tasarım dokümanında ayrı bir sınanabilir cümleye iner. Dallar birbirinin yerine geçmez; çelişki karar kaydında çözülür.

![Tasarım dokümanı şablonu](../assets/svg/s03-3-design-doc.svg)

*Şekil. Gereksinim cümleleri, tasarım dokümanının üst bölümünde metrik ve mimariden önce durur.*


Gecikme sayısı [SLO sayfasında](gecikme-slo.md) bütçeye ayrılır. Uyarlanabilirliğin veri tarafı [veri akışı](veri-akisi.md) sayfasında, izleme tarafı sonraki Drift modülüne bırakılır. Şablon [design doc](design-doc.md) içine aynen taşınır.

## Uygulama

Gereksinim listesi, sıfatsız cümle kabul eder. Yük ve süre alanları boşsa kayıt reddedilir.

=== "Yerel"

    ```python
    from pydantic import BaseModel, Field


    class Gereksinim(BaseModel):
        kalite: str
        cumle: str = Field(min_length=20)
        olcu: str
        yuk: str
    ```

=== "Kayıt"

    ```yaml
    gereksinimler:
      - kalite: guvenilirlik
        cumle: skor servisi dusunce son iyi skor en fazla on dakika kullanilir
        olcu: geri_donus_dakika
        yuk: normal
      - kalite: olcek
        cumle: iki kat istekte p99 yuz yirmi milisaniyenin altinda kalir
        olcu: p99_ms
        yuk: "2x"
    ```

Her satır tek bir ölçü taşır. 'Hızlı ve doğru' gibi birleşik sıfatlar parçalanır. Çelişen iki satır, karar kaydının `secilmeyen` alanına aday olur.

!!! warning "Sık yapılan hata"

    Gereksinimi sıfat listesi olarak bırakmak, incelemede herkese farklı bir sistem hayal ettirir.

    Uyarlanabilirliği 'sonra izleriz' diye dokümandan çıkarmak, dağılım kaydığında ihlal sayılacak bir eşik bırakmaz.

!!! tip "Bulutta yapmak"

    Aynı cümleler yönetilen hizmetin kotasına bağlanır. İki kat yük, otomatik ölçek deneyinin giriş koşuludur. Bulut panosu, gereksinimdeki ölçüyü grafik başlığı yapar. Pano varsa ama cümle yoksa gereksinim hâlâ yazılmamıştır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Dört kalitenin her biri için en az bir sınanabilir cümle var.
- [ ] Her cümlede ölçü ve yük birlikte yazıyor.
- [ ] Çelişen iki gereksinim, bir karar kaydında görünüyor.

## Daha fazlası

- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
- [Google SRE: SLO](https://sre.google/sre-book/service-level-objectives/)
