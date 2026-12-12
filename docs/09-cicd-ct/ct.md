---
title: "Modül 09.6 — Continuous Training"
description: "Yeni veri veya drift olayını eğitim, doğrulama ve otomatik challenger terfisine bağlar."
tags: ["ct", "retraining", "drift"]
level: orta
duration: "25 dk"
---

# Modül 09.6 — Continuous Training

!!! abstract "Bu bölümde"

    - Her veri dosyasının champion'u değiştirdiği bir geceyi görürsünüz.
    - CT durum makinesini maliyet ve kalite kapısıyla yazarsınız.
    - Başarılı eğitimin CD'yi ancak alias hareketiyle uyandırdığını ayırırsınız.

## Neden

Veri kovasına her parquet düşüşü bir eğitim işi açar. İş, kapıya bakmadan champion alias'ını günceller. Günde kırk dosya, kırk model demektir. Servis gün boyu alias peşinde pod çeker. Öğleden sonra bir dosya yarım yüklenmiştir, model o dosyayla champion olur. CT, sürekli eğitimdir, sürekli champion değişimi değildir.

Doğru döngü şöyledir. Olay aday üretir. Maliyet kapısı aynı veri kimliğini eler. Eğitim [pipeline desenini](../07-orkestrasyon/ml-pipeline.md) çalıştırır. Kalite kapısı geçilirse challenger güncellenir. Champion ancak insan onayından sonra değişir. CD, challenger'ı stage manifestine, champion'u prod manifestine yazar.

## Kavram

Continuous Training, orkestrasyon modülündeki retraining kararının CI tarafındaki işidir. Tetik, yeni bir veri varlığı, bir drift alarmı veya performans eşiğidir. Drift, dağılımın veya ilişkinin eğitimdekine göre kaymasıdır. İş, GitHub Actions'da uzun süre yaşamak zorunda değildir. Actions olayı orkestratöre bildirir, asıl graf Airflow, Dagster veya Argo'da yürür. Böylece GPU runner CI kuyruğunu tutmaz.

Durumlar: izleme, aday, eğitim, challenger, red. Red ve aynı kimlik, izlemeye döner ve GPU açmaz. Challenger, CD'nin stage işini uyandırır. Prod manifesti bu durum makinesinin çıktısı değildir. Prod, onay olayının çıktısıdır. Bu ayrım [sürekli dağıtım](cd.md) ile aynı environment kapısıdır.

CT kodu da sürümlüdür. Eğitim imajının özü, veri kimliği ve kod git kimliği registry sürümüne yazılır. İşin YAML'i depodadır, birinin laptop cron'unda değildir. Başarısız eğitim ölü mektup önekine düşer ve ertesi dosyayı zehirlemez. Başarı, alias API'sinin dönüşüdür, iş günlüğündeki bir print değildir.

```mermaid
stateDiagram-v2
  state "İzleme" as izleme
  state "Aday" as aday
  state "Eğitim" as egitim
  state "Challenger" as challenger
  [*] --> izleme
  izleme --> aday: "yeni veri veya drift"
  aday --> izleme: "kimlik aynı"
  aday --> egitim: "maliyet açık"
  egitim --> challenger: "kapı geçti"
  egitim --> izleme: "kapı kaldı"
  challenger --> izleme: "stage manifest yazıldı"
```

Nasıl okunur? İzleme, veri veya drift ile adaya geçer. Aynı kimlik eğitimi atlar. Kapı geçilince challenger, geçilmezse izleme gelir. Champion bu diyagramda bir durum değildir.

![Veri tetikleyicisinin CT hattına girmesi](../assets/svg/s09-1-uc-tetikleyici.svg)

*Şekil. Veri oku CT'ye gider. Kod oku bu diyagramın eğitim kutusunu açmaz.*

## Uygulama

Fonksiyon aday sözlüğünden bir sonraki hali söyler. Aynı veri kimliği ve kapalı kota eğitim açmaz. AUC ancak eğitim olduysa okunur.

```python
def ct_sonraki(veri_yeni: bool, auc: float | None) -> str:
    if not veri_yeni:
        return "izleme"
    if auc is None:
        return "egitim"
    if auc < 0.80:
        return "izleme"
    return "challenger"
```

Veri yeni değilse `izleme` döner. Veri yeni ve AUC henüz yoksa `egitim` döner. Eğitim sonrası 0,79 `izleme`, 0,86 `challenger` döner. `champion` dönüş değerleri arasında yoktur. CD, ancak dönüş `challenger` ise stage manifestine commit atar.

!!! warning "Sık yapılan hata"

    - Her dosya olayında champion alias'ını güncellemek. Olay adaydır. Champion onaylı CD işidir.
    - CT'yi barındırılan CPU runner'da tam veriyle çalıştırmak. Actions olayı iletir, eğitim kümedeki işte yürür.

!!! tip "Bulutta yapmak"

    Yönetilen eğitim işi CT'nin `egitim` halinde çağrılır. Çağrı, kısa ömürlü kimlikle yapılır. İşin başarı kriteri bulutun yeşil tiki değil, kapı fonksiyonunun dönüşüdür. Bölge, veri kovasıyla aynıdır. GPU ücreti konsoldan okunur.

## Kontrol

- [ ] Aynı veri kimliği ikinci bir eğitim işi açmaz.
- [ ] AUC eşiği altındaki CT çalıştırması challenger alias'ını değiştirmez.
- [ ] Stage manifesti ancak challenger alias'ından sonra commit alır.

## Daha fazlası

- [GitHub Actions olayları](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- [Airflow Asset zamanlaması](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/assets.html)
