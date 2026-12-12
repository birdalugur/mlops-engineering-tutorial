---
title: "Modül 16 — Lab"
description: "GPU'suz ortamda Kueue kuyruğunu, CPU üzerinde gloo ile dağıtık adımı ve checkpoint devamını doğrular."
tags: [lab, kueue, gloo]
level: ileri
duration: 45 dk
---

# Modül 16 — Lab

!!! abstract "Bu bölümde"

- Kuyruğun işi kabul ettiğini kümede gözlemlersiniz.
- CPU ve gloo ile küçük bir dağıtık adımı ve ara kaydı koşarsınız.
- OpenCost raporunu isteğe bağlı tutar, bulut hesabı şart koşmazsınız.

## Neden

Modül, üç gözlemle biter. İş kuyruktan çıkar. Kesilen iş ara kayıttan devam eder. Maliyet raporu üretilir. GPU'suz bir dizüstü bu üçünü kanıtlayabilir. Kart olmadan NCCL, kartlar arası kolektif kütüphane, denemesi açılmaz. gloo arka ucu CPU üzerinde süreçler arası iletişimi kurar. Kueue manifestosu, kota kapısını küçük bir kümede gösterir. Bulut hesabı bu kanıtın parçası olarak durmaz.

OpenCost kuruluysa tahsis sorgusu aynı kümeden okunur. Kurulu olsa da bulut faturası gerekmez. Kurulu olmasa da ekip ve proje etiketine göre kart-saat tablosu rapor sayılır. Tablo para birimi taşımaz. Tarife, şirketin kendi modelindedir. Laboratuvar, depo kökünden çalışır. Komutlar labs/16-gpu altındaki dosyaları kullanır.

## Kavram

Doğrulama sırası sabittir. Önce manifestonun uygulandığını, sonra ClusterQueue gpu-queue kaydının göründüğünü izlersiniz. Kaynak aromasının adı dosyada spot olarak durur. Kota sayıları da o dosyadadır. Bu sayfa kota uydurmaz. Kabulün gözlemi, askıdaki işin askısının kalkmasıdır. Diskteki YAML, kabulün kendisi olarak okunmaz. Küme yoksa manifestoyu okuyup alan adlarını eşlemek ilk adımdır. kind gibi yerel bir küme yeter.

İkinci doğrulama dağıtık azaltmadır. Depodaki labs/16-gpu/ddp_cpu.py, işçilerin değerlerinin ortalamasını tek süreçte hesaplar. all_reduce_mean, gloo üzerindeki ortalama azaltmanın sözleşmesini GPU'suz gösterir. PyTorch kuruluysa torchrun iki süreç açar, arka uç gloo olur, cihaz CPU'dur. DistributedDataParallel küçük bir doğrusal katmanı sarar. İlk koşu ara kayda sayaç yazar. İkinci koşu aynı dosyayı okur ve sayaç artar. Sayaç sıfırdan açılıyorsa yükleme olmamıştır.

Üçüncü doğrulama rapordur. Zorunlu rapor, ekip ve proje anahtarına kart-saat biriktiren tablodur. OpenCost isteğe bağlıdır. Kurulum belgesindeki port iletimi, hizmeti yerelde açar. Sorgu /allocation/compute yoluna window parametresiyle gider. Yanıt, kurulu fiyat modelinin bölüşümüdür. Model boşsa araç yine de istekleri gruplar. Bulut konsoluna giriş bu adımda yoktur. Rapor dosyası ekip etiketini taşıyorsa kontrol listesi maddesi kapanır.

Beklenen gözlemler kısadır. ClusterQueue adı gpu-queue olur. all_reduce_mean çağrısı 2.0 ve 4.0 için 3.0 basar. torchrun ilk çalıştırmada 1, aynı ckpt dosyasıyla ikinci çalıştırmada 2 basar. OpenCost isteğe bağlıysa HTTP yanıtı tahsis gövdesi döner. Hata, hizmetin kurulu olmadığını söyler ve laboratuvarı düşürmez. Üç zorunlu gözlem duruyorsa lab tamamdır.

```mermaid
flowchart LR
  A["Kueue manifestosu"] --> B["Kabul gözlemi"]
  B --> C["CPU gloo adımı"]
  C --> D["Checkpoint devamı"]
  D --> E["Kart saat raporu"]
```

Nasıl okunur? Soldan sağa ok, önce kuyruk manifestosunun kabul gözlemine, sonra CPU üzerindeki dağıtık adıma ve ara kayda geçtiğini gösterir. Son kutu, bulut hesabı gerektirmeyen kart-saat raporudur.

![Laboratuvarda doğrulanan veri paraleli sözleşmesi](../assets/svg/s16-2-paralellik.svg)

*Şekil. CPU ve gloo yolu, gradyan birleştirmenin küçük bir provasıdır.*

