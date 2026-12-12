---
title: "Modül 03.7 — Maliyet"
description: "İşlemci, hızlandırıcı, spot kapasite ve yönetilen hizmet seçimini tek maliyet satırında karşılaştırır."
tags: [maliyet, gpu, kapasite]
level: temel
duration: "25 dk"
---

# Modül 03.7 — Maliyet

!!! abstract "Bu bölümde"

    - Gece bir kez çalışan işin neden gün boyu hızlandırıcı tuttuğunu görürsünüz.
    - İşlemci, hızlandırıcı, kesintili kapasite ve yönetilen hizmetin maliyet satırını kurarsınız.
    - Getiri ile fatura aynı tabloda durmadan mimariyi kilitlemezsiniz.

## Neden

Talep modeli saatte on dakika eğitilir, geri kalan sürede hızlandırıcı boş bekler. Aylık fatura, modelin getirisinin üzerindedir. Ekip hızlandırıcıyı 'ileride lazım olur' diye sürekli açık tutmuştur. Aynı iş, işlemci üzerinde kırk dakikada bitmekte ve gece penceresine sığmaktadır.

Maliyet satırı, bu seçimi duyguya bırakmaz. Hesap birimi, süre ve birim fiyat yazılır. Kesintili kapasite, işin yarıda kesilmeye dayanıp dayanmadığıyla seçilir. Yönetilen hizmetin işletme süresi ile kendi kurulan yığının nöbet süresi aynı satırda durur. Getiri bu sayının altındaysa desen sadeleşir.

## Kavram

Hesap maliyeti, kaynak çarpı süredir. İşlemci saati ile hızlandırıcı saati farklı birim fiyattır. Model küçük ve veri sığıyorsa işlemci saati yeter. Büyük bir ağ veya yoğun bir gömme eğitimi hızlandırıcı ister. İstem, 'boş durmasın' diye değil, pencereye sığma hesabıyla açılır.

Kesintili kapasite ucuzdur ve geri alınabilir. İş, kaldığı yerden sürebiliyorsa bu kapasite uygundur. Tek seferlik ve kontrol noktası olmayan bir eğitim, kesintide başa döner ve ucuzluk kaybolur. Kontrol noktası, maliyet seçeneğinin teknik koşuludur.

Yönetilen hizmet, hesap faturasına işletme süresini ekler. Kendi kurulan yığın, hesap faturasını düşürüp nöbet ve yama süresini yükseltebilir. Karşılaştırma yalnız saat ücretine bakmaz. Ayda harcanan insan saati de satırdır. Küçük bir ekipte insan saati genellikle baskındır.

Skor yolu da maliyet taşır. Çevrimiçi desen, istek başına süreyi gün boyu çoğaltır. Toplu desen, gece bir kez yazar ve isteği okumaya indirir. Desen sayfasındaki tazelik ile bu sayfadaki fatura birlikte okunur. Tazelik gerekmiyorsa ucuz olan desen seçilir.

```mermaid
flowchart TD
  A["İş penceresi"] --> B["İşlemci süresi"]
  A --> C["Hızlandırıcı süresi"]
  C --> D{"Kontrol noktası var mı"}
  D -->|evet| E["Kesintili kapasite"]
  D -->|hayır| F["Kesintisiz kapasite"]
  B --> G["Maliyet satırı"]
  E --> G
  F --> G
```

**Nasıl okunur?** İş penceresi iki süre üretir. Hızlandırıcı yolu, kontrol noktası varsa kesintili kapasiteye, yoksa kesintisiz kapasiteye iner. İki yol da aynı maliyet satırında buluşur.

![Tasarım dokümanı şablonu](../assets/svg/s03-3-design-doc.svg)

*Şekil. Maliyet satırı, tasarım dokümanında mimari ile SLO arasında durur.*


Desenin tazelik gerekçesi [mimari desenler](mimari-desenler.md) sayfasındadır. Hızlandırıcının kümedeki işletmesi bu modülün dışındadır; burada yalnız seçim satırı yazılır. Fiyat sayısı uydurulmaz, kurumun kendi tarifesinden yapıştırılır.

## Uygulama

Karşılaştırma, süreyi birim fiyatla çarpar. Fiyatlar çağırandan gelir; kod içine tarife gömülmez.

=== "Yerel"

    ```python
    def aylik_maliyet(saat: float, birim_fiyat: float, gun: int = 30) -> float:
        if saat < 0 or birim_fiyat < 0:
            raise ValueError("negatif girdi")
        return saat * birim_fiyat * gun


    def ucuz_yol(secenekler: dict[str, float]) -> str:
        return min(secenekler, key=secenekler.get)
    ```

=== "Kayıt"

    ```yaml
    is: talep-egitimi
    pencere_dakika: 180
    secenekler:
      islemci:
        saat: 0.7
      hizlandirici:
        saat: 0.15
        kesintili: true
        kontrol_noktasi: true
    ```

`ucuz_yol` yalnız verilen sözlüğü sıralar. Tarife repoda sabitlenmez, çünkü fiyat değişir ve bu eğitim fiyat ilan etmez. Kayıt, pencerenin kesintili kapasiteye uyup uymadığını `kontrol_noktasi` ile gösterir.

!!! warning "Sık yapılan hata"

    Boş hızlandırıcıyı gün boyu açık tutmak, on dakikalık bir işi aylık bir sabit gidere çevirir.

    Kesintili kapasiteyi kontrol noktası olmayan işe vermek, her geri alımda eğitimi başa sarar ve ucuz saat pahalı toplam olur.

!!! tip "Bulutta yapmak"

    Tarife, kullanılan bulutun hesap makinesinden okunur ve dokümana tarih ile yapıştırılır. Yönetilen eğitim hizmetinin dakika fiyatı ile kendi kümenizin saat fiyatı aynı tabloda durur. İnsan saati satırı boş bırakılmaz.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] İşlemci ve hızlandırıcı süreleri aynı pencereye göre yazılmış.
- [ ] Kesintili kapasite yalnız kontrol noktası varsa seçiliyor.
- [ ] Birim fiyat kodda sabit değil, kayda tarih ile ekleniyor.

## Daha fazlası

- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
- [FinOps çerçevesi](https://www.finops.org/framework/)
