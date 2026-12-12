---
title: "Modül 13.6 — Performans testleri"
description: "Yük, gecikme, bellek ve soğuk başlangıç için ölçülebilir bir performans kapısı kurarsınız."
tags: [performans, gecikme, bellek]
level: ileri
duration: 25 dk
---

# Modül 13.6 — Performans testleri

!!! abstract "Bu bölümde"

- Yük altında gecikmeyi ısınma penceresinden ayrı ölçersiniz.
- Bellek tavanını zirve kullanımla karşılaştırırsınız.
- Soğuk başlangıcı başlangıç probu ile trafik dışı tutarsınız.

## Neden

Yeni pod açıldığında ilk istek, model yüklenene kadar zaman aşımına düşer. Panel, ısınmış podların gecikmesine bakar ve servisi sağlıklı sayar. Ölçek artınca zaman aşımı birikir. Kullanıcı kuyruğu donar. Soğuk başlangıç (sürecin ilk isteğinde modelin belleğe yüklenmesiyle oluşan gecikme) ayrı bir sayı olarak yazılmamıştır. Ortalama, onu örter.

SLO (hizmet seviyesi hedefi, gecikme veya hata için ekibin birlikte kabul ettiği eşik) bu sayıyı bütçeye bağlar. Bütçe ekibin belgesindedir. Bu sayfa evrensel bir milisaniye ilan etmez. Yük testi, eşzamanlı istekte bütçenin içinde kalınıp kalınmadığını ölçer. Bellek testi, zirvenin tavanı aşıp podu öldürüp öldürmediğini ölçer. İki test de sürekli entegrasyonun (CI, her adayda bu ölçümü otomatik koşan kapı) parçası olabilir. Ağır yük seyrektir. Kısa bir duman ölçümü her adayda koşar.

## Kavram

Yük testi üç pencere ister. Isınma penceresi modeli ve önbelleği doldurur ve rapora girmez. Ölçüm penceresi eşzamanlı kullanıcıyı sabit tutar. Kapanış penceresi bağlantıları indirir. Rapordaki gecikme ölçüm penceresinin yüzdelikleridir. Ortalama tek başına kapı olmaz. Kuyruk, yüksek yüzdelikte birikir. Yüzde ellilik değer sağlıklı görünüp yüzde doksan beşlik değer bütçeyi aşabilir.

Bellek testi zirveyi, istek ve tavanla birlikte okur. İstek, zamanlayıcının ayırdığı tabandır. Tavan, sürecin aşamayacağı çizgidir. Zirve tavana dayanırsa çekirdek süreci sonlandırır ve dışarıdan bakınca gecikme sıçraması gibi görünür. Test, yük sırasında zirveyi yazar ve tavanla arasında ekibin seçtiği bir pay bırakılmasını ister. Pay yazılmazsa bir sonraki model büyüyünce pod ölür.

Soğuk başlangıç, sağlık probundan ayrı ölçülür. Başlangıç probu (startupProbe) model yüklenene kadar canlılık ve hazır olma problarının süreci öldürmesini bekletir. Hazır olma probu geçmeden pod trafiğe çıkmaz. Canlılık probu, kilitlenmiş süreci yeniden başlatır. Üçü aynı yolu paylaşmaz. Ölçüm, probun geçtiği ana kadarki süreyi ve ilk gerçek isteğin süresini ayrı yazar. Sıfırdan ölçeklenen ortamda soğuk başlangıç görünür hale gelir. O ortamın sayısını, ısınmış kümenin sayısıyla tek histogramda ezmeyin.

Histogram, gecikmeyi kovalar. Kova sınırları ekibin bütçesini görecek şekilde seçilir. Tek bir özet sayaç, yüzdeliği sonradan uyduramaz. Prometheus histogram pratiği bu ayrımı anlatır. Kapı, histogramdan okunan yüzdeliği bütçeyle kıyaslar.

Duman ölçümü her adayda, tam yük ise gecelik pencerede koşar. İkisinin eşiği aynı belgeden gelir. Tam yük yeşilken duman kırmızıysa aday ilerlemez. Çünkü duman, soğuk başlangıcı ve küçük bir eşzamanlılığı her değişiklikte görür.

