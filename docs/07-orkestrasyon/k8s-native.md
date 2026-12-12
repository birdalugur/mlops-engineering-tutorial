---
title: "Modül 07.5 — Kubernetes-native hatlar"
description: "Argo, Kubeflow Pipelines, Flyte, Metaflow ve ZenML ile kümede eğitim işi koşturur."
tags: ["kubernetes", "argo", "flyte", "kubeflow"]
level: orta
duration: "25 dk"
---

# Modül 07.5 — Kubernetes-native hatlar

!!! abstract "Bu bölümde"

    - Küme üzerinde bir adımın imaj özeti ve kaynak sınırıyla nasıl bağlandığını görürsünüz.
    - Argo Workflows ile Flyte'in aynı pod modeline nasıl oturduğunu karşılaştırırsınız.
    - Kubeflow, Metaflow ve ZenML'i hangi ek soruyu cevapladıklarıyla konumlandırırsınız.

## Neden

Kümede bir Workflow yeşil biter. Model dosyası nesne deposuna yazılmıştır. Ertesi hafta aynı şablon yeniden koşar ve AUC düşer. YAML'de imaj `egitim:latest` tir. İki çalıştırma aynı etiketi çeker, etiket iki farklı özeti gösterir. İşin günlüğü pod silinince kaybolur. Hangi katmanın eğittiği, kümenin olayında yoktur.

İkinci kırılma kaynak sınırıdır. Adım istek yazmadan burstable bir düğüme oturur. Komşu iş bellek isteyince eğitim `OOMKilled` olur. Denetleyici görevi başarısız sayar, şablon ise aynı isteksiz pod'u yeniden açar. Kubernetes-native hat, Airflow'daki görev sözleşmesinin küme karşılığıdır: imaj özeti, istek, limit, hizmet hesabı ve artefakt URI'si adımın üzerindedir.

## Kavram

Argo Workflows, Kubernetes özel kaynağıdır. `Workflow` şablonu adımları, her adım bir konteyneri tanımlar. Denetleyici pod'ları açar, adımlar bitince durumu özel kaynağa yazar. Artefakt, nesne deposu veya artefakt deposu üzerinden adımlar arasında geçer. `latest` etiket yerine özet (digest) sabitlemek, iki çalıştırmanın aynı katmanı kullandığını gösterir. Kaynak isteği ve limiti her konteynerde durur.

Kubeflow Pipelines, bileşenleri bir grafik olarak paketler ve altında çoğu kurulumda Argo çalıştırır. Deney, çalıştırma ve artefakt izleme arayüzü ekler. Flyte, `@task` ve `@workflow` ile tipi olan görevler yazar, yürütmeyi yine pod'lara çevirir. Tip, büyük veriyi otomatik olarak blob'a taşır; XCom'a ham tablo koyma alışkanlığını keser. Metaflow, akışı Python sınıfı olarak yazar ve compute'u yerel, batch veya Kubernetes arasında değiştirir. ZenML, adımları stack'e bağlar: orkestratör, artefakt deposu ve deney izleyici ayrı bileşenlerdir. ZenML bir orkestratörün yerine de geçebilir, Airflow veya Kubeflow'u stack'in orkestratör yuvasına da oturtabilir.

Seçim, kümede zaten hangi denetleyicinin yaşadığına bakar. Argo CD ile GitOps kuruluysa Argo Workflows işletme yükünü azaltır. Kubeflow'un tamamı kurulacaksa Pipelines, notebook ve Katib ile aynı kimlik düzleminde durur. Flyte, güçlü tipli Python ve çok kiracılı yürütme isteyen platform ekibine uyar. Metaflow, bilim insanının akışını az YAML ile paketlenmek istendiğinde okunur. ZenML, orkestratörü değiştirilebilir tutmak isteyen ekibin arayüzüdür. Hepsi [araç seçimi](arac-secimi.md) çerçevesine girer. Hepsi kalite kapısını bir adım olarak taşır; kapı yoksa yeşil Workflow kayıt açar.