## Uygulama

Komutlar depo kökünden çalışır. Önce kuyruk manifestosunu uygulayın ve ClusterQueue kaydını okuyun. Ardından depodaki ortalama fonksiyonunu çağırın. PyTorch varsa Yerel sekmedeki betiği /tmp/devam.py olarak kaydedip torchrun ile iki kez çalıştırın. CKPT yolu /tmp/ckpt.pt olur. İkinci basım bir büyür. OpenCost sekmesi isteğe bağlıdır. Hizmet yoksa kart-saat tablosu raporu kapatır.

=== "Yerel"

    ```python
    import os
    from pathlib import Path

    import torch
    import torch.distributed as dist
    from torch.nn.parallel import DistributedDataParallel as DDP


    def main():
        dist.init_process_group(backend="gloo")
        rank = dist.get_rank()
        model = DDP(torch.nn.Linear(8, 4))
        path = Path(os.environ.get("CKPT", "/tmp/ckpt.pt"))
        step = 0
        if rank == 0 and path.exists():
            blob = torch.load(path, map_location="cpu", weights_only=True)
            model.module.load_state_dict(blob["model"])
            step = int(blob["step"].item())
        step_t = torch.tensor([step], dtype=torch.int64)
        dist.broadcast(step_t, src=0)
        step = int(step_t.item()) + 1
        loss = model(torch.randn(16, 8)).sum()
        loss.backward()
        if rank == 0:
            torch.save(
                {"step": torch.tensor(step), "model": model.module.state_dict()},
                path,
            )
            print(step)
        dist.barrier()
        dist.destroy_process_group()


    if __name__ == "__main__":
        main()
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: kueue.x-k8s.io/v1beta1
    kind: ClusterQueue
    metadata:
      name: gpu-queue
    spec:
      namespaceSelector: {}
      resourceGroups:
        - coveredResources: ["cpu", "memory", "nvidia.com/gpu"]
          flavors:
            - name: spot
              resources:
                - name: cpu
                  nominalQuota: 16
                - name: memory
                  nominalQuota: 64Gi
                - name: nvidia.com/gpu
                  nominalQuota: 2
    ```

=== "Bulut"

    ```bash
    kubectl port-forward --namespace opencost service/opencost 9003 9090 >/tmp/opencost-port.log 2>&1 &
    forward_pid=$!
    ok=0
    for _ in 1 2 3 4 5 6 7 8 9 10; do
      if curl -fsS "http://127.0.0.1:9003/allocation/compute?window=60m&aggregate=namespace"; then
        ok=1
        break
      fi
      sleep 1
    done
    kill "$forward_pid"
    wait "$forward_pid" 2>/dev/null || true
    test "$ok" -eq 1
    ```


Depo kökünde kuyruk için `kubectl apply -f labs/16-gpu/kueue.yaml` ve `kubectl get clusterqueue gpu-queue` çalışır. Ortalama sözleşmesi `python -c "import importlib.util; p='labs/16-gpu/ddp_cpu.py'; s=importlib.util.spec_from_file_location('ddp', p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); print(m.all_reduce_mean([2.0, 4.0]))"` ile 3.0 basar. Dağıtık devam `CKPT=/tmp/ckpt.pt torchrun --nproc_per_node=2 --standalone /tmp/devam.py` ile iki kez koşar. İkinci basım bir büyür. GPU ve bulut hesabı gerekmez.

!!! warning "Sık yapılan hata"

- Manifestonun dosyada durmasını kuyruğun işi kabul ettiği sanmak. Gözlem, ClusterQueue kaydı ve askının kalkmasıdır.
- İkinci torchrun basımını ilk basımla karşılaştırmadan labı kapatmak. Sayaç artmıyorsa ara kayıt yüklenmemiştir.

!!! tip "Bulutta yapmak"

OpenCost'u aynı yerel kümeye kurarsanız fiyat modelini sağlayıcı konsolundan kopyalamayın. Boş modelle bile tahsis sorgusu istekleri gruplar. Raporu ekip etiketine göre dışa alın. Bulut hesabı açmak bu labın tamamlanma şartı olarak durmaz.

## Kontrol

- [ ] ClusterQueue gpu-queue kaydını gördüm ve aroma adını dosyayla eşledim.
- [ ] all_reduce_mean 2.0 ve 4.0 için 3.0 bastı ya da gloo DDP adımı bitti.
- [ ] İkinci koşuda sayaç bir büyüdü ve rapor ekip etiketini taşıyor.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/16-gpu)
- [Kueue belgesi](https://kueue.sigs.k8s.io/docs/)
- [PyTorch dağıtık](https://docs.pytorch.org/docs/stable/distributed.html)
- [Kontrol listesi](kontrol-listesi.md)
