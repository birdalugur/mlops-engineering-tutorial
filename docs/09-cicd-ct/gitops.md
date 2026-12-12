---
title: "Modül 09.5 — GitOps"
description: "Argo CD veya Flux ile kümenin istediği hali Helm ve Kustomize üzerinden git'ten çeker."
tags: ["gitops", "argocd", "flux", "helm"]
level: orta
duration: "25 dk"
---

# Modül 09.5 — GitOps

!!! abstract "Bu bölümde"

    - Elle apply edilen bir değişikliğin neden geri geldiğini görürsünüz.
    - Application ve Kustomize yamasının ortam ayrımını yazarsınız.
    - ApplicationSet ile çok ortamın aynı şablondan türediğini okursunuz.

## Neden

Nöbetçi prod'da bir env değişkenini `kubectl edit` ile değiştirir. Skor düzelir gibi olur. Üç dakika sonra Argo CD uygulaması `OutOfSync` görür ve git'teki eski değeri geri yazar. Düzeltme kaybolur. Nöbetçi Argo'yu suçlar. Argo, git'i kaynak kabul ettiği için doğru işi yapmıştır. Eksik olan, düzeltmenin commit edilmemesidir.

İtmeli CD'de iş biter ve kümenin o anki hali unutulur. GitOps'ta istenen hâl her turda yeniden uygulanır. Sapma, bir özellik değil, onarılacak bir farktır. Bu yüzden acil değişiklik de bir commit'tir. Commit küçükse geri alma da küçüktür.

## Kavram

Argo CD, `Application` özel kaynağıyla bir git yolunu bir namespace'e bağlar. `syncPolicy.automated` sapmayı kendiliğinden kapatır. `prune` git'ten silinen nesneyi kümeden de siler. `selfHeal` elle yapılan değişikliği geri alır. Flux aynı işi `Kustomization` ve `HelmRelease` ile yapar. İkisi de çekme modelidir. Seçim, ekipte hangisinin zaten çalıştığıdır. İkisini birden aynı namespace'e koymak iki kaynak üretir.

Ortam ayrımı, aynı chart'ın farklı değer dosyalarıdır. Helm'de `values-stage.yaml` ve `values-prod.yaml` imaj özünü ve replika sayısını ayırır. Kustomize'da overlay aynı işi yapar. Sır, değer dosyasına düz metin yazılmaz. Değer dosyası bir Secret adını referans verir. ApplicationSet, stage ve prod uygulamalarını bir listeden üretir. Liste git'tedir, kümede elle kopyalanan Application YAML'i yoktur.

İmaj özü değer dosyasında tam özet olarak durur. CD işi bu satırı güncelleyen commit'i atar. Argo CD commit'i görür ve çeker. İnsan Argo arayüzünden imaj değiştirmez. Arayüz senkron durumunu gösterir. Bu model [sürekli dağıtım](cd.md) ile biter, [Kubernetes](../11-altyapi/helm-kustomize.md) modülünde chart yazımı derinleşir.

```mermaid
flowchart LR
  A["Git manifesti"] --> B["Argo CD"]
  B --> C["Küme"]
  C --> D["Sapma"]
  D --> B
```

Nasıl okunur? Git, Argo CD'nin tek girdisidir. Argo kümeyi o hale çeker. Kümedeki sapma Argo'ya geri bildirilir ve bir sonraki turda git haline döner.

![GitOps çekmesi ve itmeli dağıtım](../assets/svg/s09-3-gitops-vs-push.svg)

*Şekil. Solda iş küneye iter. Sağda küme git'ten çeker ve sapmayı kapatır.*

## Uygulama

Application, lab manifest yolunu `main` revizyonundan `ml` namespace'ine bağlar. Otomatik senkron, prune ve self-heal açıktır. Depo URL'si bu kursun deposudur.

=== "Kubernetes"

    ```yaml
    apiVersion: argoproj.io/v1alpha1
    kind: Application
    metadata:
      name: churn
      namespace: argocd
    spec:
      project: default
      source:
        repoURL: https://github.com/birdalugur/mlops-engineering-tutorial
        path: labs/09-cicd/manifest
        targetRevision: main
      destination:
        server: https://kubernetes.default.svc
        namespace: ml
      syncPolicy:
        automated:
          prune: true
          selfHeal: true
    ```

Uygulama `Synced` ve `Healthy` ise git yolu ile küme aynıdır. Elle bir env değişikliği bir sonraki turda geri gelir. Kalıcı düzeltme `labs/09-cicd/manifest` altına commit'tir. Flux kullanıyorsanız aynı yol bir `Kustomization` kaynağının `spec.path` alanına yazılır. İki araç aynı path'i birden yönetmez.

!!! warning "Sık yapılan hata"

    - Acil düzeltmeyi yalnızca `kubectl edit` ile bırakmak. selfHeal değişikliği siler. Düzeltme commit olur, sonra senkron turu onu uygular.
    - Stage ve prod Application'ını aynı değer dosyasına bağlamak. Özet ve replika karışır. Her ortam kendi values veya overlay dosyasını okur.

!!! tip "Bulutta yapmak"

    Yönetilen Kubernetes'te Argo CD veya Flux siz kurulur. Bulutun kendi dağıtım hizmeti itme modeli sunuyorsa onu GitOps ajanıyla aynı nesneye birden bağlama. Tek kaynak git kalsın. Ajanın kimliği, manifest deposunu okuyan kısa ömürlü bir belirteçtir.

## Kontrol

- [ ] Prod imaj özü git'teki değer dosyasında düz metin olarak okunur ve kümedeki pod ile aynıdır.
- [ ] Elle yapılan bir env değişikliği, commit yoksa bir sonraki senkron turunda geri alınır.
- [ ] Stage ve prod farklı değer dosyaları kullanır.

## Daha fazlası

- [Argo CD otomatik senkron](https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/)
- [Flux](https://fluxcd.io/flux/)
