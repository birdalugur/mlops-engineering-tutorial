---
title: "Modül 16.6 — Eğitim verimliliği"
description: "bf16, gradyan birikimi, derleme, veri yükleyici ve profil ile adımın darboğazını ayırır."
tags: [bf16, profiler, verimlilik]
level: ileri
duration: 25 dk
---

# Modül 16.6 — Eğitim verimliliği

!!! abstract "Bu bölümde"

- Karışık hassasiyet ve gradyan birikiminin belleğe etkisini görürsünüz.
- torch.compile ısınmasını profilden ayırırsınız.
- Veri yükleyici bekleyişini Nsight zaman çizelgesinde okursunuz.

## Neden

Bir ekip kart kullanımını düşük görünce yeni düğüm talebi açtı. Profiler, adım süresinin büyük kısmını veri yükleyicide gösteriyordu. Görüntü çözümü CPU'da yapılıyor, kart bir sonraki yığını bekliyordu. Yeni kart da aynı yükleyiciyi bekleyecekti. Darboğaz, sürece verinin yetişmemesiydi. Kart o pencerede aritmetik için bekliyordu. Talep, ölçümden önce açılmıştı.

İkinci denemede bf16 ve gradyan birikimi açıldı. Bellek taşması durdu, ilk adımlar ise çok yavaştı. torch.compile o adımlarda grafiği derliyordu. Ekip derlemeyi kapatınca hızlandı sandı ve asıl adım süresini hiç ölçmedi. Isınma ile kararlı adım ayrı pencerelerdir. Profil, ısınma bittikten sonraki pencereden okunur.

## Kavram

bf16, brain floating point 16, karışık hassasiyette sık kullanılan dar formattır. İleri ve geri geçiş bu formatta yürür. Ana ağırlık kopyası FP32 kalabilir. fp16 yolunda kayıp ölçekleme ayrıca kurulur. bf16'nın üs alanı geniş olduğu için birçok eğitim işi ölçeklemesiz ilerler. Sayı formatı, kartın hangi birimini kullandığını da değiştirir. Destek, kart ailesinin belgesindedir. Bu sayfa aile listesi uydurmaz.

Gradyan birikimi, gradient accumulation, mikro adımların gradyanını toplayıp seyrek optimizer adımı atar. Etkili yığın, mikro yığın, birikim sayısı ve veri paralel işçi sayısının çarpımıdır. Kart belleğine sığmayan yığın böyle taklit edilir. İletişim, optimizer adımında yoğunlaşır. Kayıp, birikim sayısına bölünmezse etkili öğrenme oranı kayar. Bölme, toplamın matematiğine dahildir.

torch.compile, modeli grafik olarak derleyip çekirdekleri birleştirir. İlk adımlar ısınmadır. Şekil değişen girdiler yeniden derleme tetikler. Profili ısınma bitince alın. PyTorch Profiler, operatörlerin CPU ve CUDA sürelerini tabloya döker. Veri yükleyici, kopya ve hesap ayrı satırlarda görünür. Nsight Systems, NVIDIA'nın zaman çizelgesi aracıdır. Çekirdek, bellek kopyası ve boşluk aynı şeritte durur. Profiler hangi operatörün beklediğini, Nsight o bekleyişin çekirdek mi kopya mı olduğunu ayırır.

Veri yükleme darboğazı, kart hazırken örneğin diskte, çözümde veya ana bellekten karta kopyada kalmasıdır. İşçi sayısı, pin_memory, kalıcı işçi ve önden getirme bu yolu kısaltır. Paylaşılan bellek dolunca işçi süreçleri kilitlenir. Kubernetes'te /dev/shm için bellek tipi emptyDir vermek bu kilidi açar. Hız artışı, profildeki bekleme satırının kısalmasıyla anlaşılır. Yüzde vaadi bu sayfada yoktur.

