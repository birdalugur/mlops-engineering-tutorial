---
title: "Modül 07 — Pipeline Orkestrasyonu"
description: "Eğitim ve veri işlerini zamanlanmış, izlenen ve yeniden çalıştırılabilir hatlara bağlar."
tags: ["orkestrasyon", "dag", "airflow", "dagster"]
level: orta
duration: "20 dk"
---

# Modül 07 — Pipeline Orkestrasyonu

!!! abstract "Bu bölümde"

    - Modülün yaşam döngüsündeki yerini ve bitiş ölçütünü görürsünüz.
    - Zaman, veri varlığı ve kalite kapısının aynı hatta nasıl bağlandığını izlersiniz.
    - Hangi dersin hangi işletim sorusunu cevapladığını seçersiniz.

## Neden

Pazartesi sabahı churn modeli taze görünür. Kayıt defterinde yeni bir sürüm vardır, gece işi yeşildir, nöbetçi kanalı sessizdir. Öğleden sonra risk ekibi aynı günün skorlarını ikiye böler. Sabah dağılımı ile öğlen dağılımı örtüşmez. İlk eğitim işi veri bölümünü nesne deposuna yazmıştır. İş, süre aşımına düşünce orkestratör onu yeniden başlatmış, yazma adımı aynı bölümü ikinci kez eklemiştir. Çıkış kodu sıfırdır. Satır tekilliği kimsenin sözleşmesinde yoktur. Model, şişmiş örneklemle eğitilmiş ve champion alias'ına (üretime çıkan takma ad) bağlanmıştır.

Bu kırılma bir model hatası gibi konuşulur, oysa kırılan şey işin kimliğidir. Cron satırı saati bilir, girdi sürümünü bilmez. Notebook hücresi sonucu görür, dünün yarım kalan yazmasını ayırt etmez. Orkestrasyon, kodun, verinin ve takvimin tek bir çalıştırma kaydında buluşmasıdır. Bu modül o kaydı kurar: görev bağımlılığı, yeniden deneme, geriye dönük doldurma (backfill), sensör, hizmet düzeyi hedefi (SLA) ve kalite kapısı. Kursun sabitlediği Airflow çizgisi 3.4.1'dir. Diğer araçların pin'i [sürüm tablosu](../ek/surum-tablosu.md) içindedir.

## Kavram

Orkestratör bir DAG çalıştırır. DAG, yönlü ve döngüsüz iş grafıdır: doğrulama bitmeden eğitim başlamaz, eğitim bitmeden kayıt açılmaz. Görev, grafın tek adımıdır. Görev kendi girdisini, çıktısını, zaman aşımını ve yeniden deneme politikasını taşır. Çizelge, görevin ne zaman aday olduğunu söyler. Veri varlığı (asset), bir URI ile adlandırılmış mantıksal çıktıdır. Üretici görev olay yayınlar, tüketici hat o olaya abone olur. Saat ile varlık tetikleyicisi aynı sistemde yan yana durabilir. Biri takvimi, diğeri verinin hazır oluşunu temsil eder.

Üretim hattı tek araç seçmekle bitmez. Önce kavramlar gelir: idempotency (aynı işi ikinci kez çalıştırınca sonucun değişmemesi), backfill, sensör, tetikleyici ve hata bütçesi. Sonra üç yazım modeli yan yana durur. Apache Airflow görev ve zaman merkezlidir. Prefect akışı Python fonksiyonu olarak paketler. Dagster yazılım tanımlı varlık (software-defined asset) etrafında döner. Kubernetes üzerinde Argo Workflows, Kubeflow Pipelines ve Flyte aynı kümede iş koşturur. Seçim sayfası ekip, ölçek ve küme olgunluğunu aynı çerçeveye koyar. Radar görseli bu yüzden tek kazanan göstermez.

Modülün omurgası tek bir eğitim desenidir: içeri al, doğrula, özellik üret, eğit, değerlendir, kaydet, kapıdan geçir, yayınla. Kapı AUC ve satır sayısı gibi eşikleri tutmazsa kayıt alias'ı hareket etmez. Ortamlar (dev, stage, prod) aynı grafı parametreyle ayırır, bağlantı kimliğini kopyalayarak değil. Retraining takvim, drift olayı veya performans düşüşüyle uyanır ve her uyanışın bir maliyeti vardır. Hata yönetimi, ölü mektup (dead-letter) ve idempotent yeniden çalıştırmayı nöbetçinin eline verir. Lab iki yazımı aynı kapıya bağlar. Kontrol listesi, yeşil bir kutunun değil, eşik altı modelin kayda girmediğinin gözlemlenmesini ister.

