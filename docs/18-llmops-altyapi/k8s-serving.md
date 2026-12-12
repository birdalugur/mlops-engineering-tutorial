---
title: "Modül 18.3 — Kubernetes'te LLM"
description: "Modeli kümede önbelleğe alıp soğuk başlangıcı kısarak vLLM replikası çalıştırmak."
tags: [llmops, kubernetes, vllm]
level: ileri
duration: 35 dk
---

# Modül 18.3 — Kubernetes'te LLM

!!! abstract "Bu bölümde"

    - Model ağırlığını her pod başında yeniden indirmezsiniz.
    - Hazır olma denetimini token üretebilmeye bağlarsınız.
    - KServe, üretim yığını ve PVC önbelleğini aynı sözlükte okursunuz.

## Neden

Yoğunluk artınca yeni pod açıldı ve on dakika boyunca hazır olmadı. İmaj küçüktü, ağırlık her seferinde dış ağdan iniyordu. Kullanıcı zaman aşımı gördü, otomatik ölçekleme ise hazır olmayan podu sağlıklı sandı çünkü süreç ayaktaydı. Süreç ayakta olması, modelin token üretebilmesi değildir.

İkinci olayda iki ekip aynı PVC'ye yazdı ve biri diğerinin yarım dosyasını okudu. Model önbelleği de bir artefakttır. Sürüm etiketi, salt okunur bağlama ve hazır olma kapısı olmadan çoğaltmak, yavaşlığı yatayda çoğaltır.

## Kavram

Kümede LLM sunmak için anılan yollar vLLM Production Stack, KServe LLM runtime, KubeAI ve llm-d'dir. Hepsi pod, servis ve model yükleme işini farklı paketler. Seçim, ekibin zaten işlettiği platforma bakarak yapılır. Yeni bir kontrol düzlemi, ölçülmüş bir soğuk başlangıç kazancı yoksa eklenmez. Ortak ihtiyaç üçtür: ağırlığı önbelleğe almak, hazır olmayı modele bağlamak, sürümü imaj veya artefakt etiketinde sabitlemek.

Ağırlık OCI imajı olarak ModelCar deseninde veya bir PVC üzerinde durabilir. PVC, kalıcı birim talebidir. İndirme işi init konteynerinde veya ayrı bir önbellek işinde biter. Uygulama konteyneri salt okunur bağlar. Yarım dosya, boy ve hash kontrolünden geçmeden bağlanmaz. Soğuk başlangıç, podun programlanmasından ilk başarılı sağlık yoklamasına kadar olan süredir. Bu süre SLO'ya yazılır.

Hazır olma yoklaması `/v1/models` veya hafif bir sağlık ucudur. Bellek dolu ve model yüklü değilse pod hazır değildir. Servis, hazır olmayan poda trafik vermez. Kaynak isteği GPU adedini ve belleği açık yazar. İstek ile limit birbirinden çok ayrılırsa pod planlanır ama çalışırken komşuyu sıkıştırır. Destek platformunda LLM podu ile klasik model podu ayrı düğüm havuzlarında durabilir.

GitOps, bu manifestonun Git'te durması ve kümenin onu izlemesidir. Üretim takma adı, manifestodaki model etiketidir. Geri alma, etiketi önceki digeste çeviren bir birleştirmedir. Canary, ayrı bir Deployment ve küçük bir trafik ağırlığıdır. Eval eşiği geçmeden ağırlık büyümez.

```mermaid
flowchart LR
  A["Git manifestosu"] --> B["Onbellek isi"]
  B --> C["Hazir vLLM podu"]
  C --> D["Servis"]
  D --> E["Gateway"]
```

Nasıl okunur? Manifesto önce önbellek işini, sonra hazır vLLM podunu kurar. Servis yalnızca hazır poda trafik verir ve gateway bu servisin önündedir.

![Continuous batching, pod hazır olduktan sonra anlam kazanır](../assets/svg/s18-1-batching.svg)

*Şekil. Çizelge, modeli yüklemiş bir süreç içindir. İndirme süresi bu çizelgenin dışındadır.*

## Uygulama

Aşağıdaki istek, GPU ve hazır olma kapısını görünür kılar. İmaj etiketi örnektir. Üretimde digest pinlenir.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: destek-vllm
spec:
  replicas: 1
  selector:
    matchLabels:
      app: destek-vllm
  template:
    metadata:
      labels:
        app: destek-vllm
    spec:
      containers:
        - name: vllm
          image: vllm/vllm-openai:v0.35.0
          args: ["Qwen/Qwen2.5-1.5B-Instruct", "--host", "0.0.0.0", "--port", "8000"]
          ports:
            - containerPort: 8000
          readinessProbe:
            httpGet:
              path: /v1/models
              port: 8000
            initialDelaySeconds: 30
            periodSeconds: 10
```

vLLM 0.35.0 imaj etiketi sürüm tablosu ile birlikte doğrulanır. Ağırlık PVC'ye init işiyle inerse `args` içindeki model yolu yerel dizini gösterir. Hazır olma yeşil olmadan HPA yeni podu trafiğe katmaz.

!!! warning "Sık yapılan hata"

    Hazır olmayı TCP portuna bağlamak. Port açık, ağırlık henüz yarımdır.

    Aynı önbellek dizinine iki yazma işi bindirmek. Yarım dosya, bir sonraki podda sessiz bozulma olur.

!!! tip "Bulutta yapmak"

    Yönetilen Kubernetes ve yönetilen GPU düğümü planlamayı kısaltır. Model digest'i, hazır olma ucu ve soğuk başlangıç SLO'su sizin manifestonuzdadır.

## Kontrol

- [ ] Yeni pod, ağırlığı her seferinde dış ağdan indirmeden hazır olabiliyor.
- [ ] Hazır olma yoklaması model ucuna bakıyor.
- [ ] İmaj veya artefakt digest'i Git'te pinli.

## Daha fazlası

KServe ve Kubernetes belgeleri nesne modelini sabitler. Sürüm pinleri tablodadır.

- [KServe](https://kserve.github.io/website/latest/)
- [Kubernetes Deployment](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
