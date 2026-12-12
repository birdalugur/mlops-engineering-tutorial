---
title: "Modül 12.3 — Servis metrikleri"
description: "RED ve USE sinyalleriyle gecikme yüzdelikleri, hata oranı, kuyruk ve doygunluğu okur."
tags: [red, use, gecikme]
level: ileri
duration: 25 dk
---

# Modül 12.3 — Servis metrikleri

!!! abstract "Bu bölümde"

- RED ve USE yöntemlerinin hangi kaynağa baktığını ayırırsınız.
- Ortalama gecikme yerine yüzdelik ve hata oranını okursunuz.
- Kuyruk uzunluğunu doygunluğun erken sinyali olarak yazarsınız.

## Neden

Yeni bir özellik grubu eklendikten sonra ortalama gecikme yirmi milisaniye arttı. Hedef, iki yüz milisaniyeydi ve ortalama hâlâ hedefin altındaydı. Doksan dokuzuncu yüzdelik, zaman aşımı sınırına dayandı. İsteklerin küçük bir kısmı kuyrukta birikti, çoğunluk hızlı dönmeye devam etti. Ortalama, o kuyruğu gizledi. Müşteri şikayeti, yüzdelik panosu olmadığı için destek kaydından geldi.

Servis metrikleri, model kalitesinden ayrı bir katmandır. Katman, isteğin zamanında ve hatasız dönüp dönmediğini sorar. RED yöntemi hız, hata ve doygunluğu (Rate, Errors, Duration) servis için okur. USE yöntemi kullanım, doygunluk ve hatayı (Utilization, Saturation, Errors) kaynak için okur. İkisi yan yana durur. CPU boşken kuyruk uzuyorsa darboğaz işlemcide değildir.

## Kavram

Hız, saniye başına başarılı ve başarısız istek sayacıdır. Sayaç hızı, artışın pencereye bölünmesiyle okunur. Anlık sayaç değeri bir hız değildir. Hata oranı, hata sayacının tüm isteklere oranıdır. Oran, düşük trafikte sıçrar. Kısa pencerede tek hata, yüzde yüz gibi görünür. Kural, en az bir istek hacmi şartı taşır. Hacim yoksa oran susturulur.

Süre, histogram kovalarında durur. Yüzdelik, kovaların toplamından yaklaşık okunur. Ortalama, histogramın toplamını adede böler ve kuyruğu gizler. Pano p50, p95 ve p99 gösterir. Hedef, ürünün gecikme bütçesinden gelir. p99 hedefi, zaman aşımı süresinin altında kalır. Aksi halde kullanıcı, grafikte yeşil görünen istekte hata alır.

Doygunluk, kaynağın daha fazla iş alamamasıdır. Kuyruk uzunluğu, eşzamanlı istek limiti ve yeniden deneme oranı doygunluğu haber verir. Kullanım, CPU veya bellek oranıdır. Kullanım düşükken doygunluk yüksek olabilir. Kilit, havuz veya uzak çağrı bekliyordur. USE satırı bu ayrımı yazar. GPU kullanımı da bir kullanım sinyalidir. Boş kart, ayrı bir maliyet konusudur ve servis doygunluğuyla karıştırılmaz.

SLO (hizmet düzeyi hedefi, bir pencerede tutulması istenen oran) bu metriklerin üzerine oturur. Örnek cümle, otuz günde isteklerin yüzde doksan dokuzunun hedef sürenin altında dönmesidir. Hata bütçesi, hedefin dışında kalan paydır. Bütçe tükenince yayın yavaşlar. Bütçe hesabı, ortalama gecikmeyle yapılmaz. Yüzdelik ve hata oranıyla yapılır.

Metrik adı bir sözlüktür. skor_istek_toplam bir sayaç, skor_gecikme_saniye bir histogramdır. Birim, adın sonundadır. Birim yazılmazsa iki ekip aynı adı milisaniye ve saniye diye okur. Sözlük, depoda durur ve pano o sözlükten türer.

```mermaid
flowchart LR
  A["İstek"] --> B["Sayaç"]
  A --> C["Histogram"]
  A --> D["Kuyruk ölçüsü"]
  B --> E["Hata oranı"]
  C --> F["p95 ve p99"]
  D --> G["Doygunluk"]
  E --> H["SLO"]
  F --> H
  G --> H
```

Nasıl okunur? İstek üç sinyale ayrılır. Oran, yüzdelik ve doygunluk aynı hizmet düzeyi hedefinde buluşur. Ortalama bu akışta karar kutusu değildir.

![Gecikme, hata ve doygunluk için pano kutuları](../assets/svg/s12-2-grafana.svg)

*Şekil. Her kutu bir RED veya USE sorusunu ve runbook bağlantısını taşır.*

## Uygulama

Yerel fonksiyon, süre örneklerinden basit bir yüzdelik okur. Üretim yüzdeliği histogram kovalarından gelir. Bu fonksiyon, ortalamanın kuyruğu gizlediğini testte gösterir. Kubernetes örneği kaynak isteğini ve limiti yazar. Bulut örneği SLO cümlesini sabitler. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    def yuzdelik(ornekler: list[float], oran: float) -> float:
        sirali = sorted(ornekler)
        indeks = min(len(sirali) - 1, max(0, int(round(oran * (len(sirali) - 1)))))
        return sirali[indeks]


    if __name__ == "__main__":
        ornek = [0.01] * 99 + [2.0]
        assert yuzdelik(ornek, 0.50) < 0.05
        assert yuzdelik(ornek, 0.99) > 1.0
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: skor-servisi
      namespace: ml-prod
    spec:
      template:
        spec:
          containers:
            - name: skor
              image: skor-servisi:yerel
              resources:
                requests:
                  cpu: "500m"
                  memory: 512Mi
                limits:
                  cpu: "1"
                  memory: 1Gi
    ```

=== "Bulut"

    ```yaml
    slo:
      pencere: 30g
      hedef: isteklerin buyuk cogunlugu sure butcesinin altinda
      sinyaller:
        - hata_orani
        - p99
        - kuyruk
      hacim_sarti: dusuk_trafikte_oran_susturulur
    ```


!!! warning "Sık yapılan hata"

- Hedefi ortalama gecikmeye yazmak. Kuyruk, yüzdelik ve zaman aşımında görünür.
- Düşük trafikte hata oranını hacim şartı olmadan alarm etmek. Tek hata, oranı şişirir.

!!! tip "Bulutta yapmak"

Yönetilen Prometheus'ta histogram kovalarını servisin gerçek süre aralığına göre seçin. Kovalar hedefin çok altındaysa yüzdelik, en büyük kovaya yapışır. Kova listesini depoda tutun ve pano ile alarm aynı metriği okusun.

## Kontrol

- [ ] RED ve USE için birer sinyal yazdım.
- [ ] p99 ile ortalamanın ayrıldığı bir örnek hesapladım.
- [ ] Hata oranı kuralına hacim şartı ekledim.

## Daha fazlası

- [Histogram uygulamaları](https://prometheus.io/docs/practices/histograms/)
- [SLO alarmı](https://sre.google/workbook/alerting-on-slos/)
- [Üç ayak](uc-ayak.md)
- [Alarm tasarımı](alarm.md)