```mermaid
sequenceDiagram
  participant Istek as İstek
  participant Prob as Başlangıç probu
  participant Model as Model
  participant Olcum as Ölçüm
  Istek->>Prob: trafik öncesi bekle
  Prob->>Model: sağlık geçti
  Model->>Olcum: gecikme ve bellek
  Olcum->>Istek: bütçe içi yanıt
```

Nasıl okunur? İstek, prob geçmeden modele varmaz. Ölçüm, gecikme ile belleği aynı pencerede kaydeder ve bütçeyle kıyaslar.

![Ölçüm sayısı arttıkça ayrımın netleşmesi](../assets/svg/s13-3-ab-guc.svg)

*Şekil. Sentetik eğri, az örnekle ilan edilen gecikme farkının zayıf kaldığını hatırlatır.*

## Uygulama

Yerel fonksiyon soğuk süreyi ve ısınmış yüzdeliği ayrı basar. Uyku, model yükünü temsil eden küçük bir örneklemedir. Kubernetes manifestosu başlangıç ve hazır olma problarını ve bellek tavanını gösterir. Tavan örnektir, ekibin ölçtüğü zirveyle güncellenir. Bulut kaydı pencereleri ayırır.

=== "Yerel"

    ```python
    import time


    def yuzdelik(ornekler: list[float], oran: float) -> float:
        sirali = sorted(ornekler)
        konum = int(round(oran * (len(sirali) - 1)))
        return sirali[konum]


    def olc(cagri, tekrar: int = 20) -> dict[str, float]:
        bas = time.perf_counter()
        cagri()
        soguk = time.perf_counter() - bas
        sicak = []
        for _ in range(tekrar):
            bas = time.perf_counter()
            cagri()
            sicak.append(time.perf_counter() - bas)
        return {"soguk": soguk, "p95": yuzdelik(sicak, 0.95)}


    if __name__ == "__main__":
        rapor = olc(lambda: time.sleep(0.001))
        assert rapor["soguk"] >= 0
        assert rapor["p95"] >= 0
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: skor-servisi
      namespace: ml-prod
    spec:
      replicas: 2
      selector:
        matchLabels:
          app: skor-servisi
      template:
        metadata:
          labels:
            app: skor-servisi
        spec:
          containers:
            - name: skor
              image: skor-servisi:yerel
              ports:
                - containerPort: 8080
                  name: http
              startupProbe:
                httpGet:
                  path: /health
                  port: http
                failureThreshold: 30
                periodSeconds: 2
              readinessProbe:
                httpGet:
                  path: /health
                  port: http
                periodSeconds: 5
              resources:
                requests:
                  cpu: "250m"
                  memory: "512Mi"
                limits:
                  memory: "1Gi"
    ```

=== "Bulut"

    ```yaml
    performans:
      isinma: rapora_girmez
      olcum: eszamanli_sabit
      metrikler: [soguk, p95, bellek_zirve]
      butce: slo_belgesi
      tam_yuk: gece_penceresi
    ```


!!! warning "Sık yapılan hata"

- Isınma isteklerini ölçüm yüzdeliğine katmak. Kapı, sabit penceredeki dağılımı okur.
- Yalnızca ortalama gecikmeyi bütçeyle kıyaslamak. Kuyruk, yüksek yüzdelikte birikir.

!!! tip "Bulutta yapmak"

Yönetilen kümede aynı prob yollarını ve aynı histogram adlarını kullanın. Bellek tavanını panelden büyütüp depodaki manifestodan ayırmayın. Yük üretecinin süresi ve eşzamanlılığı yapılandırmada dursun. Bütçe sayısı, ekibin SLO belgesinden okunsun. Konsola yazılan tek seferlik eşik bir sonraki adayda kaybolur.

## Kontrol

- [ ] Soğuk süreyi ısınmış yüzdelikten ayrı yazdım.
- [ ] Başlangıç probu geçmeden trafik almadığını manifestoda gösterdim.
- [ ] Bellek zirvesini tavanla karşılaştıran bir kayıt tuttum.

## Daha fazlası

- [Kubernetes probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)
- [Kubernetes kaynak yönetimi](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)
- [Prometheus histogram](https://prometheus.io/docs/practices/histograms/)
- [Üretimde test](uretimde-test.md)
