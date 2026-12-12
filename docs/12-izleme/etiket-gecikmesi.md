---
title: "Modül 12.6 — Etiket gecikmesi"
description: "Etiket gelmeden kaliteyi proxy metrik ve performans kestirimiyle izlemeyi anlatır."
tags: [etiket, nannyml, proxy]
level: ileri
duration: 30 dk
---

# Modül 12.6 — Etiket gecikmesi

!!! abstract "Bu bölümde"

- Etiket gecikmesinin hangi işlerde kaçınılmaz olduğunu görürsünüz.
- Proxy metriği gerçek sonuçla karıştırmadan tanımlarsınız.
- Kestirim ile gerçekleşen kaliteyi ayrı panolarda tutarsınız.

## Neden

Dolandırıcılık etiketinin bir kısmı on dört gün sonra, itiraz penceresi kapanınca geliyordu. Model sahibi, etiket yok diye izlemeyi durdurmuştu. On gün boyunca skor eşiği, kampanya trafiğinde sessizce kaydı ve zarar iş raporunda göründü. Etiket geldiğinde hasar kapanmıştı. Gecikme, işin doğasıydı. İzlemenin yokluğu bir tercih haline gelmişti.

Etiket gecikmesi, sonucun karar anından sonra oluşmasıdır. Kredi gecikmesi, tıbbi sonuç ve dolandırıcılık itirazı bu sınıftadır. Bu pencerede gerçekleşen doğruluk okunamaz. Okunabilen şey, girdinin kayması, skorun kayması ve önceden uzlaşılmış bir proxy'dir. NannyML içindeki CBPE (güven tabanlı performans kestirimi, skorun kendi dağılımından kalite aralığı üreten bir yöntem) gerçekleşen etiketin yerine bir kestirim koyar. Kestirim, etiket değildir.

## Kavram

Proxy, asıl sonuçla birlikte hareket ettiği gösterilmiş bir ara ölçüdür. Gösterim, geçmiş pencerede proxy ile etiketin birlikte yazıldığı bir çalışmadır. Çalışma yoksa proxy, bir dilektir. Örnek bir proxy, dolandırıcılıkta aynı gün içindeki itiraz oranıdır. İtiraz, on dört günün tamamı değildir. Eşik, proxy için ayrı, etiket için ayrıdır. İkisini aynı sayıda birleştirmek, iki takvimi karıştırır.

Kestirim yöntemleri, skorun kalibrasyonuna dayanır. Kalibrasyon bozulursa CBPE aralığı da bozulur. Bu yüzden kestirim panosu, kalibrasyon notunu taşır. Aralık genişse karar ertelenir. Aralık darsa inceleme açılır. Aralık, gerçekleşen etiketin yerine rapora yapıştırılmaz. Etiket geldiğinde kestirim ile gerçekleşen yan yana konur ve yöntem bu farkla değerlendirilir.

Gecikme takvimi model kartındadır. Kart, etiketin yüzde kaçının hangi günde geldiğini yazar. İzleme işi, o takvime göre iki kapı koşar. Erken kapı proxy ve kestirimdir. Geç kapı, gelen etiketle gerçekleşen kalitedir. Geç kapı, erken kapının alarmını kapatmaz. İkisi de olay kaydında durur. Yeniden eğitim, geç kapı doğrulamadan başlamaz. Erken kapı yalnızca inceleme açar.

Bazı etiketler hiç gelmez. Seçim yanlılığı, yalnızca itiraz edenin etiket üretmesidir. Bu durumda geç kapı, gelen etiketin evreni temsil etmediğini not eder. Not yoksa model, bağıran müşteriyi tüm müşteri sanır. Örneklem notu, kalite raporunun ilk satırıdır.

İnsan incelemesi bir ara etiket üretebilir. İnceleme kotası ve yönergesi sabitse bu etiket bir proxy olabilir. Kota değişince proxy'nin anlamı değişir. Kota, model kartındaki proxy tanımının yanındadır.

```mermaid
stateDiagram-v2
  [*] --> KararAnı
  KararAnı --> ErkenKapı: proxy ve kestirim
  ErkenKapı --> Inceleme: aralik dar
  ErkenKapı --> Bekle: aralik genis
  Bekle --> GecKapı: etiket geldi
  Inceleme --> GecKapı: etiket geldi
  GecKapı --> EgitimKarari
```

Nasıl okunur? Karar anından erken kapıya proxy ve kestirim gider. Dar aralık incelemeyi açar. Etiket gelince geç kapı, eğitim kararını ayrıca verir. Erken kapı eğitimi başlatmaz.

![İş metriğine kadar uzanan izleme piramidi](../assets/svg/s12-4-izleme-piramidi.svg)

*Şekil. Etiket gecikince üst katman geç gelir. Alt katmanlar o süreyi boş bırakmaz.*

## Uygulama

Yerel fonksiyon, proxy oranını ve bir kestirim bayrağını ayrı döndürür. Bayrak, gerçekleşen doğruluk diye adlandırılmaz. Kubernetes işi erken ve geç kapıyı iki zamanlamayla kurar. Bulut kaydı, takvimi model kartı alanına yazar. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    def erken_kapi(proxy: float, kestirim_alt: float, kestirim_ust: float) -> str:
        genislik = kestirim_ust - kestirim_alt
        if genislik > 0.15:
            return "bekle"
        if proxy > 0.04:
            return "inceleme"
        return "izle"


    if __name__ == "__main__":
        assert erken_kapi(0.01, 0.2, 0.5) == "bekle"
        assert erken_kapi(0.08, 0.70, 0.74) == "inceleme"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: CronJob
    metadata:
      name: gec-etiket
      namespace: ml-prod
    spec:
      schedule: "0 6 * * *"
      jobTemplate:
        spec:
          template:
            spec:
              restartPolicy: Never
              containers:
                - name: gec
                  image: etiket-kapi:yerel
                  args: ["--kapı", "gec"]
    ```

=== "Bulut"

    ```yaml
    etiket:
      takvim: itiraz_penceresi
      erken:
        - proxy
        - cbpe
      gec: gerceklesen_kalite
      egitim: yalniz_gec_kapi
    ```


!!! warning "Sık yapılan hata"

- Kestirim aralığını gerçekleşen doğruluk diye panoya yazmak. Aralık bir hipotezdir.
- Proxy eşiğini etiket eşiğiyle aynı sayıda tutmak. İki takvim iki sözleşmedir.

!!! tip "Bulutta yapmak"

Yönetilen deney deposunda erken ve geç kapının metrik adlarını ayrı tutun. Aynı ad, etiket geldikten sonra geçmiş kestirimin üstüne yazılır ve fark okunamaz. İki seri, aynı model sürümüne bağlanır.

## Kontrol

- [ ] Etiket takvimini model kartına yazdım.
- [ ] Proxy için geçmiş bir birlikte hareket çalışması olup olmadığını kontrol ettim.
- [ ] Eğitimin yalnızca geç kapıdan sonra açıldığını runbook'a koydum.

## Daha fazlası

- [NannyML belgesi](https://nannyml.readthedocs.io/en/stable/)
- [Evidently belgesi](https://docs.evidentlyai.com/)
- [İş metriği](is-metrigi.md)
- [Drift](drift.md)
