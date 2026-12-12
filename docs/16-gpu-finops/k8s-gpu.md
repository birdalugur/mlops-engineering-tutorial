---
title: "Modül 16.2 — Kubernetes'te GPU"
description: "NVIDIA GPU Operator, aygıt eklentisi, DCGM, leke ve düğüm seçici ile kartı kümeye ilan eder."
tags: [kubernetes, gpu-operator, dcgm]
level: ileri
duration: 25 dk
---

# Modül 16.2 — Kubernetes'te GPU

!!! abstract "Bu bölümde"

- GPU Operator'ın sürücü, eklenti ve dışa aktarıcıyı nasıl topladığını görürsünüz.
- Leke ve düğüm seçici ile kartlı düğümü sıradan podlardan ayırırsınız.
- DCGM sayaçlarının Prometheus'a hangi yoldan çıktığını izlersiniz.

## Neden

Platform ekibi üç GPU düğümünü kümeye aldı ve etiketleri boş bıraktı. Genel amaçlı bir web podu, bol CPU gördüğü için o düğüme oturdu. Ardından eğitim işi yerleşemedi. Kart fiziksel olarak duruyordu, Kubernetes ise nvidia.com/gpu kaynağını ilan etmiyordu. Aygıt eklentisi yoktu. Ekip düğümü yeniden kurdu. İkinci denemede eklenti kalktı, leke unutuldu ve yine bir yan servis kartlı düğümün CPU'sunu yedi.

İzleme de eksik kaldı. Pod çalışıyor görünüyordu. Kartın sıcaklığı, bellek doluluğu ve kullanım oranı hiçbir panoda yoktu. DCGM dışa aktarıcı kurulmamıştı. Nöbetçi, boşta kartı dolu sandı çünkü podun CPU grafiği hareket ediyordu. Operatör, eklenti, leke ve sayaç aynı teslimatın parçalarıdır. Biri düşünce kart kümede var sayılır, işe yaramaz.

## Kavram

NVIDIA GPU Operator, sürücü, konteyner araç takımı, aygıt eklentisi ve DCGM dışa aktarıcıyı kümede işlenen bir paket olarak kurar. Aygıt eklentisi, device plugin, düğümün kartını Kubernetes kaynağı olarak ilan eder. Kaynak adı nvidia.com/gpu olur. Pod, limit alanında bu adı ister. İstek, düğümde ilan edilen sayıdan büyükse pod beklemede kalır. Zaman dilimi veya MIG açıksa ilan edilen sayı, fiziksel kart sayısından fazla görünebilir. O sayıyı kapasite planına fiziksel kart diye yazmayın.

Leke, taint, düğümü sıradan podlara kapatır. GPU Operator sıklıkla nvidia.com/gpu anahtarını NoSchedule etkisiyle basar. Eğitim podu aynı anahtar için toleration taşır. Tolerasyonu olmayan iş o düğüme oturmaz. Düğüm seçici, node selector, podu kartlı düğümün etiketine bağlar. Seçici olmadan tolerasyon, podu herhangi bir lekeli düğüme de bırakabilir. İkisini birlikte yazın. Afinite kuralları, aynı işin kartlarını aynı düğümde veya bilinen bir rafta toplamak için seçicinin üstüne eklenir.

DCGM, Data Center GPU Manager, kartın kullanım, bellek, güç ve sıcaklık sayaçlarını okuyan NVIDIA bileşenidir. DCGM exporter bu sayaçları Prometheus metni olarak yayınlar. Servis izleyicisi, exporter hizmetini kazır. Metrik adları DCGM_FI_DEV_ ile başlar. Pano, bu adları uydurmaz, exporter'ın yayınladığı adı kullanır. Operatörün kurduğu hizmetin etiketini, kurduğunuz sürümün örneğinden doğrulayın. Bu sayfa ürün sürümü yazmaz.

