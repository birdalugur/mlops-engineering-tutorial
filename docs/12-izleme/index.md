---
title: "Modül 12 — İzleme ve Drift"
description: "Servis sağlığı, veri kayması, alarm ve otomatik aksiyonu tek izleme tasarımında birleştirir."
tags: [izleme, drift, observability]
level: ileri
duration: 30 dk
---

# Modül 12 — İzleme ve Drift

!!! abstract "Bu bölümde"

- İzleme piramidini altyapıdan iş sonucuna kadar okursunuz.
- Sessiz model hatalarını servis yeşilinden ayırırsınız.
- Alarm, runbook ve laboratuvar akışına bağlanırsınız.

## Neden

Bir kredi skorlama servisi üç haftadır yeşil panolarla çalışıyordu. İsteklerin büyük çoğunluğu iki yüz milisaniyenin altında dönüyor, hata oranı binde birin altında kalıyordu. Nöbetçi ekip bu tabloya bakıp modeli sağlıklı saydı. Aynı pencerede risk ekibi, onaylanan başvuruların otuz gün sonraki gecikme oranının eğitim dönemindeki taban çizgisinden koptuğunu gördü. Yeni bir kampanya, başvuran kitlenin gelir ve meslek dağılımını kaydırmıştı. Model eski koşullu olasılıkları üretmeye devam ediyordu. Servis ayaktaydı. Karar kalitesi ayrı bir sinyal istiyordu.

Bu kopukluk ML operasyonunda sıradan bir olaydır. Uygulama izleme, sürecin ayakta olduğunu söyler. Model izleme, tahminin hâlâ işe yaradığını söyler. İkisi aynı panoda yan yana durmadığında ekip yanlış katmana müdahale eder. Gecikme alarmı bir veri sözleşmesi ihlalini gizler. Veri alarmı da kötü bir dağıtımın yarattığı kuyruğu gizler. Modül, bu katmanları tek bir operasyon tasarımında toplar.

## Kavram

İzleme piramidi alttan üste beş katmandır. Altyapı katmanı düğüm, disk, ağ ve hızlandırıcı doygunluğunu izler. Servis katmanı hız, hata ve doygunluk sorar. Veri katmanı şemanın, boş değer oranının ve özellik dağılımının eğitim penceresine göre kayıp kaymadığını ölçer. Model katmanı tahmin dağılımını, güven skorunu ve etiket geldikçe gerçekleşen kaliteyi izler. İş katmanı onay oranı, zarar, iptal ve gelir gibi sonucun kendisine bakar. Üst katman daha geç gelir ve daha pahalı bir hatayı haber verir.

Gözlemlenebilirliğin üç ayağı metrik, log ve trace olarak ayrılır. Metrik, zaman içinde toplanan sayıdır ve alarmın ham maddesidir. Log, tekil olayın bağlamıdır. Trace, bir isteğin özellik deposundan modele ve geriye uzanan yoludur. Üçü birbirinin yerine geçmez. Bir p99 sıçraması metrikte görünür. Hangi özellik grubunun o sıçramayı ürettiği trace ile daralır. O anda şemadan düşen alan logda kalır.

Drift, dağılımın referans penceresinden uzaklaşmasıdır. Veri drift'i girdinin dağılımının değişmesidir. Concept drift, girdi ile etiket arasındaki ilişkinin değişmesidir. Tahmin drift'i model çıktısının dağılımının kaymasıdır. Etiket drift'i gelen etiketlerin taban oranının değişmesidir. Histogram kayması tek başına concept drift kanıtı değildir. Önce ölçümü, sonra hipotezi, sonra aksiyonu ayırırsınız.

Aksiyon katmanı panoyu operasyona bağlar. Eşik aşımı bir kayıt açar, runbook'u gösterir ve gerekirse geri alma, yeniden eğitim veya insan onaylı durdurma tetikler. Her otomatik tetik bir sahip, bir geri alma yolu ve bir susturma penceresi taşır. Susturma süresiz olursa alarm kültürü çöker. Bu modüldeki sayfalar piramidin her katmanını, aracı ve olayı ayrı ayrı işler. Laboratuvar, sentetik bir kaymayı alarm ve yeniden eğitim tetiğine bağlar.

Olgun bir izleme tasarımı, sinyali kimin sahiplendiğini de yazar. Platform ekibi altyapı ve servis kaydını tutar. Model sahibi veri ve tahmin kaymasını okur. Ürün sahibi iş metriğinin eşiğini onaylar. Üç rol aynı grafiğe bakıp üç farklı karar vermesin diye her panelin altında tek cümlelik bir yorum ve bir runbook bağlantısı durur. Bağlantı yoksa panel süs olarak kalır.

