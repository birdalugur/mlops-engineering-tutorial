---
title: "Modül 10.4 — KServe"
description: "KServe 0.21 InferenceService, runtime ve Knative ile Standard modunu ayırır."
tags: ["kserve", "inferenceservice", "knative"]
level: ileri
duration: "25 dk"
---

# Modül 10.4 — KServe

!!! abstract "Bu bölümde"

    - Runtime kurmadan açılan bir InferenceService'in neden pending kaldığını görürsünüz.
    - Knative ile Standard modun ölçek farkını yazarsınız.
    - 0.21 çizgisinde bir ONNX InferenceService örneği uygularsınız.

## Neden

Ekip `InferenceService` YAML'ini uygular. Nesne oluşur, pod oluşmaz. Olay, seçilen formata uygun runtime bulunamadığını söyler. Helm chart'ında `ClusterServingRuntime` kaynakları ayrı pakettedir ve `kserve.servingruntime.enabled` varsayılanı kapalıdır. Denetleyici vardır, sklearn veya ONNX sunucusunun tanımı yoktur. İkinci denemede mod Knative sanılır, kümede Knative yoktur, servis yine pending kalır.

KServe 0.21 iki mod sunar. Knative modu sunucusuzdur ve istek yokken sıfıra inebilir. Standard mod, Kubernetes Deployment, Service, HPA ve Gateway API kullanır. Eski belgeler Standard moda RawDeployment da der. Standard modda HTTP için sıfırdan ölçek bu sürümde yoktur. Kurs pin'i kararlı 0.21'dir. 0.22 release candidate'tir, örnekler rc etiketine yazılmaz. Ayrıntı [sürüm tablosu](../ek/surum-tablosu.md) içindedir.

## Kavram

`InferenceService` istek yüzüdür. `predictor.model` format adını, `storageUri` yolunu ve isteğe bağlı `runtime` adını taşır. Runtime, bir `ServingRuntime` veya `ClusterServingRuntime` tanımıdır: hangi imajın, hangi formatı açacağını söyler. Format adı runtime'ın `supportedModelFormats` listesinde yoksa denetleyici pod açmaz. Üretimde `runtimeVersion` alanı imaj etiketini sabitler. Etiket boşsa runtime'ın varsayılanı çekilir ve yarın değişebilir.

Transformer, istek ve cevabı modelden önce ve sonra işleyen ek konteynerdir. Önişleme burada yaşarsa eğitimdeki sürümle aynı paket olmalıdır. Explainer, açıklama isteğini ayrı bir yoldan cevaplar ve skor yolunun gecikmesine karışmaz. ModelMesh, çok modeli tek podda yoğunlaştırmak için kullanılan ayrı bir yoldur. Bu kursun örneği tek model için InferenceService'tir.

Kurulum üç parçadır: CRD, denetleyici, runtime tanımları. 0.21 chart'ında runtime paketi `kserve-runtime-configs` adıyla ve `kserve.servingruntime.enabled=true` ile kurulur. Mod, `kserve.controller.deploymentMode` değeridir: `Knative` veya `Standard`. Gateway API, Standard modda önerilen giriş yoludur. Ingress hâlâ durur. Sıfıra ölçek yalnızca Knative modunda istek yokken anlam taşır. Standard modda en az bir replika ayakta kalır, HPA yukarı çıkar. Soğuk başlangıç, Knative'in bedelidir ve SLO'ya yazılır.

```mermaid
flowchart LR
  A["InferenceService"] --> B["Runtime"]
  B --> C["Pod"]
  D["storageUri"] --> C
  C --> E["Gateway"]
```

Nasıl okunur? InferenceService runtime seçer, runtime pod açar, storageUri modeli poda bağlar. Gateway en sondadır. Runtime kutusu yoksa pod oku çizilmez.

![KServe'in ölçek tarafındaki yeri](../assets/svg/s10-3-serving-harita.svg)

*Şekil. KServe, runtime'ları küme nesnesi yapar. Kolaylık eksenindeki ince API'nin yerine geçmez, onu da önüne alabilir.*

## Uygulama

Örnek, ONNX formatını ve MLServer runtime adını 0.21 API'siyle yazar. URI, registry'deki champion dosyasıdır. `runtime` adı kümede kurulu bir ClusterServingRuntime ile aynı olmalıdır.

=== "Kubernetes"

    ```yaml
    apiVersion: serving.kserve.io/v1beta1
    kind: InferenceService
    metadata:
      name: churn
      namespace: ml
    spec:
      predictor:
        model:
          modelFormat:
            name: onnx
          runtime: kserve-mlserver
          storageUri: s3://ml-data/churn/18/model.onnx
    ```

Kaynak uygulandıktan sonra `kubectl get inferenceservice churn -n ml` durumu hazır gösterir. Pending ve runtime bulunamadı olayı, runtime paketinin kurulmadığını söyler. Standard modda replika sıfıra inmez. Knative modda istek kesilince sıfıra inebilir, ilk istek soğuk başlangıç kadar bekler. 0.22 rc bu YAML'nin pin'i değildir.

!!! warning "Sık yapılan hata"

    - Denetleyiciyi kurup runtime paketini atlamak. InferenceService format için pod bulamaz. `kserve-runtime-configs` aynı 0.21 sürümüyle kurulur.
    - Standard modda sıfır replika beklemek. HTTP için sıfırdan ölçek Knative modundadır. Standard mod HPA ile yukarı çıkar, taban replika ayakta kalır.

!!! tip "Bulutta yapmak"

    Yönetilen Kubernetes'te KServe'i siz kurarsınız. Bulutun kendi uç noktası ayrı bir üründür ve alias numaranızı kendiliğinden okumaz. Knative kurmak istemiyorsanız Standard mod ve Gateway API yeter. GPU düğümü ayrı bir node pool'dadır. Saatlik ücret konsoldan okunur.

## Kontrol

- [ ] Kümede KServe 0.21 denetleyicisi ve en az bir ClusterServingRuntime vardır.
- [ ] InferenceService hazırdır ve storageUri champion sürümünün URI'sidir.
- [ ] Mod, Knative veya Standard olarak açık yazılmıştır ve sıfır ölçek beklentisi o moda uyar.

## Daha fazlası

- [KServe kurulumu](https://kserve.github.io/website/docs/install/kserve-install)
- [ServingRuntime](https://kserve.github.io/website/docs/concepts/resources/servingruntime)
