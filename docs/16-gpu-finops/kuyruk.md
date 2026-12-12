---
title: "Modül 16.3 — İş kuyruğu"
description: "Kueue ve Volcano ile çete çizelgeleme, öncelik, kesme ve adil payın kuyruk kapısını kurar."
tags: [kueue, volcano, scheduling]
level: ileri
duration: 25 dk
---

# Modül 16.3 — İş kuyruğu

!!! abstract "Bu bölümde"

- Kueue kota kapısı ile Volcano yerleşim rolünü ayırırsınız.
- Çete çizelgelemenin kısmi podu neden beklettiğini görürsünüz.
- Öncelik, kesme ve adil payı aynı politika metninde yazarsınız.

## Neden

Dört işçili bir dağıtık iş kümeye verildi. Üç pod yerleşti, dördüncüsü kart kalmadığı için bekledi. Yerleşen üç süreç randevuda birbirini aradı ve saatlerce durdu. Kartlar meşguldü, gradyan akmıyordu. Çete çizelgeleme olsaydı dördü birlikte girecek, sığmazsa hiçbiri başlamayacaktı. Kısmi yerleşim, dağıtık eğitimin en pahalı boş bekleyişidir.

Ertesi hafta iki ekip aynı kuyruğa yüklendi. Birinci ekip sürekli yüksek öncelik bastı ve ikinci ekibin işi günlerce açılmadı. Öncelik, o anki sırayı belirler. Adil pay, pencere boyunca kullanılan kart saatini dengeler. İkisi yazılmayınca kuyruk, en gürültülü ekibin özel havuzu olur. Kesme de tanımsızdı. Yüksek iş düşünce alttaki iş nereden devam edeceğini bilmiyordu.

## Kavram

Kueue, Kubernetes üzerinde kuyruk ve kota kapısıdır. ClusterQueue, kümenin nominal kotasını ve kaynak aromalarını tutar. LocalQueue, bir ad alanındaki ekibin bu kotaya açılan kapısıdır. İş, LocalQueue adını etiketinde taşır ve askıda oluşur. Kueue kotayı uygun bulursa işi kabul eder ve askıyı kaldırır. Kabul, admission, kaynağın o an ayrıldığı andır. Laboratuvar manifestosundaki gpu-queue bu kapının küçük bir modelidir. Kota sayıları o dosyadadır, bu sayfa yeni kota uydurmaz.

Volcano, toplu işler için çizelgeleyicidir. PodGroup, grubun minimum üye sayısını tutar. Üye sayısı dolmadan grup yerleşmez. Buna gang scheduling, çete çizelgeleme denir. Kueue da işin bütün işçileri için kotayı birlikte ayırabilir. Bir kümede kota kapısı ile yerleşim motorunun rolünü yazın. Aynı işi iki kontrolcü birden askıya alıp bırakırsa pod titreşir. Rol paylaşımı, değişiklik kaydında tek cümleyle durmalıdır.

Öncelik, bekleyen işler arasında sırayı belirler. Preemption, yüksek öncelikli işin daha düşük işin kotasını geri almasıdır. Geri alınan işin ara kaydı yoksa o ana kadarki adım silinir. Bu yüzden kesme politikası, checkpoint aralığıyla aynı sayfada yazılır. Fair-share, adil pay, geçmiş pencerede çok kart saati yemiş ekibin yeni işini bekletir. Anlık öncelik bugünkü sırayı, adil pay ise pencerenin dengesini kurar. Ağırlıklar ekiplerin anlaştığı paydır. Sayıyı finans ile birlikte kilitleyin.

Kuyruğun sağlıklı olduğunun gözlemi, podun var olmasıyla bitmez. Kabul edilmiş işin askısı kalkar, çete üyelerinin hepsi aynı anda Running olur ve bekleyen iş Pending ya da askıda kalır. Yarım grup Running görünüyorsa çete kuralı delinmiştir. Bu gözlem, laboratuvarın ilk maddesidir.

