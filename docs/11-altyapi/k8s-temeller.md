---
title: "Modül 11.1 — Kubernetes temelleri"
description: "Pod, Deployment, Job, Service, Gateway, Secret ve istek sınırını ML işiyle eşler."
tags: ["kubernetes", "pod", "job", "gateway"]
level: ileri
duration: "25 dk"
---

# Modül 11.1 — Kubernetes temelleri

!!! abstract "Bu bölümde"

    - İstek yazılmadığı için pending kalan bir eğitim pod'unu görürsünüz.
    - Servis, Job ve Deployment'ın hangi işe ait olduğunu ayırırsınız.
    - ConfigMap ile Secret'ın sınırını bir manifestte yazarsınız.

## Neden

Eğitim YAML'i `nvidia.com/gpu: 1` ister ama `resources.requests` alanına yazmaz. Zamanlayıcı GPU'yu görmez, pod CPU düğümüne oturur, süreç kart bulamaz ve yeniden başlar. Başka bir pod limit yazmaz, komşunun belleğini yer, kendisi de `OOMKilled` olur. İkisi de aynı eksik sözleşmedir: iş, ne tüketeceğini küme önceden bilmez.

Üçüncü karışıklık nesne türüdür. Model servisi Job diye açılır, istek bitince pod da biter. Eğitim Deployment diye açılır, tamamlanan konteyner yeniden eğitim başlatır. Görsel bu eşlemeyi tek bakışta tutar.

## Kavram

Pod, bir veya birkaç konteynerin çalıştığı en küçük birimdir. Deployment, pod'un istenen kopyasını ayakta tutar ve çevrimiçi servis içindir. Job, bitene kadar çalışır ve eğitim veya toplu skor içindir. CronJob, Job'u bir takvimle kurar. Service, pod'lara kararlı bir ad verir. Ingress veya Gateway API, kümenin dışından HTTP yolunu Service'e bağlar. Bu kursta Gateway API yeni girişler için tercih edilen yoldur.

ConfigMap, eşiği ve bölge adını tutar. Secret, anahtar tutar ve git'e düz metin girmez. İkisi de ortam değişkeni veya dosya olarak poda bağlanır. Kalıcı hacim (PV/PVC) pod silinse de diskin kalmasını ister. Model dosyasının asıl yeri çoğu zaman nesne deposudur, PVC değil. PVC, önbellek veya yerel deney içindir. Namespace, ekibin kotası ve ağ sınırıdır. Prod ve dev aynı namespace'te karışmaz.

İstek, zamanlayıcının ayırdığı miktardır. Limit, konteynerin aşamayacağı tavandır. İkisi de CPU, bellek ve GPU için yazılır. İstek olmadan limit yazmak, zamanlayıcıyı yanıltır. QoS ve öncelik bu sayılardan türer. [Ölçekleme](olcekleme.md) ve [sorun giderme](troubleshooting.md) bu alanlar boşsa teşhisi uzatır.

```mermaid
flowchart LR
  A["İstek"] --> B["Zamanlayıcı"]
  B --> C["Pod"]
  C --> D["Service"]
  D --> E["Gateway"]
```

Nasıl okunur? İstek zamanlayıcıya gider, zamanlayıcı pod'u bir düğüme koyar, Service pod'u adlandırır, Gateway dışarıdan Service'e gelir. İstek kutusu boşsa zamanlayıcı oku güvenilir değildir.

![Kubernetes nesnesi ile ML iş yükünün eşlemesi](../assets/svg/s11-1-k8s-nesneleri.svg)

*Şekil. Çevrimiçi skor Deployment, eğitim Job'dur. İkisi aynı kontrolörde toplanmaz.*

## Uygulama

Deployment örneği bellek isteği ve limiti taşır, hazır ol sondası ayrı bir yoldur. Eğitim bu nesneye konmaz.

=== "Kubernetes"

    ```yaml
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: churn
      namespace: ml
    spec:
      replicas: 2
      selector:
        matchLabels:
          app: churn
      template:
        metadata:
          labels:
            app: churn
        spec:
          containers:
            - name: api
              image: ghcr.io/ornek/churn:1.4.2
              ports:
                - containerPort: 8080
              resources:
                requests:
                  cpu: "500m"
                  memory: 1Gi
                limits:
                  memory: 1Gi
              readinessProbe:
                httpGet:
                  path: /readyz
                  port: 8080
    ```

İmaj etiketi sabittir, `latest` yoktur. Bellek isteği ve limiti aynıdır, böylece pod komşusundan bellek çalmaz. Hazır ol sondası `/readyz` yoluna bakar. Eğitim işi aynı dosyada `batch/v1` Job olarak ayrı yazılır ve `restartPolicy: Never` taşır.

!!! warning "Sık yapılan hata"

    - GPU'yu istek alanının dışında bir ortam değişkeniyle istemek. Zamanlayıcı yalnızca `resources.requests` okur.
    - Anahtarı ConfigMap'e koymak. ConfigMap sır değildir. Anahtar Secret veya kısa ömürlü kimliktir.

!!! tip "Bulutta yapmak"

    Yönetilen Kubernetes'te kontrol düzlemi sizin manifestiniz değildir. Node, StorageClass ve Ingress denetleyicisi bulutun eklentisidir ve adları kodda sabittir. Bölge değişince StorageClass adı da değişebilir, değer dosyasına alınır.

## Kontrol

- [ ] Servis Deployment, eğitim Job olarak ayrı dosyalardadır.
- [ ] Her konteynerde bellek isteği ve limiti yazılıdır.
- [ ] Secret git deposunda düz metin değildir.

## Daha fazlası

- [Kubernetes Pod](https://kubernetes.io/docs/concepts/workloads/pods/)
- [Gateway API](https://gateway-api.sigs.k8s.io/)
