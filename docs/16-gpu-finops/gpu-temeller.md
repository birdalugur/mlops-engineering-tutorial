---
title: "Modül 16.1 — GPU temelleri"
description: "CUDA, sürücü uyumu, MIG, zaman dilimleme, bellek hiyerarşisi ve kartlar arası bağı birlikte kurar."
tags: [gpu, cuda, mig]
level: ileri
duration: 25 dk
---

# Modül 16.1 — GPU temelleri

!!! abstract "Bu bölümde"

- Sürücü, CUDA çalışma zamanı ve çekirdek uyumunu sürüm tablosundan okursunuz.
- MIG ile zaman dilimlemenin yalıtım farkını ayırırsınız.
- Eğitim belleğini ve NVLink ile InfiniBand katmanını yerleştirebilirsiniz.

## Neden

Bir ekip yeni bir eğitim imajını GPU düğümüne aldı. Süreç açılır açılmaz CUDA başlatması düştü. nvidia-smi sürücü satırını gösteriyordu, imajın içindeki çalışma zamanı ise başka bir aralıktaydı. İş kuyruğu yeşil kaldı çünkü pod daha yerleşmeden çöktü. Nöbetçi, hatayı bellek taşması sandı ve kart sayısını artırma talebi açtı. Asıl kopukluk, sürücü ile çalışma zamanının aynı uyum aralığında olmamasıydı.

Ertesi denemede süreç açıldı ve ilk büyük adımda bellek doldu. Parametre sığıyor gibi görünüyordu. Optimizer momentleri ve aktivasyonlar kartı taşırdı. Ekip, kartı zaman dilimleriyle iki işe böldü. İkinci iş birincinin bellek tepesini görünce o da düştü. Donanım dilimi ile zaman paylaşımı aynı korumayı vermez. Bu sayfa o iki hatayı ayırmak için durur.

## Kavram

CUDA, Compute Unified Device Architecture adının kısaltmasıdır ve NVIDIA kartında genel hesaplama platformudur. Uygulama CUDA çalışma zamanına bağlanır. Çalışma zamanı sürücüyle konuşur. Sürücü, çekirdek modülüyle birlikte gelir. Bu üçlünün uyumlu aralığı kursun sürüm tablosundadır. Bu sayfa sürüm numarası yazmaz. Kümede nvidia-smi çıktısındaki sürücü satırını tablodaki aralıkla yan yana koyun. İmaj etiketi de aynı tablodan seçilir.

Bellek hiyerarşisi, çekirdeğin veriyi nereden okuduğunu anlatır. Yazmaç ve paylaşılan bellek, akış çok işlemcisinin içindedir ve dardır. L2 önbellek karta ortaktır. HBM ya da genel aygıt belleği, modelin asıl oturduğu geniş havuzdur. CPU belleğine geçiş ayrı bir kopyadır. Eğitim adımının karttaki ayak izi dört parçadan birikir. Parametre, gradyan, optimizer durumu ve aktivasyon. Adam benzeri bir optimizer iki moment tuttuğu için optimizer dilimi parametreden geniş olabilir. Aktivasyon, yığın ve derinlikle şişer. Şekildeki paylar kavramsaldır ve ZeRO aşamasına göre kayar.

MIG, kartı bellek ve hesap birimiyle yalıtılmış örneklere böler. Bir örneğin taşması komşu örneğin belleğini doldurmaz. Profil adları kart ailesine göredir. Listeyi MIG kullanıcı rehberinden okuyun, bu metin profil uydurmaz. Zaman dilimleme, time-slicing, aynı fiziksel kartı birden fazla sürece sırayla verir. Bellek hâlâ ortaktır. Bir sürecin taşması komşuyu da düşürür. Küçük etkileşimli işlerde zaman dilimi işe yarar. Belleği dolduran eğitim işi MIG ister ya da kartı tek başına alır.

