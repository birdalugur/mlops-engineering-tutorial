---
title: "Modül 16.4 — Dağıtık eğitim"
description: "Veri paraleli, FSDP, ZeRO, tensor ve boru hattı paraleli ile elastik eğitimin seçimini anlatır."
tags: [fsdp, ddp, ray]
level: ileri
duration: 25 dk
---

# Modül 16.4 — Dağıtık eğitim

!!! abstract "Bu bölümde"

- Veri paraleli ile durum parçalamayı bellek baskısına göre ayırırsınız.
- Tensor ve boru hattı paralelin iletişim bedelini görürsünüz.
- Ray Train, Kubeflow Trainer ve PyTorch Elastic'in randevu rolünü yazarsınız.

## Neden

Model tek karta sığdığı günlerde veri paraleli yetiyordu. Her işçi modelin kopyasını tutuyor, minibatch'i (küçük yığın) bölüyor, gradyanı all-reduce ile, yani toplayıp paylaşarak, birleştiriyordu. Parametre sayısı artınca kopya kartta yer bırakmadı. Optimizer momentleri de her işçiye tam yazılınca ilk adım bellek hatasıyla düştü. Ekip kart sayısını artırdı. Kopya da her yeni kartta tekrarlandı ve taşma sürdü. Eksik olan, durumun parçalanmasıydı.

Parçalama açılınca bellek düştü, adım süresi uzadı. Gradyan ve parametre her adımda toplanıp dağıtılıyordu. Düğümler arası ağ, düğüm içi NVLink bağından uzun bir yoldur ve iş orada bekledi. Ekip ikinci bir eksen denedi. Tek bir katman hâlâ bir karta sığmıyordu. O katmanı kartlara bölmek, tensor paraleli, ayrı bir iletişim deseni istedi. Derinliği aşamalara bölmek ise boru hattı oldu. Üç desen aynı düğmeye basılarak açılmaz.

## Kavram

Veri paraleli, data parallel, her işçide modelin tam kopyasını tutar ve minibatch'i böler. Geri yayılımın sonunda gradyanlar all-reduce ile birleşir. Basit ve hızlıdır, ta ki kopya belleğe sığmayana kadar. FSDP, Fully Sharded Data Parallel, parametre, gradyan ve optimizer durumunu işçiler arasında parçalar. İleri ve geri geçişte gereken parça toplanır, adım bitince yeniden dağılır. ZeRO, Zero Redundancy Optimizer, DeepSpeed tarafında aynı bellek sorununa aşamalı bir yanıttır. Aşama ilerledikçe optimizer, gradyan ve parametre de parçalanır. İki kütüphane aynı fikri ayrı API ile kurar. Hangisinin kurulacağını, takılı PyTorch ve DeepSpeed belgesinden okuyun.

Tensor paraleli, bir katmanın matrisini birden fazla karta böler. Ara sonuçlar sık gider gelir. Bu desen, NVLink gibi kısa bir bağ ister. Boru hattı paraleli, pipeline parallel, katmanları ardışık aşamalara dizer. Mikroparti, borunun dolu kalmasını sağlar. Aşama komşusunu beklerken oluşan boşluğa boru balonu denir. Balon, o aralıkta kartın yararlı iş yapmamasıdır. Önce veri paraleli ve FSDP deneyin. Katman tek karta sığmıyorsa tensor paraleli, derinlik aşama istiyorsa boru hattı eklenir.

PyTorch Elastic, işçi sayısı değişince randevuyu ve yeniden başlatmayı yöneten çalışma zamanıdır. torchrun bu ajanı çağırır. İşçi düşünce grup aynı ara kayıttan toparlanabilir. Ray Train, Ray üzerinde aynı eğitim fonksiyonunu birden fazla işçiye yayan kütüphanedir. Ölçek yapılandırmasında işçi sayısı ve GPU kullanımı ayrı alanlardır. Laboratuvar CPU yolunda GPU kapalı, arka uç gloo olur. NCCL, NVIDIA Collective Communications Library, kartlı çoklu işte kullanılan iletişim arka ucudur.

Kubeflow Trainer, eğitimi Kubernetes özel kaynağı olarak paketler. Eski eğitim işlemi PyTorchJob benzeri türler kullanır. Yeni trainer sürümü başka bir API grubu taşıyabilir. Tür adını kurulu sürümün belgesinden okuyun, bu sayfa API grubunu sabitlemez. Sizin yazdığınız Indexed Job ve başsız servis, randevunun ham halidir. Trainer ve Elastic bu kaydı sizin için kurar. İşin çete halinde kuyruğa girmesi hâlâ Kueue tarafındadır.

