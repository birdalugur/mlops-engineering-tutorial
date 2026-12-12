---
title: "Modül 12.2 — Metrik, log, trace"
description: "Metrik, log ve trace ayaklarını OpenTelemetry ile aynı istek kimliğinde birleştirir."
tags: [opentelemetry, prometheus, trace]
level: ileri
duration: 30 dk
---

# Modül 12.2 — Metrik, log, trace

!!! abstract "Bu bölümde"

- Üç ayağın hangi soruyu yanıtladığını ayırırsınız.
- Aynı istek kimliğini metrik, log ve trace üzerinde taşırsınız.
- Yüksek kardinaliteli etiketin maliyete etkisini görürsünüz.

## Neden

Skor servisinin doksan dokuzuncu yüzdelik gecikmesi on dakika içinde üç katına çıktı. Ortalama neredeyse duruyordu. Nöbetçi, pod CPU grafiğine baktı ve boş kapasite gördü. Özellik deposuna giden çağrıların bir kısmı zaman aşımına düşüyordu. Bu çağrı logda vardı, metrik etiketinde yoktu. İz yoktu. Ekip hangi özelliğin yavaşladığını, örnek bir isteği uçtan uca sürerek ancak yarım saatte buldu.

Üç ayak üç sorudur. Metrik, ne sıklıkta ve ne kadar sürdüğünü sorar ve alarmı besler. Log, o anda ne olduğunu sorar. Trace, sürenin hangi hopta biriktiğini sorar. Biri eksikse olay, tahminle yürür. OpenTelemetry (OTel, metrik, log ve trace için ortak bir enstrümantasyon sözleşmesi) bu üç sinyali aynı kaynak adıyla üretir. Kaynak adı servis, model ve sürüm taşır. Kullanıcı kimliği taşımaz.

## Kavram

Metrik, sayaç, ölçü ve histogram olarak ayrılır. Sayaç yalnızca artar. İstek adedi sayaçtır. Histogram, gecikme kovalarını tutar ve yüzdelik oradan okunur. Anlık kuyruk uzunluğu bir ölçüdür. Prometheus bu sayıları kazır. Grafana onları panoya koyar. Alarm, ham olayı değil, bir pencere içindeki oranı okur. Pencere yoksa tek bir yavaş istek geceyi uyandırır.

Log, yapılandırılmış bir satırdır. Alanlar sabittir: zaman, iz kimliği, model adı, durum, süre. Serbest cümle, arama için ikinci plandadır. Ham özellik vektörü ve ulusal kimlik satıra yazılmaz. Gizlilik süzgeci, log üreticisinin içindedir. Depolama katmanında silmek, satırın önce yazılmış olduğunu değiştirmez. Loki gibi bir günlük deposu, etiket olarak yalnızca düşük kardinaliteli alanları indekslemelidir.

Trace, bir isteğin parçalara bölünmüş zaman çizelgesidir. Kök parça servistedir. Çocuk parça özellik okuma, model yürütme ve kayıt yazmadır. Tempo veya eşdeğeri bu parçaları saklar. Yüzde yüz örnekleme, yüksek trafikte depoyu doldurur. Başlangıç oranı düşüktür ve hata ile yavaş istek her zaman tutulur. Örnekleme kararı, iz kimliği üretilirken verilir ki log ile trace aynı isteği göstersin.

Kardinalite, bir etiketin kaç farklı değer aldığıdır. Model adı ve durum güvenlidir. İstek kimliği, müşteri numarası ve ham metin etiket olarak güvenli değildir. Prometheus her etiket kombinasyonu için bir zaman serisi tutar. Seri sayısı maliyeti ve sorgu süresini büyütür. İstek kimliği log ve trace alanıdır. Metrik etiketi değildir.

Üç ayağı aynı olayda birleştiren bağ, iz kimliğidir. Alarm notu bu kimliği taşır. Nöbetçi nottaki kimlikle tek bir yavaş isteği açar. Kimlik yoksa pano, bir ortalamadan ibaret kalır. Runbook'un ilk adımı kimliği kopyalamaktır.

```mermaid
sequenceDiagram
  participant I as "İstek"
  participant S as "Skor servisi"
  participant O as "OpenTelemetry"
  participant M as "Prometheus"
  participant L as "Log deposu"
  participant T as "Trace deposu"
  I->>S: skor isteği
  S->>O: metrik log trace
  O->>M: sayaç ve histogram
  O->>L: iz kimliği ile satır
  O->>T: yavaş ve hatalı parça
```

Nasıl okunur? İstek servise girer, servis üç sinyali aynı kimlikle üretir. Metrik depoya, satır günlük deposuna, seçilen parça iz deposuna gider.

![Runbook bağlantılı örnek pano kutuları](../assets/svg/s12-2-grafana.svg)

*Şekil. Pano kutusu, runbook bağlantısı olmadan eksik bir ekrandır.*

## Uygulama

Yerel örnek, histogramı ve sayacı açar ve log satırına iz kimliği koyar. Kubernetes örneği kazıma ucunu ilan eder. Bulut örneği, etiket allowlist'ini yazar. Ham kimlik listede yoktur. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    from prometheus_client import Counter, Histogram

    ISTEK = Counter("skor_istek_toplam", "İstek", ["model", "durum"])
    GECIKME = Histogram("skor_gecikme_saniye", "Gecikme", ["model"])


    def kaydet(model: str, durum: str, saniye: float, iz: str) -> dict:
        ISTEK.labels(model=model, durum=durum).inc()
        GECIKME.labels(model=model).observe(saniye)
        return {"iz": iz, "model": model, "durum": durum, "saniye": round(saniye, 4)}


    if __name__ == "__main__":
        satir = kaydet("skor", "ok", 0.02, "iz-1")
        assert satir["iz"] == "iz-1"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Service
    metadata:
      name: skor-servisi
      namespace: ml-prod
      labels:
        app: skor-servisi
    spec:
      ports:
        - name: metrics
          port: 8000
          targetPort: metrics
      selector:
        app: skor-servisi
    ```

=== "Bulut"

    ```yaml
    sinyal:
      metrik_etiket:
        - model
        - durum
        - ortam
      log_alan:
        - iz
        - model
        - durum
      ornekleme:
        hata: tam
        yavas: tam
        normal: dusuk
    ```


!!! warning "Sık yapılan hata"

- Müşteri numarasını Prometheus etiketi yapmak. Seri sayısı ve gizlilik birlikte bozulur.
- Yalnızca ortalama gecikme grafiği kurmak. Kuyruk, doksan dokuzuncu yüzdelikte görünür.

!!! tip "Bulutta yapmak"

Yönetilen izleme hizmetinde kaynak adını yereldeki servis adıyla aynı tutun. Örnekleme oranını ortam değişkeninde sabitleyin ve değişiklik kaydına yazın. Oran, pano başlığında görünsün ki seyrek iz, trafik yokmuş gibi okunmasın.

## Kontrol

- [ ] Her ayak için bir soru ve bir depo yazdım.
- [ ] Metrik etiket listesinden yüksek kardinaliteli alanları çıkardım.
- [ ] Alarm notunda iz kimliğinin durduğunu kontrol ettim.

## Daha fazlası

- [OpenTelemetry belgesi](https://opentelemetry.io/docs/)
- [Trace kavramı](https://opentelemetry.io/docs/concepts/signals/traces/)
- [Servis metrikleri](servis-metrikleri.md)
- [Prometheus genel bakış](https://prometheus.io/docs/introduction/overview/)
