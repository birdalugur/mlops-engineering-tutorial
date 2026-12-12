---
title: "Modül 07.3 — Prefect"
description: "Python fonksiyonunu flow, deployment ve work pool ile çalışan bir hatta çevirir."
tags: ["prefect", "flow", "work-pool"]
level: orta
duration: "25 dk"
---

# Modül 07.3 — Prefect

!!! abstract "Bu bölümde"

    - Flow ile deployment arasındaki sınırı bir eğitim betiğinde görürsünüz.
    - Work pool ve worker'ın hangi altyapıda koştuğunu adlandırırsınız.
    - Yeniden denemeyi kalıcı veri hatasından ayırırsınız.

## Neden

Veri bilimci `python egit.py` ile dizüstünde modeli üretir. AUC iyi görünür, dosya yerel `models/` klasörüne düşer. Üretimde aynı dosya üç haftadır çalışıyordur; kimse deployment oluşturmamıştır. Cuma günü imaj güncellenir, worker hâlâ eski checkout'u işler. Prefect arayüzünde akış yeşildir çünkü yerel süreç de bir flow çalıştırmasıdır. Yeşil kayıt, üretim deployment'ının çalıştığını söylemez.

İkinci kırılma work pool'dadır. Kubernetes pool'u tanımlıdır, worker süreci ise kimsenin laptop'unda `prefect worker start` ile bir kez açılıp kapanmıştır. Kuyrukta deployment bekler, pod oluşmaz. Nöbetçi Airflow alışkanlığıyla scheduler günlüğüne bakar. Prefect'te zamanlama deployment'ın üzerindedir, işi alan süreç worker'dır. İkisi ayrı süreçlerdir.

## Kavram

Prefect'te `@task` tek adımı, `@flow` adımların bileşimini yazar. Fonksiyon dönüşü Python nesnesidir; büyük tablo yine bir URI olarak taşınır. `retries` ve `retry_delay_seconds` geçici hatalara konur. Satır eşiği gibi kalıcı red, istisna olarak yükselir ve retry listesine girmez. Flow'u doğrudan çağırmak geliştirme içindir. Üretim, bir deployment ister: hangi kod sürümü, hangi parametre, hangi takvim veya olay.

Work pool, altyapı tipidir. Process pool yerel süreç çalıştırır. Docker pool imaj çalıştırır. Kubernetes pool pod açar. Worker, pool'u dinleyen süreçtir ve kuyruktaki işi o tipe çevirir. Pool boşsa deployment zamanında uyanır ama yürütülecek yer bulamaz. Bu yüzden worker'ın kendisi de bir dağıtımdır: kümede bir Deployment olarak yaşar, laptop oturumuna bağlı kalmaz.

Gözlemlenebilirlik akış çalıştırmasının durumudur. Parametre, süre ve istisna arayüzde durur. Model dosyası, metrik eşiği ve kayıt alias'ı Prefect'in dışında, sizin kapı fonksiyonunuzdadır. Prefect işin sırasını ve yerini tutar. Kapı, [kavramlar](kavramlar.md) sayfasındaki idempotent yazma ile aynı bölüm yolunu kullanır. Airflow Asset olayının karşılığı burada bir flow'un bitişi veya bir otomasyon kuralıdır. Kural, metrik dosyası yazılmadan sonraki flow'u uyandırmaz.

```mermaid
flowchart LR
  A["Flow kodu"] --> B["Deployment"]
  B --> C["Work pool"]
  C --> D["Worker"]
  D --> E["Kapı"]
  E --> F["Kayıt URI"]
```

Nasıl okunur? Ok, kodun ancak deployment olduktan sonra bir pool'a düştüğünü ve worker olmadan pod veya sürecin oluşmadığını gösterir. Kapı, kayıt URI'sinden önce durur.

![Prefect'in Python deneyimi eksenindeki yeri](../assets/svg/s07-1-orkestrasyon-radar.svg)

*Şekil. Prefect, fonksiyon yazmaya alışık ekipte hızlı açılır; küme ve varlık olgunluğu ayrıca seçilir.*

## Uygulama

Flow, eşik altı satırda istisna fırlatır. `retries` yalnızca `satir_say` görevinde durur. Kalıcı red, flow gövdesindedir ve yeniden denenmez.

```python
from prefect import flow, task


@task(retries=2, retry_delay_seconds=30)
def satir_say() -> int:
    return 2400


@flow(name="churn-egitim")
def churn_egitimi() -> str:
    satir = satir_say()
    if satir < 1000:
        raise ValueError("satir sayisi esik altinda")
    return "s3://ml-data/churn/egitim.parquet"


if __name__ == "__main__":
    print(churn_egitimi())
```

Doğrudan çağrı geliştirme kaydıdır. Üretim için aynı flow bir deployment olarak paketlenir ve Kubernetes work pool'una bağlanır. Worker kümede ayrı bir süreç olarak ayakta durur. Beklenen gözlem: satır 2400 iken URI basılır, satır 400 iken `ValueError` çıkar ve URI dönmez.

!!! warning "Sık yapılan hata"

    - Yerel `python egit.py` başarısını üretim deployment'ı sanmak. Arayüzde deployment adı, kod sürümü ve pool adı birlikte okunur.
    - Worker'ı etkileşimli oturumda bırakmak. Oturum kapanınca kuyruk birikir. Worker, kümede yeniden başlayan bir Deployment olarak yaşar.

!!! tip "Bulutta yapmak"

    Prefect Cloud akış metadatasını ve otomasyon kurallarını barındırır. Kod, imaj ve work pool'un Kubernetes kimliği sizin hesabınızdadır. Yönetilen kontrol düzlemi bir bölgede durur; eğitim verisi hangi bölgedeyse worker o bölgenin kümesinde çalışır, aksi halde veri dışarı akar. Ücret kalemini konsoldan okuyun, bu sayfa fiyat yazmaz.

## Kontrol

- [ ] Üretim işi bir deployment adıyla görünür, yerel süreç çalıştırmasıyla karışmaz.
- [ ] Worker en az bir work pool dinler ve süreç yeniden başlatınca kuyruğu almaya devam eder.
- [ ] Eşik altı satır, retry tüketmeden flow'u hatalı bitirir.

## Daha fazlası

- [Prefect flow belgesi](https://docs.prefect.io/v3/concepts/flows)
- [Prefect work pool](https://docs.prefect.io/v3/deploy/infrastructure-concepts/work-pools)
