---
title: "Modül 11.3 — ML yığını"
description: "MLflow, MinIO, Argo, KServe ve isteğe bağlı Kubeflow parçalarını aynı kümeye kurar."
tags: ["mlflow", "minio", "kserve", "kubeflow"]
level: ileri
duration: "25 dk"
---

# Modül 11.3 — ML yığını

!!! abstract "Bu bölümde"

    - Her aracı ayrı namespace'te sahipsiz kurmanın izleme boşluğunu görürsünüz.
    - Çekirdek yığın ile isteğe bağlı parçayı ayırırsınız.
    - KServe 0.21 ve MLflow'un aynı kimlik düzleminde durmasını yazarsınız.

## Neden

Kümede MLflow bir namespace'te, MinIO başka birinde, KServe üçüncüde, hepsi farklı bir Helm sürümüyle ve farklı bir Service hesabıyla durur. MLflow artefaktı MinIO'ya yazamaz çünkü anahtar süresi dolmuştur ve kimse Secret'ı yenilemez. KServe modeli başka bir kovadan okur. Üç araç ayaktadır, tek bir eğitim hattı yürümüyordur. Yığın, araç listesi değil, aralarındaki sözleşmedir.

Çekirdek sözleşme şudur: deney izi MLflow'da, bayt MinIO veya eşdeğer nesne deposunda, iş Argo veya mevcut orkestratörde, servis KServe 0.21 runtime'ında. Feast ve Kubeflow'un tamamı, bu sözleşme yürümeyen ekibe eklenmez.

## Kavram

Çekirdek yığın dörtlüdür. MinIO, S3 uyumlu kovadır ve yerel labda bulut kovasının yerini tutar. MLflow izleme ve registry bu kovayı artefakt deposu yapar. Argo Workflows veya Argo CD, işi ve istenen hali taşır. KServe, [serving dersindeki](../10-serving/kserve.md) 0.21 pin'i ile runtime kurar. Dördü de `ml` veya ayrı ama belgelenmiş namespace'lerde durur. Namespace'in sahibi ve kota yazılır.

İsteğe bağlı parçalar ihtiyaca bağlanır. Feast, özellik servisi gerekiyorsa kurulur. Kubeflow Pipelines, notebook ve Katib, platform ekibi bu ürünleri işletecekse kurulur. Hepsini kurmak bir demo kümesini şişirir ve hangi parçanın prod olduğunu belirsiz kılar. Her parçanın chart sürümü pinlenir. Pin listesi [sürüm tablosundadır](../ek/surum-tablosu.md). Bu sayfa yama numarası uydurmaz.

Kimlik ortaktır. MLflow ve KServe aynı kova için farklı uzun ömürlü anahtar taşımaz. İkisi de kısa ömürlü bir rol kullanır. Labda MinIO erişim anahtarı bir Secret'tır ve git'te yoktur. Prod'da o Secret'ın yerini workload identity alır. Yığın ayakta sayılması, dört pod'un Running olması değil, bir duman eğitimin kovaya yazıp alias üretmesidir.

```mermaid
flowchart LR
  A["MinIO"] --> B["MLflow"]
  B --> C["Argo işi"]
  C --> D["KServe"]
  D --> E["Alias"]
```

Nasıl okunur? Bayt MinIO'da durur, MLflow onu artefakt diye kaydeder, Argo işi eğitir, KServe alias URI'sini açar. Kırık bir ok, pod Running olsa da hattı keser.

![Yığın parçalarının Kubernetes nesneleri](../assets/svg/s11-1-k8s-nesneleri.svg)

*Şekil. MLflow Deployment, eğitim Job, KServe InferenceService olarak durur.*

## Uygulama

Fonksiyon, çekirdek parçalardan biri eksikse yığını hazır saymaz. İsteğe bağlı parça bu kontrolün dışındadır.

```python
CEKIRDEK = ("minio", "mlflow", "argo", "kserve")


def yigin_hazir(kurulu: set[str]) -> bool:
    return set(CEKIRDEK).issubset(kurulu)
```

Dört ad da kümede varsa `True` döner. KServe yoksa `False` döner, Feast kurulu olsa bile çekirdek tamamlanmaz. Lab, kind üzerinde MinIO ve MLflow chart'larını bu sırayla kurar. KServe 0.21 runtime paketi chart sürümüyle birlikte gelir, denetleyici tek başına hazır sayılmaz.

!!! warning "Sık yapılan hata"

    - Kubeflow'un tamamını, tek bir model servisi için kurmak. Çekirdek dörtlü yürür, ek parça ihtiyaç notuyla eklenir.
    - MLflow ve KServe'e iki ayrı uzun ömürlü kova anahtarı vermek. İkisi aynı rolü kullanır, anahtar git'te durmaz.

!!! tip "Bulutta yapmak"

    Yönetilen nesne deposu MinIO'nun yerini alır, chart değeri uç noktayı değiştirir. Yönetilen MLflow veya bulutun deney hizmeti aynı sözleşmeyi devralabilir. Devralınca self-hosted kopya kapanır, iki kaynak açık kalmaz. Depolama ücreti konsoldan okunur.

## Kontrol

- [ ] MinIO veya nesne deposu, MLflow, iş koşturucu ve KServe 0.21 aynı kimlik düzleminde duman eğitim geçirir.
- [ ] Chart sürümleri pinlidir ve tablodaki çizgiyle çelişmez.
- [ ] İsteğe bağlı Kubeflow parçası, ihtiyaç notu olmadan prod namespace'ine kurulmaz.

## Daha fazlası

- [KServe kurulumu](https://kserve.github.io/website/docs/install/kserve-install)
- [MLflow izleme sunucusu](https://mlflow.org/docs/latest/self-hosting/architecture/tracking-server/)