```mermaid
sequenceDiagram
  participant L as "Yerel kuyruk"
  participant C as "Küme kuyruğu"
  participant G as "İş grubu"
  participant N as "Düğüm"
  L->>C: Grup iki kart talep eder
  C->>C: Kota ve adil pay kontrol edilir
  C->>N: Üyeler birlikte yerleşir
  N-->>G: Grup aynı anda başlar
  C-->>L: Sığmayan iş beklemeye döner
```

Nasıl okunur? Yukarıdan aşağı mesaj, yerel kuyruğun talebi küme kotasına çıkardığını ve yerleşimin ancak grup halinde düğüme gittiğini gösterir. Son mesaj, sığmayan işin kısmi pod açmadan beklediğini anlatır.

![Veri paraleli, FSDP, tensor ve boru hattı paraleli](../assets/svg/s16-2-paralellik.svg)

*Şekil. Çete halinde yerleşmeyen paralel iş, kartları bekleyişte kilitler.*

## Uygulama

Yerel fonksiyon, geçmiş kart saati az olan ekibi öne alır ve kotayı aşan işi bırakır. Bu, adil payın sıralama fikridir. Kueue'nun cohort ve ağırlık alanlarını kurulu sürümün belgesinden okuyun. Kubernetes örneği, laboratuvar ClusterQueue dosyasına bağlanan LocalQueue ve askıda bir İş'tir. Kueue etiketi kueue.x-k8s.io/queue-name olur. Bulut örneği, kesilebilir aromayı aynı kota kapısında adlandırır. Bedel yazılmaz.

=== "Yerel"

    ```python
    def fair_admit(history, waiting, quota):
        granted = []
        used = 0
        order = sorted(waiting, key=lambda job: history.get(job["team"], 0))
        for job in order:
            need = job["gpu"]
            if used + need <= quota:
                granted.append(job["name"])
                used += need
        return granted


    history = {"a": 10, "b": 2}
    waiting = [
        {"name": "buyuk", "team": "a", "gpu": 2},
        {"name": "kucuk", "team": "b", "gpu": 1},
    ]
    print(fair_admit(history, waiting, quota=2))
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: kueue.x-k8s.io/v1beta1
    kind: LocalQueue
    metadata:
      name: ekip-a
      namespace: ml-train
    spec:
      clusterQueue: gpu-queue
    ---
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: cpu-ddp
      namespace: ml-train
      labels:
        kueue.x-k8s.io/queue-name: ekip-a
    spec:
      suspend: true
      parallelism: 2
      completions: 2
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: train
              image: egitim:local
              command: ["python", "-c", "print('kuyruk')"]
              resources:
                requests:
                  cpu: "1"
                  memory: 1Gi
    ```

=== "Bulut"

    ```yaml
    flavors:
      - name: spot
        interruptible: true
      - name: on-demand
        interruptible: false
    quotaOwner: gpu-queue
    tariff: external
    ```


!!! warning "Sık yapılan hata"

- Dağıtık işin bir kısmını başlatıp eksik işçiyi beklemek. Grup ya birlikte girer ya da kuyrukta kalır.
- Kesme politikasını checkpoint aralığı olmadan açmak. Geri alınan iş sıfırıncı adımdan başlar ve kart saati çöpe gider.

!!! tip "Bulutta yapmak"

Yönetilen kümede Kueue'yu küme eklentisi olarak kurun ve her ekibe ayrı LocalQueue verin. Kesilebilir düğüm havuzunu ayrı bir kaynak aroması yapın. Talep üzerine aroma ile spot aromayı aynı isimde eritmeyin. Fiyatı aroma tanımına yazmayın, tarife aracında tutun.

## Kontrol

- [ ] ClusterQueue, LocalQueue ve iş etiketinin aynı kuyruk adında buluştuğunu gördüm.
- [ ] Çete üyelerinin hepsi birlikte Running oluyor, yarım grup kart tutmuyor.
- [ ] Öncelik, kesme ve adil pay için yazılı bir kural ve bir sahip var.

## Daha fazlası

- [Kueue belgesi](https://kueue.sigs.k8s.io/docs/)
- [Kueue kavramları](https://kueue.sigs.k8s.io/docs/concepts/)
- [Volcano girişi](https://volcano.sh/docs/home/introduction/)
- [Dağıtık eğitim](dagitik-egitim.md)
