---
title: "Modül 03.4 — Mimari desenler"
description: "Toplu, çevrimiçi, akış, uç cihaz ve melez skor üretiminin karar yerini seçer."
tags: [batch, online, streaming, edge]
level: temel
duration: "30 dk"
---

# Modül 03.4 — Mimari desenler

!!! abstract "Bu bölümde"

    - Aynı modeli her istek yoluna koymanın gecikmeyi ve maliyeti nasıl şişirdiğini görürsünüz.
    - Toplu, çevrimiçi, akış, uç ve melez desenlerin karar anını ayırırsınız.
    - Etiket gecikmesi ve hata bedeline göre bir desen seçip kayda yazarsınız.

## Neden

Talep tahmini günde bir kez yeterlidir. Ekip yine de her mağaza sorgusunda modeli çağırır. Özellikler gece değişmektedir, skor gün boyu aynı kalabilir. İstek yolu gereksiz yere modelin süresini bütçeden yer. Tersi de olur: dolandırıcılık skoru gece tablosuna yazılır, sabah yakalanması gereken işlem öğlene kadar açık kalır.

Desen, skorun üretildiği andır. An, kararın tazelik ihtiyacıyla seçilir. Seçim yazılmazsa varsayılan, en pahalı yol olan çevrimiçi çağrı olur. Bu sayfa, varsayılanı bilinçli bir kayda çevirir.

## Kavram

Toplu desen, skoru karar anından önce hesaplar ve bir tabloya yazar. İstek, modeli çağırmaz, satırı okur. Gecikme düşüktür, tazelik tablo yenilenene kadardır. Etiket zaten geç geliyorsa ve karar dakikalar içinde değişmiyorsa toplu desen yeter.

Çevrimiçi desen, istek anında özellik okur ve skor üretir. Tazelik yüksektir, gecikme bütçesi dardır. Yanlış kararın bedeli anlıksa ve özellikler istek anında biliniyorsa bu desen gerekir. Bütçe, özellik okuma ile model süresinin toplamına sığmalıdır.

Akış deseni, olayı geldikçe ara durumu günceller. Skor, durumun son halinden okunur. Pencere, geç gelen olayı ne kadar bekleyeceğini yazar. Uç cihaz deseni, skoru verinin yanında üretir; ağ gidip gelmez, model küçük ve sürüm dağıtımı ayrıca tasarlanır. Melez desen, aday kümesini toplu üretir, sıralamayı çevrimiçi yapar. Melez, iki bütçeyi aynı istekte karıştırmaz; her parçanın kendi tazeliği yazılır.

Seçim üç soruyla daralır. Karar ne kadar eski bir skoru kabul eder. Yanlış kararın bedeli ne zaman gerçekleşir. Özellik, karar anında mı yoksa önceden mi bilinir. Cevaplar desen kaydına girer. Aynı ürünün iki kararı iki desen kullanabilir: gece tahmini toplu, ödeme anındaki dolandırıcılık çevrimiçi.

```mermaid
flowchart TD
  A["Karar ne kadar taze"] --> B{"Dakika içi mi"}
  B -->|hayır| C["Toplu skor"]
  B -->|evet| D{"Özellik istek anında mı"}
  D -->|evet| E["Çevrimiçi skor"]
  D -->|kısmen| F["Melez desen"]
```

**Nasıl okunur?** İlk soru tazeliktir. Dakika içi gerekmiyorsa toplu skor yeter. Gerekliyorsa özelliğin istek anında bilinip bilinmediği çevrimiçi ile melez yolu ayırır.

![Gecikme bütçesi](../assets/svg/s03-1-gecikme-butcesi.svg)

*Şekil. Çevrimiçi desende bütçe ağ, özellik, model ve son işlem arasında bölünür; toplu desende istek yolu yalnız okumadır.*


Bütçenin sayısal paylaşımı [gecikme ve SLO](gecikme-slo.md) sayfasındadır. Eğitim ile servis özelliğinin ayrışması [veri akışı](veri-akisi.md) ve [Feature Store](../05-feature-store/index.md) modülüne gider. Akışın olay omurgası, orkestrasyon modülünün konusu olarak burada yalnızca desen düzeyinde kalır.

## Uygulama

Kayıt, deseni ve kabul edilen tazeliği birlikte tutar. Tazelik, desenin vaadiyle çelişirse kayıt reddedilir.

=== "Yerel"

    ```python
    from pydantic import BaseModel, Field


    class DesenKaydi(BaseModel):
        karar: str
        desen: str
        tazelik_dakika: int = Field(ge=0)
        gerekce: str

        def tutarli_mi(self) -> bool:
            if self.desen == "toplu" and self.tazelik_dakika < 5:
                return False
            if self.desen == "cevrimici" and self.tazelik_dakika > 5:
                return False
            return True
    ```

=== "Kayıt"

    ```yaml
    kararlar:
      - karar: magaza talep tahmini
        desen: toplu
        tazelik_dakika: 1440
        gerekce: siparis penceresi gunluk
      - karar: odeme dolandiriciligi
        desen: cevrimici
        tazelik_dakika: 0
        gerekce: islem aninda red veya onay
    ```

`tutarli_mi` kaba bir kapıdır, iş kuralının yerine geçmez. Asıl gerekçe düz yazıdadır. İki karar aynı model ailesini kullansa bile desen satırları ayrı durur.

!!! warning "Sık yapılan hata"

    Günlük tazelik yeten bir kararı çevrimiçi yola koymak, istek bütçesini model süresiyle doldurur.

    Dolandırıcılık gibi anlık bedeli olan kararı gece tablosuna yazmak, tablonun yenilenmesine kadar riski açık bırakır.

!!! tip "Bulutta yapmak"

    Toplu desen bir zamanlanmış iş, çevrimiçi desen bir servis, akış deseni bir olay tüketicisi olarak kurulur. Yönetilen hizmet bu üçünden birini varsayılan seçtirir. Varsayılan, kayıttaki tazelik cümlesiyle çelişiyorsa kayıt kazanır. Uç cihaz modeli, servis imajından ayrı bir paket olarak sürüm alır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Her karar için desen ve kabul edilen tazelik aynı satırda yazıyor.
- [ ] Toplu ile çevrimiçi seçiminin gerekçesi hata bedeline bağlanmış.
- [ ] Melez desende aday üretimi ile sıralamanın tazelikleri ayrı yazılmış.

## Daha fazlası

- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
- [Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)
