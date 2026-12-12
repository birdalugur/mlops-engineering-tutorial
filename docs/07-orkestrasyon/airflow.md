---
title: "Modül 07.2 — Apache Airflow"
description: "Airflow 3.4.1 üzerinde TaskFlow, Asset ve Kubernetes yürütücülerini eğitim hattına bağlar."
tags: ["airflow", "taskflow", "asset", "kubernetes"]
level: orta
duration: "25 dk"
---

# Modül 07.2 — Apache Airflow

!!! abstract "Bu bölümde"

    - Airflow 3.4.1 bileşenlerini ve Task SDK içe aktarımını ayırırsınız.
    - Asset olayının zaman çizelgesinden farkını bir eğitim çıktısında görürsünüz.
    - KubernetesExecutor ile KubernetesPodOperator'ın ayrı sözleşmeler olduğunu uygularsınız.

## Neden

Eğitim görevinin pod'u bellek sınırında ölür. Kubernetes olayı `OOMKilled` yazar. Airflow arayüzünde görev bir süre çalışıyor görünür, sonra zamanlayıcı kalp atışını kaçırdığı için görevi başarısız işaretler. Nöbetçi, eski alışkanlıkla web sunucusunun günlüğüne bakar. Airflow 3'te arayüz, API sunucusunun önündedir; görev günlüğü işçi pod'undadır. Yanlış yerde aramak yirmi dakika sürer. Bu sırada yeniden deneme aynı bellek sınırıyla ikinci pod'u da öldürür.

İkinci sorun varlık tarafındadır. Görev, parquet'i yazamadan `outlets` üzerinden Asset olayı yayınlayacak şekilde sıralanmıştır. Tüketici DAG uyanır, nesne deposunda günün dosyası yoktur. Airflow, URI'nin temsil ettiği baytları okumaz; URI bir addır. Yazmanın bittiğini ancak görev kodu garanti eder. Kurs bu sayfayı Airflow 3.4.1 ve onunla gelen Task SDK 1.4.1 çizgisinde tutar. Ayrıntı [sürüm tablosu](../ek/surum-tablosu.md) satırındadır.

## Kavram

Airflow 3, DAG yazımını çalışma zamanından ayırır. DAG yazarı `airflow.sdk` paketinden `dag`, `task` ve `Asset` alır. Eski `airflow.decorators` ve `airflow.models` yolları yeni işte kullanılmaz; ileri sürümde kalkacak içe aktarımlardır. Çalışma zamanında scheduler hangi görevin sırası geldiğine karar verir, DAG processor dosyaları ayrıştırır, worker görevi yürütür, triggerer ertelenmiş işleri bekler, API server arayüz ve REST sözleşmesini taşır. Meta veri veritabanı durumun kaynağıdır. Görev kodu bu veritabanına doğrudan bağlanmaz; Task Execution API üzerinden durum, XCom ve bağlantı okur.

TaskFlow API, görevi Python fonksiyonu yapar. `@task` dönüş değeri XCom ile taşınır. Büyük veri XCom'a konmaz; fonksiyon bir URI döndürür, baytlar nesne deposunda kalır. Asset, Airflow 2.4'te Dataset adıyla gelen kavramın 3.0'daki adıdır. `Asset(name=..., uri=...)` mantıksal bir gruptur. Üretici `@task(outlets=[varlik])` ile olay yayınlar. Tüketici DAG `schedule=[varlik]` ile o olaya bağlanır. `@asset` kısayolu, tek görevli bir DAG ve aynı adlı varlığı birlikte üretir. Olay, yazmanın kendisi değildir. Fonksiyon önce dosyayı kapatır, sonra döner.

KubernetesExecutor her Airflow görevini ayrı bir pod yapar. KubernetesPodOperator ise görevin, seçtiği imajla ek bir pod başlatmasıdır ve Celery dahil herhangi bir yürütücüde çalışabilir. İkisini üst üste koymak, pod içinde pod demektir: maliyet, kimlik ve günlük iki katmana yayılır. Eğitim imajı PodOperator ile sabitlenir, yürütücü ise kümenin iş modeline göre seçilir. 3.4.1'de bağlantı testi, kayıtlı bağlantı ile istek gövdesini karıştırmaz; test ya saklananı ya da gönderileni kullanır. Rendered alan temizliği de her çalıştırmada eski kayıtların tamamını silmez. Bu iki davranış, hata ayıklarken eski sürüm alışkanlığını bozar.

