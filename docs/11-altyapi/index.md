---
title: "Modül 11 — Kubernetes ve IaC"
description: "ML işini Kubernetes'te çalıştırır, altyapıyı kodla kurar ve bulut hizmetini karşılaştırır."
tags: ["kubernetes", "iac", "terraform", "helm"]
level: ileri
duration: "20 dk"
---

# Modül 11 — Kubernetes ve IaC

!!! abstract "Bu bölümde"

    - Modülün serving'den sonraki işletme katmanını görürsünüz.
    - Küme nesnesi, paket ve altyapı kodunun hangi soruyu kapattığını seçersiniz.
    - Yerleşim kararını hukuk hükmü gibi yazmamayı okursunuz.

## Neden

Model servisi bir manifestle açılır, ertesi gün aynı manifest başka bir kümede açılmaz. Namespace elle yaratılmıştır, StorageClass adı kümede farklıdır, kimlik anotasyonu bir buluta gömülüdür. Terraform state birinin laptop'undadır. `terraform destroy` çalıştırılınca state kaybolduğu için artık neyin silineceği bilinmez. Eğitim pod'u `Pending` kalır çünkü GPU düğümü kodda yoktur, konsolda unutulmuştur.

Bu modül küme nesnesini, paketlemeyi ve altyapı kodunu ayırır. Nesne, işin Kubernetes'teki halidir. Helm veya Kustomize o hali ortamlara böler. Terraform veya OpenTofu kümenin kendisini ve kovayı kurar. Bulutun yönetilen ML hizmeti, aynı işi kurmamak için bir seçenektir. Avrupa ve Kanada başlığı yerleşim ve işletmeci seçimidir. Yasal hüküm bu modülde uydurulmaz.

## Kavram

Kubernetes, ML işini pod, Deployment, Job ve Service olarak çalıştırır. İstek ve limit yazılmazsa ölçek ve öncelik anlamsızdır. Helm ve Kustomize aynı YAML'i değerlerle çoğaltır. ML yığını MLflow, MinIO, Argo, KServe ve isteğe bağlı Feast veya Kubeflow parçalarından kurulur. Hepsi bir anda kurulmak zorunda değildir. Kimlik, depolama ve ağ, pod'un hangi kovaya ve hangi komşuya gideceğini kilitler. Uzun ömürlü anahtar düğüme konmaz.

Altyapı olarak kod, küme, kova ve kimlik rolünü tekrar kurulabilir yapar. State uzaktadır, git'te değildir. Pulumi ve Crossplane aynı hedefe farklı programlama modeli ile gider. Bulut ML platformu (SageMaker, Vertex AI, Azure ML) yönetilen eğitim ve uç nokta sunar. Karar, işletme yükü ile kilitlenme arasındadır. Fiyat bu sayfada yazılmaz, konsoldan okunur.

Dersler: [Kubernetes temelleri](k8s-temeller.md), [Helm ve Kustomize](helm-kustomize.md), [ML yığını](ml-yigini.md), [ağ, depolama, kimlik](ag-depolama-kimlik.md), [altyapı olarak kod](iac.md), [bulut ML](bulut-ml.md), [Avrupa ve Kanada](avrupa-kanada.md), [ölçekleme](olcekleme.md), [sorun giderme](troubleshooting.md), [güvenilirlik](guvenilirlik.md). [Lab](lab.md) kind ve Helm ile yerelde kalkar. [Kontrol listesi](kontrol-listesi.md) tek komutla kalkış ve temizliği ister. KServe sürümü [serving](../10-serving/kserve.md) dersindeki 0.21 pin'idir. Diğer pin'ler [sürüm tablosu](../ek/surum-tablosu.md) içindedir.

```mermaid
flowchart LR
  A["IaC"] --> B["Küme"]
  B --> C["Helm yığını"]
  C --> D["İş yükü"]
  D --> E["Kimlik ve kova"]
```

Nasıl okunur? Altyapı kodu kümeyi kurar, Helm yığını araçları açar, iş yükü o araçların üstüne oturur. Kimlik ve kova, iş yükünün okuduğu kaynaktır. Laptop'taki state bu okun üzerinde değildir.

![Modül 11 Kubernetes ve IaC kapak şeridi](../assets/svg/s11-banner.svg)

*Şekil. Modül, küme nesnesini, yığını ve altyapı kodunu aynı şeritte toplar.*

![Modül 11'in kurs haritasındaki yeri](../assets/svg/s11-konum.svg)

*Şekil. Altyapı, serving ve izleme bandının işletme zeminidir.*

![Kubernetes nesneleri ile ML işinin eşlemesi](../assets/svg/s11-1-k8s-nesneleri.svg)

*Şekil. Deployment çevrimiçi servisi, Job eğitimi taşır. İkisi aynı nesneye konmaz.*

## Uygulama

Fonksiyon, işin türüne göre Kubernetes nesnesini söyler. Eğitim bir Job, servis bir Deployment'tır. Karıştırmak, biten eğitimi sürekli yeniden başlatır.

```python
def nesne_sec(tur: str) -> str:
    tablo = {"egitim": "Job", "servis": "Deployment", "gece": "CronJob"}
    if tur not in tablo:
        raise ValueError("is turu yok")
    return tablo[tur]
```

`nesne_sec("egitim")` `Job` döner. Servis için `Deployment` döner. Bilinmeyen tür istisna verir. Lab bu ayrımı kind üzerindeki manifestlerde de tutar: https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/11-k8s

!!! warning "Sık yapılan hata"

    - Eğitimi Deployment ile açmak. Biten pod yeniden başlar ve ikinci bir eğitim yazar. Eğitim Job'dur.
    - Terraform state dosyasını git'e koymak. State sır ve kimlik içerir. State uzak bir kilittir.

!!! tip "Bulutta yapmak"

    Yönetilen Kubernetes kontrol düzlemini devralır, node pool ve eklentiler sizin kodunuzda kalır. Yönetilen ML hizmeti küme kurmadan eğitim açabilir. İkisini birden aynı iş için kaynak yapmak iki faturadır. Bölge, kova ve küme birlikte seçilir. Ücret konsoldan okunur.

## Kontrol

- [ ] Eğitim işi Job veya CronJob, servis Deployment olarak okunur.
- [ ] Küme ve kova tanımı kod deposundadır, state git'te değildir.
- [ ] Yerleşim kararı bir bölge adıdır, bu modülde yasa maddesi yoktur.

## Daha fazlası

- [Kubernetes kavramları](https://kubernetes.io/docs/concepts/)
- [OpenTofu](https://opentofu.org/docs/)
