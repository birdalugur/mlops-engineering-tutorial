---
title: "Modül 03.5 — Gecikme ve SLO"
description: "İstek süresini parçalara ayırıp SLI, SLO ve hata bütçesini tek sözleşmede toplar."
tags: [slo, gecikme, kapasite]
level: temel
duration: "30 dk"
---

# Modül 03.5 — Gecikme ve SLO

!!! abstract "Bu bölümde"

    - Ortalama gecikmesi iyi görünen bir servisin p99'da neden SLO kaçırdığını görürsünüz.
    - SLI, SLO ve hata bütçesini gecikme parçalarına bağlarsınız.
    - Özellik okuma, model ve son işlem için ayrı milisaniye payı yazarsınız.

## Neden

Servis panosu ortalama gecikmeyi kırk milisaniye gösterir. Müşteri şikayeti ise ödemenin zaman zaman zaman aşımına düştüğüdür. Yüzdelik doksan dokuz, iki yüz seksen milisaniyedir. Payın çoğu özellik okumasının kuyruğundadır. Ortalama, kuyruğu gizlemiştir. SLO cümlesi yazılmadığı için ekip ortalamayı hedef sanmıştır.

SLO, kullanıcının deneyimlediği tavanı sayı yapar. SLI (hizmet düzeyi göstergesi) o sayıyı ölçen orandır. Hata bütçesi, tavanın ne kadar aşılabileceğini söyler. Bütçe bitince yeni model yayını durur, güvenilirlik işi öne alınır. Kapasite planı, bu tavanı kaç istekle tutabileceğini ayrıca yazar.

## Kavram

Gecikme bütçesi toplam bir tavandır ve parçalara ayrılır. Ağ ve kimlik, özellik okuma, model hesabı, son işlem ve serileştirme kendi payını alır. Parçaların toplamı, tavanın altında kalır. Pay aşımı, 'model yavaş' cümlesinden önce hangi parçanın taştığını gösterir. Özellik deposu yavaşsa model küçültmek tavanı kurtarmaz.

SLI, iyi isteğin tanımıdır. Örnek: son beş dakikada, başarılı ve yüz yirmi milisaniyenin altında biten isteklerin oranı. SLO, bu oranın hedefidir. Örnek: otuz günlük pencerede göstergelerin yüzde doksan dokuz buçuğu. SLA (hizmet düzeyi anlaşması) ise bu hedefin müşteriye verilen ve ihlalinde bedeli olan halidir. İç hedef ile dış anlaşma aynı sayı olmak zorunda değildir; iç hedef daha sıkıdır.

Hata bütçesi, yüzden SLO'yu çıkarınca kalan paydır. Yüzde doksan dokuz buçuk hedef, yüzde yarım bütçe bırakır. Bütçe varsa yayın hızı korunur. Bütçe tükenirse Canary Deployment (trafiğin küçük bir dilimini yeni sürüme verme) dahil yeni sürüm durur. Böylece hız ile güvenilirlik aynı sayının iki yüzü olur.

Kapasite, tavanın tutulduğu eşzamanlılıktır. Kuyruk, p99'u ortalama iyi görünürken şişirir. Yük testi, ilan edilen eşzamanlılıkta kuyruğun payını ölçer. Ölçülmeyen pay, üretimde ilk kampanya günü ortaya çıkar. Bütçe parçaları yük testinin eşiklerine aynen yazılır.

```mermaid
flowchart LR
  A["İstek"] --> B["Ağ ve kimlik"]
  B --> C["Özellik okuma"]
  C --> D["Model"]
  D --> E["Son işlem"]
  E --> F["SLI"]
  F --> G["SLO"]
```

**Nasıl okunur?** İstek soldan sağa parçaları geçer. Her parçanın süresi toplanır ve hizmet düzeyi göstergesine girer. Gösterge, hizmet düzeyi hedefinin altında kaldıkça bütçe korunur.

![Gecikme bütçesi](../assets/svg/s03-1-gecikme-butcesi.svg)

*Şekil. Yüz yirmi milisaniyelik tavan, ağ, özellik, model ve son işlem paylarına bölünür.*


Payların mimari desene göre değişmesi [mimari desenler](mimari-desenler.md) sayfasındadır. Özellik okumanın eğitimle aynı tanımı kullanması [point-in-time](../05-feature-store/point-in-time.md) konusuna bağlanır. Ölçümün panoya düşmesi izleme modülünün işidir; burada sözleşme yazılır.

## Uygulama

Bütçe nesnesi, parçaların toplamının tavanı aşmasını reddeder. SLI oranı hedefin altındaysa yayın kapısı kapanır.

=== "Yerel"

    ```python
    from pydantic import BaseModel, Field


    class Butce(BaseModel):
        tavan_ms: int = Field(gt=0)
        ag_ms: int = Field(ge=0)
        ozellik_ms: int = Field(ge=0)
        model_ms: int = Field(ge=0)
        son_ms: int = Field(ge=0)

        def sigar_mi(self) -> bool:
            toplam = self.ag_ms + self.ozellik_ms + self.model_ms + self.son_ms
            return toplam <= self.tavan_ms


    def yayin_acik(iyi_oran: float, slo: float) -> bool:
        return iyi_oran >= slo
    ```

=== "Kayıt"

    ```yaml
    slt:
      pencere_gun: 30
      slo: 0.995
      p99_ms: 120
    parcalar:
      ag_ms: 15
      ozellik_ms: 40
      model_ms: 35
      son_ms: 10
    ```

Parça toplamı doksan milisaniyedir, tavan yüz yirmidir. Kalan pay kuyruk ve serileştirme için durur. `yayin_acik` yanlışsa yeni sürüm bekler. Ortalama gecikme bu fonksiyona girmez.

!!! warning "Sık yapılan hata"

    Ortalamayı SLO sanmak, kuyrukta biriken istekleri yeşil bir panonun arkasında bırakır.

    Parça payı yazmadan yalnız toplam tavan ilan etmek, aşımda hangi bileşenin iş alacağını belirsiz bırakır.

!!! tip "Bulutta yapmak"

    Aynı SLI, yönetilen bir izleme hizmetinde sorgu olarak durur. Yük testi, ilan edilen eşzamanlılığı uzak bir ortamda da koşturur. Hata bütçesi tükenince dağıtım hattı aynı bayrağı okur. Bulut panosundaki grafik adı, dokümandaki SLI cümlesiyle aynıdır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] p99 tavanı ve otuz günlük SLO sayısı yazıyor, ortalama hedef ilan edilmiyor.
- [ ] Parça paylarının toplamı tavanın altında ve fonksiyon bunu reddedebiliyor.
- [ ] Hata bütçesi bitince yeni sürümün duracağı kural kayıtta.

## Daha fazlası

- [Google SRE: SLO](https://sre.google/sre-book/service-level-objectives/)
- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