NVLink, aynı düğümdeki kartlar arasında kısa menzilli yüksek bantlı bağdır. Tensor paraleli ve kartlar arası toplu iletişim bu bağda rahatlar. InfiniBand, düğümler arasındaki düşük gecikmeli ağdır. Çok düğümlü all-reduce bu ağa ihtiyaç duyar. All-reduce, her sürecin gradyanını toplayıp ortalamayı herkese dağıtan kolektif işlemdir. Düğüm içi bağ ile düğümler arası ağı aynı hız varsayımıyla çizmek, dağıtık işin nerede bekleyeceğini gizler.

```mermaid
flowchart LR
  A["Sürücü"] --> B["CUDA çalışma zamanı"]
  B --> C["Çekirdek ve bellek"]
  C --> D["MIG veya zaman dilimi"]
  D --> E["NVLink"]
  E --> F["InfiniBand"]
```

Nasıl okunur? Soldan sağa ok, sürecin önce sürücü ve çalışma zamanında anlaştığını, sonra bellek ve paylaşım kipine oturduğunu gösterir. Son iki kutu, kartlar arası bağ ile düğümler arası ağın ayrı katmanlar olduğunu anlatır.

![Parametre gradyan optimizer ve aktivasyon bellek payı](../assets/svg/s16-1-gpu-bellek.svg)

*Şekil. Optimizer ve aktivasyon, parametreden geniş yer tutabilir. Paylar kavramsaldır.*

## Uygulama

Yerel komut, GPU düğümünde sürücü satırını ve MIG kipini basar. Çıktıyı sürüm tablosuyla karşılaştırın. Bu sayfa tabloya bağlantı vermez. Kubernetes örneği, aygıt eklentisinin zaman dilimleme yapılandırmasıdır. Şema sürümü olan v1, ürün sürümü olarak okunmaz. Bulut örneği, havuzun leke ve etiket niyetini yazar. Sağlayıcının alan adları kendi belgesinden alınır.

=== "Yerel"

    ```bash
    nvidia-smi
    nvidia-smi --query-gpu=name,memory.total,mig.mode.current --format=csv
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: time-slicing-config
      namespace: gpu-operator
    data:
      any: |-
        version: v1
        flags:
          migStrategy: none
        sharing:
          timeSlicing:
            renameByDefault: false
            resources:
              - name: nvidia.com/gpu
                replicas: 2
    ```

=== "Bulut"

    ```yaml
    nodePool:
      name: egitim
      intent:
        accelerator: gpu
        sharing: mig-or-slice
      taint:
        key: nvidia.com/gpu
        value: present
        effect: NoSchedule
    ```


!!! warning "Sık yapılan hata"

- Sürücü satırını okumadan imaj etiketini sabitlemek. Uyum aralığı sürüm tablosundadır, sohbet mesajında üretilmez.
- Zaman dilimlemeyi bellek yalıtımı sanmak. Dilimler aynı HBM havuzunu paylaşır ve bir taşma komşuyu da düşürür.

!!! tip "Bulutta yapmak"

Yönetilen düğüm havuzunda sürücü kurulumunu düğüm imajına mı yoksa GPU Operator'a mı bıraktığınızı yazın. İkisini birden aynı karta sürmek modül çakışması üretir. MIG profil listesini kart ailesinin rehberinden alın. Zaman dilimi kopya sayısını, eğitim işinin bellek tepesine göre seçin.

## Kontrol

- [ ] Sürücü satırını sürüm tablosundaki aralıkla karşılaştırdım ve numarayı metne yazmadım.
- [ ] MIG ile zaman dilimlemenin bellek yalıtımını ayrı cümlelerde anlattım.
- [ ] Parametre, gradyan, optimizer ve aktivasyonu eğitim ayak izinin parçaları olarak saydım.

## Daha fazlası

- [NVIDIA CUDA belgesi](https://docs.nvidia.com/cuda/)
- [CUDA uyumluluk rehberi](https://docs.nvidia.com/deploy/cuda-compatibility/latest/index.html)
- [MIG kullanıcı rehberi](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/index.html)
- [Kubernetes'te GPU](k8s-gpu.md)
