---
title: "Modül 12.8 — Alarm tasarımı"
description: "Eşik, susturma, yorgunluk ve runbook ile nöbetçiye giden alarmı tasarlar."
tags: [alarm, runbook, nobet]
level: ileri
duration: 30 dk
---

# Modül 12.8 — Alarm tasarımı

!!! abstract "Bu bölümde"

- Her alarm için bir sahip, bir runbook ve bir susturma süresi yazarsınız.
- Yorgunluğu üreten eşik ve tekrarları ayıklarsınız.
- Sayfanın gece uyandıracağı işi gündüz incelemeden ayırırsınız.

## Neden

Bir ekip kırk alarm kuralı yazmıştı. Gece nöbeti ilk hafta hepsini açtı, ikinci hafta susturdu. Susturma süresizdi. Ay sonunda gelir özelliğinin PSI bandı runbook bölgesine çıktı ve sayfa kimseye gitmedi. Kural duruyordu. Kanal, susturulmuş bir grubun içindeydi. Model, kampanya kaymasını eğitim penceresine almadan üç hafta daha karar üretti.

Alarm, insanın uyanmasını isteyen bir sözleşmedir. Sözleşmede semptom, etki, sahip, runbook ve susturma vardır. Biri eksikse kural bir gürültüdür. Yorgunluk, gürültünün sonucu olarak nöbetçinin kalan sayfaları da okumamasıdır. Tasarım, sayfa sayısını artırmayı değil, her sayfanın bir eyleme bağlanmasını hedefler.

## Kavram

Eşik, bir pencere ve bir hacim şartıyla yazılır. Anlık sıçrama, pencere dolmadan sayfa açmaz. Düşük trafikte oran kuralı susar. Eşik, drift şeklindeki başlangıç bandından kopyalanıp unutulmaz. Band, yorgunluk notuyla kalibre edilir. Kalibrasyon, son otuz günde kaç sayfa açıldığını ve kaçının eyleme dönüştüğünü okur. Eyleme dönüşmeyen sayfa, kuralın adayıdır.

Runbook, nöbetçinin ilk on dakikada izlediği kısa listedir. Liste, panonun adresini, ilgili türün kapısını ve kimi arayacağını yazar. Roman uzunluğundaki belge gece okunmaz. Her kuralın not alanı bu listenin adresidir. Adres yoksa kural yayına çıkmaz. Susturma, bir süre ve bir gerekçe taşır. Süre bitince kural geri döner. Süresiz susturma, bir değişiklik kaydı ister.

Önem iki kanaldır. Sayfa, kullanıcıyı veya parayı şu anda etkileyen semptomdur. Bilet, sabah incelenecek sapmadır. Drift'in orta bandı çoğu işte bilet olur. Servis doygunluğu ve tahmin bandının çökmesi sayfa olur. Kanalı seçmek, eşikten ayrı bir karardır. Her şeyi sayfa yapmak, sayfayı bilet haline getirir.

Gruplama, aynı nedenin on sayfa açmasını önler. Özellik deposu düşünce hem gecikme hem boş oran ateşlenir. İkisi tek olayda birleşir. Birleşme anahtarı, servis ve penceredir. Anahtar yoksa nöbetçi on kaydı on kez teşhis eder.

Nöbet çizelgesi, kuralın sahibiyle aynı kişi olmak zorunda değildir. Sahip, kuralı düzeltir. Nöbetçi, runbook'u izler. Sahip yazılmamışsa nöbetçi kuralı da düzeltmeye çalışır ve gece uzar.

```mermaid
stateDiagram-v2
  [*] --> Izleme
  Izleme --> Aday: esik
  Aday --> Sustu: dusuk_hacim
  Aday --> Sayfa: etki_simdi
  Aday --> Bilet: sabah
  Sayfa --> Susturma: sureli
  Susturma --> Izleme: sure_bitti
  Bilet --> Izleme: incelendi
  Sustu --> Izleme: hacim_geldi
```

Nasıl okunur? Eşik bir aday üretir. Düşük hacim adayı susturur. Etki şimdiyse sayfa, sabah yeterliyse bilet açılır. Susturma sürelidir ve bitince izlemeye döner.

![Alarm bandına bağlanan PSI başlangıç değerleri](../assets/svg/s12-3-psi.svg)

*Şekil. Üst bant runbook'a gider. Bant, yorgunlukla birlikte kalibre edilir.*

## Uygulama

Yerel fonksiyon, hacim şartı yoksa sayfayı reddeder. Prometheus kuralı aynı şartı ifade eder. Bulut kaydı, sayfa ile bilet kanalını ayırır. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    def sayfa_ac(oran: float, esik: float, istek: int, taban: int) -> str:
        if istek < taban:
            return "sustu"
        if oran >= esik:
            return "sayfa"
        return "izleme"


    if __name__ == "__main__":
        assert sayfa_ac(1.0, 0.05, 3, 100) == "sustu"
        assert sayfa_ac(0.2, 0.05, 500, 100) == "sayfa"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: monitoring.coreos.com/v1
    kind: PrometheusRule
    metadata:
      name: skor-hata
      namespace: ml-prod
    spec:
      groups:
        - name: skor
          rules:
            - alert: SkorHataOrani
              expr: |
                (
                  sum(rate(skor_istek_toplam{durum="hata"}[5m]))
                  /
                  sum(rate(skor_istek_toplam[5m]))
                ) > 0.05
                and sum(rate(skor_istek_toplam[5m])) > 1
              for: 10m
              labels:
                siddet: sayfa
              annotations:
                runbook: "https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/12-monitoring"
    ```

=== "Bulut"

    ```yaml
    alarm:
      sahip: risk-model
      kanal:
        sayfa: gece
        bilet: sabah
      susturma: sureli
      runbook_zorunlu: true
    ```


!!! warning "Sık yapılan hata"

- Runbook adresi olmadan kuralı yayına almak. Nöbetçi sayıyı görür, ilk adımı göremez.
- Süresiz susturmayı sohbet mesajıyla yapmak. Süre ve gerekçe kayıtlıdır.

!!! tip "Bulutta yapmak"

Yönetilen Alertmanager veya Grafana alerting kurulumunda alıcı ağacını depoda tutun. Konsoldan eklenen kural, bir sonraki kurulumda kaybolur veya iki kez sayfa açar. Ağaç, sayfa ve bilet alıcılarını ayrı tutar.

## Kontrol

- [ ] Her sayfa kuralı için sahip, runbook ve süre yazdım.
- [ ] Hacim şartı olmayan oran kuralını ayıkladım.
- [ ] Sayfa ile bilet kanalını ayırdım.

## Daha fazlası

- [Alertmanager](https://prometheus.io/docs/alerting/latest/alertmanager/)
- [Grafana alerting](https://grafana.com/docs/grafana/latest/alerting/)
- [Aksiyon](aksiyon.md)
- [Olay yönetimi](olay.md)
