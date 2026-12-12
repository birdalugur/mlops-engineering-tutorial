---
title: "Modül 12 — Lab"
description: "Sentetik kaymayı alarm ve yeniden eğitim tetiğine bağlayan yerel laboratuvarın adımlarını yazar."
tags: [lab, drift, prometheus]
level: ileri
duration: 40 dk
---

# Modül 12 — Lab

!!! abstract "Bu bölümde"

- Laboratuvarın hangi üç gözlemi kanıtlayacağını baştan yazarsınız.
- Komutları depo kökünden, bulut hesabı açmadan çalıştırırsınız.
- Alarm, runbook ve tetik kaydını beklenen çıktıyla karşılaştırırsınız.

## Neden

İzleme tasarımı, pano ekran görüntüsüyle tamamlanmış sayılırsa ilk gerçek kayma yine klasörde kalır. Laboratuvar, bu boşluğu küçük bir döngüyle kapatır. Sentetik bir başvuru penceresi, referanstan bilinçli olarak kaydırılır. Kayma bir metrik üretir. Metrik bir kuralı geçer. Kural bir tetik dosyası yazar. Dosya, eğitim hattının okuyacağı kimliği taşır. Döngü bulutta değil, depo kökünde yürür.

Kanıt üç gözlemdir. Birincisi, servis ucunun sayaç ve histogram basmasıdır. İkincisi, kaymış pencerenin test kapısını kırmızı yapmasıdır. Üçüncüsü, kırmızı kapının runbook adını ve olay kimliğini bir tetik kaydına yazmasıdır. Üçü de yerelde okunur. Küme ve yönetilen izleme, aynı dosyaların ikinci bir provasıdır. İkinci prova, labın bitiş şartı değildir.

## Kavram

Lab ağacı labs/12-monitoring altındadır. Komutlar depo kökünden verilir. Dizin, referans pencere, canlı pencere, Prometheus metrik metni ve bir kural dosyası taşır. Referans sabitlenir. Canlı pencere, gelir benzeri bir sütunu kaydıran küçük bir üreteçle yenilenir. Üreteç, rastgeleliği tohumla kilitler ki ikinci çalıştırma aynı kapıyı versin.

Metrik metni, skor servisinin açacağı sayaç ve histogramın düz dosya karşılığıdır. Böylece Prometheus kurulmadan uç sözleşmesi okunur. İsteğe bağlı olarak yerel bir Prometheus süreci bu dosyayı kazır. Kurulum, bitiş şartı değildir. Kural dosyası, hacim şartını ve runbook adresini taşır. Adres, bu labın GitHub ağacıdır.

Tetik kaydı bir JSON satırıdır. Alanlar olay kimliği, kapı adı ve aksiyondur. Aksiyon, etiket kapısı kırmızıysa inceleme, yeşilse eğitim adayıdır. Bu lab etiketi bilerek geciktirir. Bu yüzden beklenen aksiyon incelemedir. İnceleme satırı, eğitimin başlamadığını da kanıtlar. Satır yoksa lab tamamlanmamıştır.

Gözlem notu, komutun çıktısından kopyalanır. Not, kapının kırmızı olduğunu, tetik dosyasının inceleme yazdığını ve metrik metninde sayaç adının geçtiğini söyler. Ekran görüntüsü notun yerine geçmez. Not, kontrol listesindeki maddenin kanıtıdır.

Sentetik kayma, bir saldırı değildir. Üreteç, sütunun ortalamasını kaydırır ve şemayı bozmaz. Şema bozulursa kapı, drift skorundan önce veri hatası yazar. Bu ayrım, başarısızlık türleri sayfasının labdaki karşılığıdır.

```mermaid
flowchart LR
  A["Referans"] --> C["Test kapısı"]
  B["Kaymış pencere"] --> C
  D["Metrik metni"] --> E["Kural"]
  C --> E
  E --> F["Tetik kaydı"]
```

Nasıl okunur? Referans ve kaymış pencere test kapısına girer. Metrik metni kurala gider. Kural, kapı kırmızıyken tetik kaydını yazar. Kayıt, bu labın kapanış gözlemidir.

![Laboratuvar panosunun karşılığı olan kutu düzeni](../assets/svg/s12-2-grafana.svg)

*Şekil. Kutular, metrik metnindeki sayaç ve kuralın runbook adresine karşılık gelir.*

## Uygulama

Aşağıdaki komutlar depo kökünden çalışır. Önce dosyaların varlığı, sonra üreteç, sonra kapı doğrulanır. Bulut sekmesi aynı alanların yönetilen bir işe nasıl taşınacağını gösterir ve hesap açmayı şart koşmaz. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```bash
    set -eu
    test -d labs/12-monitoring
    python labs/12-monitoring/uret.py --tohum 12 --cikis labs/12-monitoring/canli.csv
    python labs/12-monitoring/kapi.py \
      --referans labs/12-monitoring/referans.csv \
      --canli labs/12-monitoring/canli.csv \
      --tetik labs/12-monitoring/tetik.json
    python - << 'PY'
    import json
    from pathlib import Path
    kayit = json.loads(Path("labs/12-monitoring/tetik.json").read_text())
    assert kayit["aksiyon"] == "inceleme"
    assert kayit["runbook"]
    print(kayit["olay"], kayit["aksiyon"])
    PY
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: drift-lab
      namespace: ml-lab
    spec:
      backoffLimit: 0
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: kapi
              image: drift-lab:yerel
              args:
                - python
                - labs/12-monitoring/kapi.py
                - --tetik
                - /cikis/tetik.json
    ```

=== "Bulut"

    ```yaml
    lab:
      bulut_zorunlu: false
      gozlem:
        - metrik_adi
        - kirmizi_kapi
        - tetik_inceleme
      runbook: labs/12-monitoring
    ```


Beklenen gözlem. Üreteç canlı pencereyi yazar. Kapı sıfırdan farklı bir durumu rapora basar ve tetik dosyasında aksiyon alanı inceleme olur. Metrik metninde skor_istek_toplam geçer. Eğitim işi bu adımda kuyruğa girmez.

!!! warning "Sık yapılan hata"

- Kapı kırmızıyken tetik dosyasına eğitim yazmak. Bu labın etiketi gecikmelidir ve aksiyon incelemedir.
- Komutu lab dizininin içinden, göreli üst yollarla çalıştırmak. Sözleşme, depo köküdür.

!!! tip "Bulutta yapmak"

Yönetilen bir iş hizmetiniz varsa aynı üç dosyayı oraya taşıyın ve çıkışı nesne deposuna yazın. Taşıma, labı bitirmek için gerekmez. Yerel tetik dosyası, kontrol listesini kapatır.

## Kontrol

- [ ] Üç gözlemi komuttan önce yazdım.
- [ ] Tetik kaydında inceleme aksiyonunu gördüm.
- [ ] Komutları depo kökünden çalıştırdım.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/12-monitoring)
- [Prometheus genel bakış](https://prometheus.io/docs/introduction/overview/)
- [Kontrol listesi](kontrol-listesi.md)
- [Drift](drift.md)
