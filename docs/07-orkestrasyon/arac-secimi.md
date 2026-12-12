---
title: "Modül 07.6 — Araç seçimi"
description: "Ekip, ölçek, Kubernetes olgunluğu ve veri odağına göre tek orkestratör seçer."
tags: ["orkestrasyon", "karar", "airflow", "dagster"]
level: orta
duration: "25 dk"
---

# Modül 07.6 — Araç seçimi

!!! abstract "Bu bölümde"

    - İki arayüzün nöbetçiyi neden yorduğunu somut bir vardiyada görürsünüz.
    - Karar çerçevesini ekip, ölçek, küme ve veri odağı eksenlerinde uygulatırsınız.
    - Seçimi kısa bir karar kaydına bağlarsınız.

## Neden

Platform ekibi Pazartesi Airflow kurar, veri bilimi Çarşamba Prefect deployment'ı açar, bir başka kabile Dagster daemon ister. Cuma gecesi eğitim gecikir. Nöbetçi üç arayüze bakar, üç parola yöneticisi kaydı dener, asıl hatayı dördüncü dakikada değil kırkıncı dakikada bulur. Hata basittir: kalite kapısı bir araçta vardır, diğer ikisinde kopyalanmamıştır. Araç çokluğu, kapının üç kez yazılmasını da getirmiştir ve biri eskidir.

Seçim, radar grafiğindeki en yüksek alana sahip aracı ilan etmek değildir. Radar, ekibin bugünkü olgunluğunu konuşturur. Python ile akış yazan ve kümesi genç olan ekip, Prefect veya Metaflow ile başlar. Varlık sahipliği dağılmış bir veri platformu Dagster'a yakındır. Takvim, backfill ve kurumsal bağlantı havuzu oturmuşsa Airflow 3.4.1 o havuzu taşır. Küme zaten Argo CD ile yönetiliyorsa Workflows, yeni bir kontrol düzlemi açmadan iş koşturur.

## Kavram

Çerçeve dört soru sorar. Birincisi ekip: DAG yazacak kişi sayısı, Python rahatlığı ve nöbetçinin hangi arayüzü uykudan açıp okuyabildiği. İkincisi ölçek: günde onlarca görev ile binlerce görev aynı meta veri tabanını yormaz. Üçüncüsü Kubernetes olgunluğu: pod, hizmet hesabı ve kaynak kotası günlük dilde varsa küme yerlisi araç sadeleşir; yoksa yönetilen bir kontrol düzlemi işletme yükünü alır. Dördüncüsü odak: iş zamanı mı, veri ürünü mü. Zaman odağı görev grafına, veri odağı varlık grafına yaslanır.

Geçişin de bir maliyeti vardır. Mevcut Airflow DAG'lerini ikinci bir ürüne taşımak, kapı fonksiyonu dururken bile aylarca iki scheduler demektir. Çerçeve, mevcut yatırımı bir girdi yapar. Yeni hat mevcut araçta yazılıyorsa ikinci araç için bahane üretmeyin. Yeni hat varlığın kendisiyse ve Airflow yalnızca saat çalıyorsa, tüketici tarafını Dagster veya bir Asset tetikleyicisi ile büyütmek yeterli olabilir. Kubeflow'un tamamını, tek bir eğitim işi için kurmak platform maliyeti doğurur. Tek iş Argo veya mevcut Airflow'un PodOperator'ına sığar.

Karar bir ADR (mimari karar kaydı) cümlesidir: seçilen araç, reddedilen araç, nöbetçi arayüzü, kapı fonksiyonunun nerede yaşadığı ve gözden geçirme tarihi. Tarih gelince radar yeniden okunur. O güne kadar ikinci orkestratör kurulmaz. Bu sayfa [Kubernetes-native hatlar](k8s-native.md) ile [ML pipeline deseni](ml-pipeline.md) arasında durur. Desen araçtan bağımsızdır, araç desenin taşıyıcısıdır.

```mermaid
flowchart LR
  A["Ekip ve nöbet"] --> E["Tek araç"]
  B["Ölçek"] --> E
  C["Küme olgunluğu"] --> E
  D["Veri odağı"] --> E
  E --> F["Karar kaydı"]
```

Nasıl okunur? Dört girdi tek seçime akar, seçim bir karar kaydında durur. Kayıt kutusuna doğrudan giden tek ok seçim kutusundandır.

![Dört orkestratörün olgunluk radarı](../assets/svg/s07-1-orkestrasyon-radar.svg)

*Şekil. Eksenler ekip bağlamına göredir; en geniş alan, o ekibin bugünkü açığını kapatan araçtır.*

## Uygulama

Fonksiyon bir başlangıç önerisi üretir. Sonuç ADR'ye yazılır, sessizce ikinci bir kurulum açmaz.

```python
def orkestrator_sec(varlik_merkezi: bool, k8s_olgun: bool, airflow_var: bool) -> str:
    if airflow_var and not varlik_merkezi:
        return "airflow"
    if varlik_merkezi and not k8s_olgun:
        return "dagster"
    if k8s_olgun and not airflow_var:
        return "argo"
    if not k8s_olgun and not airflow_var:
        return "prefect"
    return "airflow"
```

`airflow_var` doğru ve varlık merkezi değilse öneri Airflow'dur; kurumsal havuz dururken ikinci ürün açılmaz. Varlık merkezi öndeyse ve küme gençse öneri Dagster'dır. Küme olgun ve Airflow yoksa öneri Argo'dur. Dönüş değeri karar kaydının ilk satırıdır, kurulum komutu kendiliğinden çalışmaz.

!!! warning "Sık yapılan hata"

    - Nöbetçi arayüzünü saymadan araç eklemek. Her yeni UI, gece tanı süresini uzatır. Seçim kaydı tek arayüz adlandırır.
    - Radardaki en yüksek skoru evrensel kazanan ilan etmek. Eksenler ekibe göredir; başka ekibin radarı başka aracı büyütür.

!!! tip "Bulutta yapmak"

    Yönetilen Airflow, yönetilen Dagster veya bulutun kendi pipeline hizmeti, kontrol düzleminin yamasını devralır. Seçim kaydı yine sizde kalır: hangi hat hangi üründe, kapı hangi depoda, nöbetçi hangi konsola bakar. İki yönetilen hizmeti aynı hat için açmak faturayı ve kimliği ikiye böler. Bölgeyi veri kovasıyla birlikte seçin.

## Kontrol

- [ ] Üretim eğitim hattı tek orkestratör arayüzünde görünür.
- [ ] Karar kaydında seçilen araç, gerekçe ve gözden geçirme tarihi yazılıdır.
- [ ] Kalite kapısı seçilen araçta bir kez tanımlıdır ve kopya eşik taşımaz.

## Daha fazlası

- [Airflow yürütücü seçimi](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html)
- [Dagster ile Airflow karşılaştırması için Dagster kavramları](https://docs.dagster.io/getting-started)