```mermaid
sequenceDiagram
  participant Kullanici as "Kullanıcı"
  participant Denetleyici as "İş denetleyicisi"
  participant Pod as "Eğitim podu"
  participant Depo as "Nesne deposu"
  Kullanici->>Denetleyici: "iş tanımını gönder"
  Denetleyici->>Pod: "özetli imajla pod aç"
  Pod->>Depo: "model nesnesini yaz"
  Depo-->>Denetleyici: "URI hazır"
```

Nasıl okunur? Kullanıcı tanımı denetleyiciye verir, denetleyici özetlenmiş imajla pod açar, pod depoya yazar. Geri ok, URI hazır olmadan işin kapanmaması gerektiğini gösterir.

![Kümedeki adımların varlık sırası](../assets/svg/s07-2-asset-graph.svg)

*Şekil. Adımlar arasındaki ok, dosyanın pod belleğinde değil depoda taşındığını hatırlatır.*

## Uygulama

Argo sekmesi iki adımı sıralar ve imajı etiket yerine ekibin sabitlediği sürümle yazar. Flyte sekmesi aynı sırayı tipli Python ile kurar. İkisi de boş sonucu kayıt saymaz.

=== "Kubernetes"

    ```yaml
    apiVersion: argoproj.io/v1alpha1
    kind: Workflow
    metadata:
      generateName: churn-egitim-
    spec:
      entrypoint: hat
      templates:
        - name: hat
          steps:
            - - name: dogrula
                template: dogrula
            - - name: egit
                template: egit
        - name: dogrula
          container:
            image: ghcr.io/birdalugur/mlops-egitim:1.4.0
            command: ["python", "-m", "hat.dogrula"]
            resources:
              requests:
                cpu: "1"
                memory: 2Gi
              limits:
                memory: 2Gi
        - name: egit
          container:
            image: ghcr.io/birdalugur/mlops-egitim:1.4.0
            command: ["python", "-m", "hat.egit"]
            resources:
              requests:
                cpu: "2"
                memory: 8Gi
              limits:
                memory: 8Gi
    ```

=== "Yerel"

    ```python
    from flytekit import task, workflow
    
    
    @task
    def satir_say() -> int:
        return 2400
    
    
    @task
    def egit(satir: int) -> str:
        if satir < 1000:
            raise ValueError("satir sayisi esik altinda")
        return "s3://ml-data/churn/model.onnx"
    
    
    @workflow
    def churn() -> str:
        return egit(satir=satir_say())
    ```

Argo işinde her iki konteyner bellek limiti taşır ve imaj sürümü `1.4.0` olarak sabittir. `latest` bu örnekte yoktur. Flyte işi satır eşiğini ikinci task'ta tutar. Kubeflow bileşeni aynı kapıyı bir pipeline step yapar. Metaflow `step` ve ZenML `@step` de bu fonksiyonu çağırır. Lab, kind üzerinde bu işlerden birini ayağa kaldırır: [lab](lab.md).

!!! warning "Sık yapılan hata"

    - İmaj etiketini `latest` bırakmak. İki yeşil iş iki özet çekebilir. Üretim adımı özet veya değişmez sürüm etiketi taşır.
    - Kaynak isteği yazmadan Workflow göndermek. Komşu pod bellek alınca eğitim öldürülür. İstek ve limit adımın şablonundadır.

!!! tip "Bulutta yapmak"

    Yönetilen Kubernetes (EKS, GKE, AKS) Argo veya Flyte denetleyicisini sizin adınıza kurmaz; denetleyiciyi siz veya platform ekibi kurar. Yönetilen Kubeflow dağıtımları Pipelines kontrol düzlemini devralabilir. Pod kimliği, kümenin workload identity bağından gelir, düğüme uzun ömürlü anahtar konmaz. Bölge, veri kovasıyla aynı seçilir.

## Kontrol

- [ ] Çalışan işin imaj özeti olay kaydında okunur ve önceki yeşil işle aynıdır.
- [ ] Eğitim adımında bellek isteği ve limiti yazılıdır, pod `OOMKilled` olunca limit gözden geçirilir.
- [ ] Kapı adımı başarısızsa model URI'si yayın alias'ına bağlanmaz.

## Daha fazlası

- [Argo Workflows](https://argo-workflows.readthedocs.io/en/stable/)
- [Flyte görev ve iş akışı](https://docs.flyte.org/en/latest/user_guide/basics/tasks_workflows.html)
