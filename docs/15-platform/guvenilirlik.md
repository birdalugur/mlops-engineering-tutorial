---
title: "Modül 15.8 — Platform güvenilirliği"
description: "Hizmet düzeyi hedefi, destek modeli, yükseltme provası ve kullanımdan kaldırma penceresini işletir."
tags: [slo, destek, yükseltme]
level: ileri
duration: 25 dk
---

# Modül 15.8 — Platform güvenilirliği

!!! abstract "Bu bölümde"

- Platformun kendi hizmet düzeyi hedefini ve hata bütçesini yazarsınız.
- Destek saatini, şiddeti ve modeli sahibinden ayırırsınız.
- Yükseltme provası ile kullanımdan kaldırma durumlarını sıraya koyarsınız.

## Neden

Cuma öğleden sonra not defteri imajı yenilendi. Onay listesi atlandı. Pazartesi oturumların yarısı açılmadı. Duyuru yoktu, geri alma notu yoktu, hangi sürümün emekli olduğu yazmıyordu. Model sahipleri kendi skorlarını sandı. Bozulan, altın yolun ortam parçasıydı. Platformun güvenilirliği, üzerindeki modellerin güvenilirliğinden ayrı bir sözleşmedir.

Sözleşme dört parçadır. Hizmet düzeyi hedefi, kısa adıyla SLO, bir pencerede tutturulacak ölçümdür. Destek modeli, kimin hangi saatte baktığını söyler. Yükseltme, prova ad alanından geçer. Kullanımdan kaldırma, deprecation, eski arayüzün duyuru, pencere ve emeklilik sırasıdır. Dört parça yazılınca Cuma değişikliği bir sürpriz olmaktan çıkar. Somut sürüm numarası bu sayfada yoktur. Numarayı kursun sürüm tablosundan okuyun.

## Kavram

SLO bir gösterge, bir hedef ve bir pencere taşır. Gösterge, başarılı istek oranı veya oturum açılma oranı olabilir. Hata bütçesi, hedefin dışında kalan paydır. Örnek hesap şudur. Hedef yüzde 99 ise otuz günlük pencerede bütçe, pencerenin yüzde 1’idir. Yüzde 1, otuz günde yedi saat on iki dakikadır. Bu hesap öğretim örneğidir. Platform hedefi ayrı bir kayıtta durur. Bütçe eriyince yükseltme yavaşlar.

Destek modeli altın yolu platform ekibine verir. Mesai saatinde şablon, katalog ve ortam bakılır. Gece çağrısı, yolun tamamen kesildiği şiddete ayrılır. Modelin iş metriği, akış hizalı ekibin sahibindedir. Şiddet ile sahip karışırsa her skor kayması platformu uyandırır. Müdahale notu, kısa adıyla runbook, ilk bakılacak sinyali ve geri alma adımını yazar. Notu olmayan hedef, pano süsü olarak kalır.

Yükseltme önce prova ad alanında yürür. Prova, altın yolun şablonunu ve not defterini açar. Geri alma, önceki onaylı imaja döner. Duyuru, pencereyi ve etkilenen şablonu söyler. Kullanımdan kaldırma dört durumdur. Taslak, destekleniyor, duyuruldu, emekli. Duyuru ile emeklilik arasında geçiş penceresi vardır. Pencere kapanınca eski bayrak kalkar. Sürüm tablosu hangi numaranın hangi durumda olduğunu tutar.

Platformun SLO’su, üzerindeki modelin iş SLO’sundan ayrı yazılır. Biri oturumun açıldığını, öteki kararın işe yaradığını söyler. İkisi aynı grafikte yan yana durabilir, aynı eşikte durmaz. Olay kaydı hangi sözleşmenin bozulduğunu ilk satırda söyler. Karışıklık, yanlış ekibi uyandırır.

```mermaid
stateDiagram-v2
  state "Taslak" as Taslak
  state "Destekleniyor" as Destek
  state "Duyuruldu" as Duyuru
  state "Emekli" as Emekli
  [*] --> Taslak
  Taslak --> Destek: yayınlandı
  Destek --> Duyuru: kalkış duyurusu
  Duyuru --> Emekli: pencere kapandı
```

Nasıl okunur? Durum taslaktan desteklenene, duyuruya ve emekliye ilerler. Kalkış duyurusu ile pencerenin kapanması arasında ekiplerin geçiş süresi durur.

![Güvenilirlik ekseninin platform olgunluk radarındaki yeri](../assets/svg/s15-3-platform-radar.svg)

*Şekil. Güvenilirlik ekseni zayıfsa altın yol duyuru olarak kalır. Hedef çokgen bu ekseni yukarı çeker.*

## Uygulama

Yerel fonksiyon, sıfır ile bir arasındaki hedef ve pozitif pencere için hata bütçesini dakika cinsinden döndürür. Kubernetes bütçesi, yayın podlarının en az birinin ayakta kalmasını ister. Bulut belgesi göstergeyi, mesai desteğini ve sürüm kaynağını yazar. Kaynak, sürüm tablosudur. Numara uydurulmaz.

=== "Yerel"

    ```python
    def hata_butcesi_dakika(hedef: float, pencere_dakika: int) -> float:
        if not 0.0 < hedef < 1.0:
            raise ValueError("hedef 0 ile 1 arasinda olmali")
        if pencere_dakika <= 0:
            raise ValueError("pencere pozitif olmali")
        return (1.0 - hedef) * pencere_dakika
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: policy/v1
    kind: PodDisruptionBudget
    metadata:
      name: skor-pdb
      namespace: skor-ekibi
    spec:
      minAvailable: 1
      selector:
        matchLabels:
          app: skor-yayin
    ```

=== "Bulut"

    ```yaml
    slo:
      ad: skor-erisilebilirlik
      pencere: 30g
      gosterge: basarili_istek_orani
    destek:
      saat: mesai
      gece: yalnizca-yol-kesintisi
    kullanimdan_kalkma:
      duyuru: zorunlu
      surum_kaynagi: surum-tablosu
    ```


!!! warning "Sık yapılan hata"

- Platform yükseltmesini prova ad alanı olmadan üretime almak. Geri alma notu yoksa Cuma kesintisi pazartesiye kalır.
- Model iş metriği ile platform oturum hedefini aynı alarmda birleştirmek. Uyanan ekip yanlış sözleşmeye bakar.

!!! tip "Bulutta yapmak"

Yönetilen hizmette bakım penceresini prova ile aynı takvimde tutun. İmajı onay listesinden seçin. Eski arayüz için duyuru süresini satıcının kaldırma politikasıyla yan yana yazın. Somut numarayı sürüm tablosundan kopyalayın.

## Kontrol

- [ ] Platform SLO’su için gösterge, hedef ve pencere yazdım. Örnek bütçeyi ilan edilmiş hedef sanmadım.
- [ ] Mesai desteği ile gece çağrısının şiddetini ayırdım.
- [ ] Kullanımdan kaldırma için taslak, destek, duyuru ve emekli sırasını sürüm tablosuna bağladım.

## Daha fazlası

- [SRE hizmet düzeyi hedefleri](https://sre.google/sre-book/service-level-objectives/)
- [Kubernetes kullanımdan kaldırma politikası](https://kubernetes.io/docs/reference/using-api/deprecation-policy/)
- [Organizasyon](organizasyon.md)