Dersler sırayla okunur, bir soru da tek dersle kapanır. [Kavramlar](kavramlar.md) sözlüğü kurar. [Airflow](airflow.md), [Prefect](prefect.md) ve [Dagster](dagster.md) aynı churn hattını kendi modelinde yazar. [Kubernetes-native hatlar](k8s-native.md) kümeye iner. [Araç seçimi](arac-secimi.md) kararı kayda bağlar. [ML pipeline deseni](ml-pipeline.md) kapıyı grafın içine koyar. [Test ve ortam](test-ortam.md) sır ile parametreyi ayırır. [Retraining](retraining.md) maliyeti tetikleyiciye bağlar. [Hata yönetimi](hata-yonetimi.md) yeniden çalıştırmayı güvenli kılar. [Lab](lab.md) ve [kontrol listesi](kontrol-listesi.md) modülü kapatır. Yayın tarafı [Model Registry](../08-registry-paketleme/index.md) modülünde, sürekli eğitim ise [CI/CD/CT](../09-cicd-ct/index.md) modülünde devam eder.

```mermaid
flowchart LR
  A["Kavramlar"] --> B["Airflow"]
  A --> C["Prefect"]
  A --> D["Dagster"]
  B --> E["Araç seçimi"]
  C --> E
  D --> E
  E --> F["ML hattı"]
  F --> G["Kalite kapısı"]
  G --> H["Kayıt"]
```

Nasıl okunur? Soldan sağa ok, üç yazım modelinin tek seçimde birleştiğini ve hattın kapıdan geçerek kayda ulaştığını gösterir. Kapı kutusuna girmeyen bir ok yoktur; eşik tutulmadan kayıt düğümü çalışmaz.

![Modül 07 orkestrasyon kapak şeridi](../assets/svg/s07-banner.svg)

*Şekil. Modül, DAG, Airflow, Dagster ve yeniden eğitimi aynı şeritte toplar.*

![Modül 07'nin kurs haritasındaki yeri](../assets/svg/s07-konum.svg)

*Şekil. Vurgu 07–09 hat bandındadır; veri modülleri geride, serving ve küme ileridedir.*

![Airflow, Prefect, Dagster ve Kubeflow radar karşılaştırması](../assets/svg/s07-1-orkestrasyon-radar.svg)

*Şekil. Eksenler Python deneyimi, Kubernetes yerliliği ve veri varlığıdır. Tek doğru araç yoktur; olgunluk seçtirir.*

## Uygulama

Aşağıdaki kapı, bu modüldeki her orkestratörün çağıracağı saf fonksiyondur. Araç değişir, eşik aynı kalır. Fonksiyon kayıt yazmaz; yalnızca geçiş veya duruş kararı verir.

```python
def kalite_kapisi(olcum: dict) -> None:
    esik = {"auc": 0.80, "satir": 1000}
    if olcum["auc"] < esik["auc"]:
        raise SystemExit("auc esik altinda, kayit yok")
    if olcum["satir"] < esik["satir"]:
        raise SystemExit("egitim seti kucuk, kayit yok")


kalite_kapisi({"auc": 0.86, "satir": 2400})
```

Çalıştırma sessiz biterse kapı açıktır. `auc` 0,79 veya satır 400 iken süreç sıfırdan farklı çıkar ve kayıt adımı hiç çağrılmaz. Lab ağacı bu kapıyı Airflow ve Dagster tanımlarına bağlar: https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/07-orkestrasyon

!!! warning "Sık yapılan hata"

    - Aracı, kırılan işi adlandırmadan seçmek. Önce çift yazma, kaçan SLA veya görünmeyen veri varlığı yazılır; radar ondan sonra okunur.
    - Prod ve dev DAG dosyalarını aynı bağlantı kimliğiyle çalıştırmak. Ortam, parametre ve gizli depodan gelir; dosyayı kopyalamak kimliği de kopyalar.

!!! tip "Bulutta yapmak"

    Yönetilen Airflow (Cloud Composer, MWAA, Astronomer) veya yönetilen Dagster, zamanlayıcı ve meta veri tabanının yüksek erişilebilirliğini devralır. DAG sözleşmesi, varlık URI'si, kapı eşiği ve nöbetçi runbook'u sizde kalır. Küme yöneticiniz Kubernetes işi istiyorsa aynı kapıyı Argo veya Kubeflow adımına koyun. Fiyat ve bölge seçimini bulut konsolundaki güncel tabloya bırakın; bu sayfa fiyat yazmaz.

## Kontrol

- [ ] Bir eğitim çalıştırmasının girdi URI'si, kod sürümü ve çıkış kodu tek ekranda yan yanadır.
- [ ] Eşik altı bir metrik, kayıt alias'ını hareket ettirmeden hattı durdurur.
- [ ] Aynı iş ikinci kez çalışınca satır sayısı ve model kimliği değişmez.

## Daha fazlası

- [Airflow 3.4 dokümantasyonu](https://airflow.apache.org/docs/apache-airflow/stable/)
- [Dagster varlık rehberi](https://docs.dagster.io/guides/build/assets)