Operatörün sürücüyü mü yoksa düğüm imajının mı getireceğini baştan yazın. İki yol birden aynı modülü yüklemeye kalkarsa kart düğümde kaybolur. Bakım penceresinde operatörü kapatmak, ilan edilen nvidia.com/gpu sayısını sıfırlar ve kuyruk dolmaya başlar. Bu yüzden operatör yükseltmesi, kuyrukta bekleyen iş ve sürücü uyum aralığıyla aynı değişiklik kaydında durur.

```mermaid
flowchart LR
  A["GPU Operator"] --> B["Aygıt eklentisi"]
  B --> C["Leke ve seçici"]
  C --> D["Pod kart ister"]
  D --> E["DCGM dışa aktarıcı"]
  E --> F["Metrik deposu"]
```

Nasıl okunur? Soldan sağa ok, kartın önce eklentiyle ilan edildiğini, sonra leke ve seçiciden geçerek poda bağlandığını gösterir. Son ok, çalışan podun sayaçlarının metrik deposuna ayrıca aktığını anlatır.

![Haftanın saat dilimlerine göre GPU doluluk ısısı](../assets/svg/s16-4-gpu-isi.svg)

*Şekil. Gece ve hafta sonu boş kalan kart, pod ayakta olsa da düşük kullanım olarak okunur.*

## Uygulama

Yerel komut, düğümde kart listesini basar. Kubernetes örneği, leke tolerasyonu ve düğüm seçicisini aynı podda taşır. Seçici etiketinin adını, operatörün düğüme bastığı etiketle eşleyin. Bulut örneği, yönetilen havuzun leke niyetini yazar. Havuz API'sinin alan adları sağlayıcı belgesindedir. Buradaki YAML niyeti sabitler.

=== "Yerel"

    ```bash
    nvidia-smi -L
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Pod
    metadata:
      name: egitim-is
      namespace: ml-train
      labels:
        team: arastirma
        project: ranker
    spec:
      restartPolicy: Never
      nodeSelector:
        nvidia.com/gpu.present: "true"
      tolerations:
        - key: nvidia.com/gpu
          operator: Exists
          effect: NoSchedule
      containers:
        - name: train
          image: egitim:local
          resources:
            limits:
              nvidia.com/gpu: "1"
    ```

=== "Bulut"

    ```yaml
    nodePool:
      name: egitim
      schedule:
        taint:
          key: nvidia.com/gpu
          value: present
          effect: NoSchedule
        labels:
          nvidia.com/gpu.present: "true"
          workload: gpu-train
    ```


!!! warning "Sık yapılan hata"

- Aygıt eklentisi olmadan düğümü GPU düğümü ilan etmek. Fiziksel kart, nvidia.com/gpu kaynağı basılmadan çizelgeye girmez.
- Leke basıp tolerasyonu unutmak ya da tolerasyon verip seçiciyi boş bırakmak. Kartlı düğüm ya boş kalır ya da yanlış işe açılır.

!!! tip "Bulutta yapmak"

Yönetilen Kubernetes'te GPU Operator kurulumunu düğüm havuzunun imaj politikasıyla aynı değişiklik kaydında tutun. DCGM exporter hizmetinin etiketini, kurduğunuz paketin servisinden okuyup ServiceMonitor'a yazın. Sayaç adını panoda serbest metin olarak türetmeyin.

## Kontrol

- [ ] nvidia.com/gpu isteği, tolerasyon ve düğüm seçicisi aynı podda duruyor.
- [ ] Operatörün sürücü yolu ile düğüm imajının sürücü yolu çakışmıyor.
- [ ] DCGM exporter'dan en az bir kullanım sayacının metrik deposuna aktığını doğruladım.

## Daha fazlası

- [NVIDIA GPU Operator](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html)
- [GPU paylaşımı](https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-sharing.html)
- [Leke ve tolerasyon](https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/)
- [İş kuyruğu](kuyruk.md)