```mermaid
flowchart LR
  A["Veri yükleyici"] --> B["bf16 ileri geçiş"]
  B --> C["Gradyan birikimi"]
  C --> D["Derleme"]
  D --> E["Profiler"]
  E --> F["Nsight zaman çizelgesi"]
```

Nasıl okunur? Soldan sağa ok, örneğin önce yükleyiciyi, sonra dar format ve birikimi, en sonda ölçüm araçlarını geçtiğini gösterir. Son iki kutu, operatör tablosu ile zaman çizelgesinin aynı bekleyişi farklı katmanda okuduğunu anlatır.

![Dar format ve birikimin rahatlattığı bellek payları](../assets/svg/s16-1-gpu-bellek.svg)

*Şekil. Aktivasyon ve optimizer payı, format ve parçalama seçimine göre kayar.*

## Uygulama

Yerel örnek, CPU üzerinde bf16 otomatik döküm, dört adımlık birikim, derleme ve ısınma sonrası profiler tablosu üretir. GPU düğümünde device_type cuda olur. Kubernetes örneği, kart limiti yanında /dev/shm için bellek diski ayırır. Bulut örneği, aynı üç düğmeyi ortam değişkeni olarak taşır. Sürüm pinleri sürüm tablosundadır.

=== "Yerel"

    ```python
    import torch
    from torch.profiler import ProfilerActivity, profile

    model = torch.compile(torch.nn.Linear(32, 16))
    optim = torch.optim.AdamW(model.parameters(), lr=1e-3)
    loss_fn = torch.nn.MSELoss()
    micro = 4

    def step(scale):
        x = torch.randn(8, 32)
        y = torch.randn(8, 16)
        with torch.autocast(device_type="cpu", dtype=torch.bfloat16):
            loss = loss_fn(model(x), y) / scale
        loss.backward()

    step(1)
    optim.step()
    optim.zero_grad(set_to_none=True)
    with profile(activities=[ProfilerActivity.CPU]) as prof:
        for _ in range(micro):
            step(micro)
        optim.step()
    print(prof.key_averages().table(sort_by="self_cpu_time_total", row_limit=8))
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Pod
    metadata:
      name: egitim
      namespace: ml-train
    spec:
      restartPolicy: Never
      containers:
        - name: train
          image: egitim:local
          resources:
            limits:
              nvidia.com/gpu: "1"
              memory: 8Gi
          volumeMounts:
            - name: shm
              mountPath: /dev/shm
      volumes:
        - name: shm
          emptyDir:
            medium: Memory
            sizeLimit: 2Gi
    ```

=== "Bulut"

    ```yaml
    env:
      PRECISION: bf16
      GRAD_ACCUM_STEPS: "4"
      COMPILE: "1"
    profile_after_warmup: true
    ```


!!! warning "Sık yapılan hata"

- Kullanım düşük diye kart sayısını artırmak. Yükleyici bekliyorsa yeni kart da bekler.
- Profiler tablosunu derlemenin ilk adımından okumak. Isınma penceresi, kararlı adım süresini örter.

!!! tip "Bulutta yapmak"

Yönetilen eğitim işinde Profiler izini nesne deposuna, ekip etiketli bir önekle yazın. Nsight oturumunu kısa bir pencereyle alın. Tam epoch kaydı diski doldurur. Format ve birikim sayısını deney kaydına yazın ki sonraki koşu aynı ayarla açılsın.

## Kontrol

- [ ] Adım süresini yükleyici, kopya ve hesap olarak ayırdım.
- [ ] Kayıp, birikim sayısına bölünüyor.
- [ ] Profil penceresi ısınma adımlarından sonra başlıyor.

## Daha fazlası

- [PyTorch otomatik karışık hassasiyet](https://docs.pytorch.org/docs/stable/amp.html)
- [torch.compile](https://docs.pytorch.org/docs/stable/generated/torch.compile.html)
- [PyTorch Profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html)
- [Nsight Systems](https://docs.nvidia.com/nsight-systems/UserGuide/index.html)
- [GPU izleme](izleme.md)