Kursun bu noktasında model çoktan bir kayıt defterine yazılmış, bir servis olarak yayınlanmış ve bir kümeye oturmuştur. İzleme, o yayın anından sonraki sözleşmedir. Sözleşme bozulunca önceki modüllerdeki kapılar yeniden çalışır. Veri testi, eğitim işi ve geri alma aynı olay kaydında buluşur. Bu yüzden izleme sayfaları tek başına bir gösterge panosu tarifi değildir. Yaşam döngüsünün kapanış halkasıdır.

```mermaid
flowchart LR
  A["Servis"] --> B["OpenTelemetry"]
  B --> C["Metrik deposu"]
  B --> D["Log deposu"]
  C --> E["Pano"]
  D --> E
  E --> F["Alarm"]
  F --> G["Runbook"]
  G --> H["Geri alma veya eğitim"]
```

Nasıl okunur? Soldan sağa ok, isteğin önce üç ayağa ayrıldığını, panonun alarmı beslediğini ve alarmın ancak runbook üzerinden aksiyona dönüştüğünü gösterir. Halka, yeşil bir grafiğin kendi başına müdahale sayılmadığını anlatır.

![Modül 12 izleme ve drift kapak görseli](../assets/svg/s12-banner.svg)

*Şekil. Modül, metrik, log, trace ve alarmı aynı operasyon dilinde toplar.*

![Modül 12'nin kurs haritasındaki yeri](../assets/svg/s12-konum.svg)

*Şekil. İzleme, yayınlanmış modelin yaşam döngüsündeki yerini gösterir.*

![Altyapıdan iş metriğine izleme piramidi](../assets/svg/s12-4-izleme-piramidi.svg)

*Şekil. İş metriği en geç gelen ve en değerli sinyaldir. Alt katmanlar onu açıklamak için durur.*

## Uygulama

Aşağıdaki iskelet, bir servisin hem RED metriklerini hem de tahmin penceresinin özetini aynı kayıtta tutmasını sağlar. Yerel örnek Prometheus istemcisini açar. Kubernetes örneği kazıma hedefini gösterir. Bulut örneği yönetilen izleme hizmetine etiket taşır. Sürüm pinlerini kursun sürüm tablosundan alın. Bu sayfa sürüm numarası uydurmaz.

=== "Yerel"

    ```python
    from prometheus_client import Counter, Histogram, start_http_server

    REQUESTS = Counter("ml_requests_total", "İstek sayısı", ["model", "status"])
    LATENCY = Histogram("ml_latency_seconds", "Gecikme", ["model"])

    def observe(model: str, status: str, seconds: float) -> None:
        REQUESTS.labels(model=model, status=status).inc()
        LATENCY.labels(model=model).observe(seconds)

    if __name__ == "__main__":
        start_http_server(8000)
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: monitoring.coreos.com/v1
    kind: ServiceMonitor
    metadata:
      name: skor-servisi
      namespace: ml-prod
    spec:
      selector:
        matchLabels:
          app: skor-servisi
      endpoints:
        - port: metrics
          interval: 30s
          path: /metrics
    ```

=== "Bulut"

    ```yaml
    # Yönetilen izleme: ortak etiketler maliyet ve sahip ile birleşir.
    labels:
      service: skor-servisi
      model: skor-v3
      team: risk
      env: prod
    metric_prefix: ml_score
    scrape: true
    ```


!!! warning "Sık yapılan hata"

- Yalnızca CPU ve bellek panosu kurup modelin sağlıklı olduğunu ilan etmek. Altyapı yeşili, tahmin kalitesini taşımaz.
- Drift skoru üretip eşiği, sahibi ve runbook'u boş bırakmak. Skor bir olay kaydına bağlanmadıkça operasyon ilerlemez.

!!! tip "Bulutta yapmak"

Yönetilen Prometheus, Grafana ve günlük hizmetlerinde metrik adını ve etiket kümesini yereldekiyle aynı tutun. Etiket patlamasını önlemek için kullanıcı kimliği, ham metin ve yüksek kardinaliteli özellik değerini etiket yapmayın. Pano kimliğini altyapı kodunda saklayın ki ortamlar arasında kaybolmasın.

## Kontrol

- [ ] Piramidin beş katmanı için en az bir sinyal ve bir sahip yazdım.
- [ ] Servis yeşili ile model kalitesini aynı cümlede birbirinin yerine kullanmıyorum.
- [ ] Laboratuvar dizinini ve kontrol listesini modülün geri kalanıyla eşledim.

## Daha fazlası

- [Site Reliability Engineering: Monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
- [OpenTelemetry belgesi](https://opentelemetry.io/docs/)
- [Başarısızlık türleri](basarisizlik.md)
- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/12-monitoring)
