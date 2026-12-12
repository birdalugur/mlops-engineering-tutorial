---
title: "Modül 07.10 — Hata yönetimi"
description: "Alarm, ölü mektup ve idempotent yeniden çalıştırmayla yarım kalan eğitim işini toparlar."
tags: ["hata", "retry", "dead-letter", "alarm"]
level: orta
duration: "25 dk"
---

# Modül 07.10 — Hata yönetimi

!!! abstract "Bu bölümde"

    - Yeniden denemenin satırları ikiye katladığı bir yazma adımını görürsünüz.
    - Geçici hatayı, kalıcı hatayı ve ölü mektubu ayrı kuyruklara ayırırsınız.
    - Aynı iş kimliğiyle ikinci çalıştırmanın sonucunu değiştirmediğini yazarsınız.

## Neden

Eğitim öncesi yazma görevi, bölümü tabloya `INSERT` ile basar ve nesne deposuna da parquet koyar. Ağ, parquet kapanırken zaman aşımına düşer. Görev hatalı görünür, retry politikası iki dakika sonra aynı `INSERT` cümlesini yineler. Parquet üzerine yazılır, tablo ise ikinci bir kopya alır. Üçüncü denemede satırlar üç katıdır. Model bu tablodan öğrenir. AUC yükselir çünkü kopyalar kolay örüntü üretir. Kapı geçilir. Hata, başarı gibi kayda girer.

Alarm da yanlış yerdedir. SLA, bitiş saatine bakar ve iş sonunda bittiği için susar. Satır sayısının beklenen aralığın dışına çıktığını ölçen bir kontrol yoktur. Nöbetçi ancak müşteri temsilcisi skorların yapıştığını söyleyince bakar. Hata yönetimi, retry sayısını artırmak değildir. Hangi hatanın deneneceği, başarısız mesajın nereye düşeceği ve ikinci çalıştırmanın yazmayı nasıl ezeceğidir.

## Kavram

Hatalar iki kümedir. Geçici hata kısa sürer: bağlantı reseti, 429, düğümün bir dakikalık doluluğu. Bu küme sınırlı retry ve artan bekleme ile örtülür. Kalıcı hata veridedir: şema, boş bölüm, eşik, yetki. Kalıcı hata yeniden denenmez. Deneme, aynı bozuk girdiyi meşrulaştırır. Görev tanımı hangi istisna sınıfının deneneceğini yazar. Diğerleri doğrudan hatalı duruma düşer ve alarm üretir.

Ölü mektup (dead-letter), işlenemeyen mesajın veya bölümün ayrı bir önekidir. Asıl kuyruğa geri basılmaz, böylece tüketici sonsuz döngüye girmez. Önekte gün, iş kimliği, hata sınıfı ve ham URI durur. Nöbetçi oradan tek bölümü onarır. Onarım da bir iştir ve aynı kapıdan geçer. Sessizce asıl tabloya `INSERT` yapılmaz.

İdempotent yeniden çalıştırma, iş kimliğini bölüm yolunun parçası yapar ve yazmayı değiştirme (overwrite) veya işlem (transaction) ile bitirir. İkinci deneme aynı yolu üretir, eski nesneyi değiştirir, tabloya ikinci satır eklemez. Alarm, çıkış kodunun yanında satır sayısı, boş bölüm ve kapı sonucunu taşır. Runbook ilk satırı hangi günlüğü açacağını söyler: işçi pod'u, ölü mektup öneki, meta veri durum kodu. Bu üçlü [kavramlar](kavramlar.md) sayfasındaki durum makinesine oturur.

```mermaid
sequenceDiagram
  participant Gorev as "Yazma görevi"
  participant Depo as "Bölüm deposu"
  participant Olü as "Ölü mektup"
  participant Nobet as "Nöbetçi"
  Gorev->>Depo: "kimlikle üzerine yaz"
  Depo-->>Gorev: "zaman aşımı"
  Gorev->>Olü: "kalıcıysa mesajı ayır"
  Olü-->>Nobet: "iş kimliği ve hata sınıfı"
```

Nasıl okunur? Görev önce bölümü kimlikle değiştirmeyi dener. Zaman aşımı geçiciyse aynı oka retry düşer. Kalıcı red, ölü mektuba gider ve nöbetçi kimliği oradan okur.

![İkinci denemenin aynı bölümü değiştirmesi](../assets/svg/s07-3-idempotency.svg)

*Şekil. Retry yeni satır eklemez; aynı iş kimliğinin yolu baştan yazılır.*

## Uygulama

Fonksiyon geçici hatada sınırlı deneme, kalıcı hatada ölü mektup kimliği üretir. Yazma yolu iş kimliğini taşır, böylece ikinci deneme aynı nesneyi hedefler.

```python
class KaliciHata(Exception):
    pass


def yaz_veya_ayir(is_kimligi: str, satir: int, gecici: bool) -> str:
    yol = f"s3://ml-data/churn/is={is_kimligi}/part.parquet"
    if satir < 1:
        raise KaliciHata(f"olu-mektup:{is_kimligi}")
    if gecici:
        raise TimeoutError(yol)
    return yol
```

Satır 0 ise `KaliciHata` mesajı ölü mektup kimliğini taşır ve retry politikası bu sınıfı dışlar. `gecici=True` iken `TimeoutError` deneme listesindedir ve aynı `is_kimligi` aynı yolu üretir. Nöbetçi alarmında bu yol ve hata sınıfı birlikte durur.

!!! warning "Sık yapılan hata"

    - Her istisnayı üç kez denemek. Şema hatası üç kez aynı bozuk bölümü yazar. Denenecek sınıflar görevde sayılır, diğerleri ölü mektuba gider.
    - SLA yeşil diye satır anomalisini susmak. Alarm, bitiş saatinin yanında satır sayısı ve kapı sonucunu taşır.

!!! tip "Bulutta yapmak"

    Bulut kuyruğunun ölü mektup kuyruğu (SQS, Pub/Sub, Service Bus) aynı deseni hazır sunar. Eğitim hattı kuyruk kullanmıyorsa nesne deposundaki `dead-letter/` öneki aynı işi görür. Yönetilen orkestratör alarmı kendi konusuna basar; konunun gövdesine iş kimliğini siz koyarsınız. Bölge, kuyruk ile kovanın bölgesidir.

## Kontrol

- [ ] Ağ zaman aşımı aynı bölüm yoluna yeniden yazar ve satır sayısı artmaz.
- [ ] Boş bölüm ölü mektup önekine düşer, asıl eğitim kuyruğuna dönmez.
- [ ] Alarm metninde iş kimliği, hata sınıfı ve bölüm URI'si vardır.

## Daha fazlası

- [Airflow yeniden deneme](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html)
- [Kubernetes pod hata durumları](https://kubernetes.io/docs/tasks/debug/debug-application/determine-reason-pod-failure/)