```mermaid
sequenceDiagram
  participant Isleyici as "DAG işleyici"
  participant Plan as "Zamanlayıcı"
  participant Isci as "İşçi"
  participant Varlik as "Varlık olayı"
  Isleyici->>Plan: "grafı ayrıştır"
  Plan->>Isci: "görevi ver"
  Isci->>Varlik: "yazma bitince olayı yayınla"
  Varlik-->>Plan: "tüketici çizelgesi uyanabilir"
```

Nasıl okunur? İşleyici grafı zamanlayıcıya verir, zamanlayıcı işçiyi görevlendirir, işçi yazma bittikten sonra varlık olayını yayınlar. Olay oku, dosya kapanmadan tüketicinin uyanmaması gerektiğini sıraya koyar.

![Airflow'un diğer orkestratörler arasındaki konumu](../assets/svg/s07-1-orkestrasyon-radar.svg)

*Şekil. Airflow, zaman ve görev olgunluğu yüksek ekiplerde güçlüdür; varlık ekseni Dagster tarafında daha belirgindir.*

## Uygulama

Yerel sekme TaskFlow ve Asset olayını gösterir. Kubernetes sekmesi eğitim imajını ayrı bir podda çalıştırır. İki sekme de `airflow.sdk` ile DAG kurar. Kurs pini 3.4.1'dir.

=== "Yerel"

    ```python
    from datetime import datetime
    
    from airflow.sdk import Asset, dag, task
    
    egitim = Asset(name="churn_egitim", uri="s3://ml-data/churn/egitim.parquet")
    
    
    @dag(
        schedule="@daily",
        start_date=datetime(2026, 1, 1),
        catchup=False,
        tags=["churn"],
    )
    def churn_egitimi():
        @task
        def satir_say() -> int:
            return 2400
    
        @task(outlets=[egitim])
        def yaz(satir: int) -> str:
            if satir < 1000:
                raise ValueError("satir sayisi esik altinda")
            return "s3://ml-data/churn/egitim.parquet"
    
        yaz(satir_say())
    
    
    churn_egitimi()
    ```

=== "Kubernetes"

    ```python
    from datetime import datetime
    
    from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator
    from airflow.sdk import dag
    
    
    @dag(schedule="@daily", start_date=datetime(2026, 1, 1), catchup=False)
    def churn_pod():
        KubernetesPodOperator(
            task_id="egit",
            name="churn-egit",
            namespace="ml",
            image="ghcr.io/birdalugur/mlops-egitim:1",
            cmds=["python", "-m", "hat.egit"],
            get_logs=True,
            on_finish_action="delete_pod",
        )
    
    
    churn_pod()
    ```

Yerel sekmede satır 1000'in altındaysa `yaz` görevi istisna fırlatır ve Asset olayı yayınlanmaz. Kubernetes sekmesinde imaj etiketi eğitim kodunun sürümüdür; `on_finish_action` pod'u görev bitince siler, günlük ise Airflow'a akar. Yürütücüyü ayrıca KubernetesExecutor yapmak, bu pod'un içinde bir pod daha açar. Labda aynı kapı her iki yazıma bağlanır: [lab](lab.md).

!!! warning "Sık yapılan hata"

    - Varlık olayını dosya kapanmadan yayınlamak. Tüketici boş URI'de uyanır. `outlets` yalnızca yazma ve checksum bittikten sonra çalışan görevde durur.
    - OOMKilled pod'u Airflow başarı saymak için `retries` artırmak. Bellek isteği ve limiti pod şablonunda yükseltilmeden deneme aynı öldürmeyi tekrarlar.

!!! tip "Bulutta yapmak"

    Cloud Composer, MWAA ve Astronomer, scheduler, API server ve meta veri tabanını yönetir. DAG deposu, imaj etiketi, KubernetesPodOperator hizmet hesabı ve Asset URI'si sizin sözleşmenizdir. Yönetilen hizmet bir bölgede açılır; eğitim verisinin kovası aynı bölgede durursa çıkış trafiği sakin kalır. Sürüm yükseltmesini 3.4.1 pin'inden, [sürüm tablosu](../ek/surum-tablosu.md) güncellenmeden yapmayın. Bağlantı testi 3.4.1'de karışık gövde kabul etmez; gizli anahtarı istek ile kayıtlı kaydı birleştirerek denemeyin.

## Kontrol

- [ ] DAG dosyası `airflow.sdk` içe aktarır ve 3.4.1 ortamında ayrışır.
- [ ] Eşik altı satır sayısında Asset olayı görünmez, tüketici DAG uyanmaz.
- [ ] Eğitim pod'unun imaj etiketi ve bellek limiti görev tanımından okunur.

## Daha fazlası

- [Airflow Task SDK](https://airflow.apache.org/docs/task-sdk/stable/)
- [Asset tanımları](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/assets.html)