```mermaid
flowchart LR
  A["Veri paralel"] --> B["FSDP veya ZeRO"]
  B --> C["Tensor paralel"]
  C --> D["Boru hattı paralel"]
  D --> E["Elastik ajan"]
```

Nasıl okunur? Soldan sağa ok, bellek yetmeyince durum parçalamaya, katman sığmayınca tensor paraleline, derinlik büyüyünce boru hattına geçilen merdiveni gösterir. Son kutu, bu düzenin elastik bir randevu ile ayakta kaldığını anlatır.

![Dört paralellik deseninin iletişim özeti](../assets/svg/s16-2-paralellik.svg)

*Şekil. Veri paraleli gradyanı birleştirir. FSDP durumu parçalar. Tensor ve boru hattı modeli böler.*

## Uygulama

Yerel örnek, süreç grubunu gloo ile açar ve küçük bir doğrusal katmanı FSDP ile sarar. GPU gerektirmez. Üretimde NCCL ve kartlı düğüm aynı iskeletin üzerine gelir. Kubernetes örneği, iki tamamlamalı Indexed Job ve başsız servistir. Kubeflow Trainer kuruluysa aynı niyeti onun türüne taşıyın. Bulut örneği, Ray TorchTrainer ile iki işçiyi CPU'da koşturur. use_gpu alanını kart varsa açın.

=== "Yerel"

    ```python
    import torch
    import torch.distributed as dist
    from torch.distributed.fsdp import FullyShardedDataParallel as FSDP


    def main():
        dist.init_process_group(backend="gloo")
        model = FSDP(torch.nn.Linear(8, 4))
        loss = model(torch.randn(4, 8)).sum()
        loss.backward()
        dist.destroy_process_group()


    if __name__ == "__main__":
        main()
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Service
    metadata:
      name: gloo-ddp
      namespace: ml-train
    spec:
      clusterIP: None
      selector:
        job-name: gloo-ddp
      ports:
        - name: rendezvous
          port: 29500
    ---
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: gloo-ddp
      namespace: ml-train
    spec:
      completionMode: Indexed
      completions: 2
      parallelism: 2
      backoffLimit: 1
      template:
        spec:
          restartPolicy: Never
          subdomain: gloo-ddp
          containers:
            - name: train
              image: egitim:local
              env:
                - name: WORLD_SIZE
                  value: "2"
                - name: BACKEND
                  value: gloo
              resources:
                requests:
                  cpu: "1"
                  memory: 2Gi
    ```

=== "Bulut"

    ```python
    from ray.train import ScalingConfig
    from ray.train.torch import TorchTrainer


    def train_loop(config):
        import torch

        torch.manual_seed(0)
        layer = torch.nn.Linear(8, 4)
        loss = layer(torch.randn(4, 8)).sum()
        loss.backward()


    if __name__ == "__main__":
        trainer = TorchTrainer(
            train_loop,
            scaling_config=ScalingConfig(num_workers=2, use_gpu=False),
        )
        trainer.fit()
    ```


!!! warning "Sık yapılan hata"

- Bellek taşmasını kart ekleyerek çözüp her karta tam model kopyası bindirmek. Kopya da katlanır, taşma sürer.
- Tensor paralelinı yavaş düğümler arası ağda açmak. Sık ara sonuç, kısa bağ ister. Ağı ölçmeden deseni seçmeyin.

!!! tip "Bulutta yapmak"

Yönetilen kümede NCCL ve düğümler arası ağı aynı yerde doğrulayın. Ray ya da Kubeflow Trainer seçimini ekip standardı olarak yazın, iş başına yeni bir başlatıcı türetmeyin. API grubunu kurulu sürüme bakarak sabitleyin. CPU denemesinde gloo ve use_gpu kapalı kalsın.

## Kontrol

- [ ] Model tek karta sığınca veri paraleli, sığmayınca FSDP veya ZeRO diye yazdım.
- [ ] Tensor paraleli ile boru hattı paralelin iletişim desenini ayırdım.
- [ ] Randevuyu kim kuruyor, kuyruğu kim tutuyor, tek cümleyle belli.

## Daha fazlası

- [PyTorch FSDP](https://pytorch.org/docs/stable/fsdp.html)
- [PyTorch Elastic](https://pytorch.org/docs/stable/elastic/run.html)
- [Ray Train](https://docs.ray.io/en/latest/train/index.html)
- [Kubeflow Trainer](https://www.kubeflow.org/docs/components/trainer/overview/)
- [Checkpoint](checkpoint.md)
