---
title: "Modül 16.5 — Checkpoint"
description: "Kesinti, yeniden başlatma ve spot kapasitede ara kayıtla eğitimin kaldığı adımdan sürmesini kurar."
tags: [checkpoint, spot, dayaniklilik]
level: ileri
duration: 25 dk
---

# Modül 16.5 — Checkpoint

!!! abstract "Bu bölümde"

- Ara kayda model, optimizer, adım ve rastgelelik durumunu birlikte yazarsınız.
- Kesinti duyurusunda kaydı dayanıklı depoya kapatırsınız.
- Spot ile talep üzerine kapasiteyi kesinti riskiyle nitel karşılaştırırsınız.

## Neden

Ekip, kesilebilir bir havuzda uzun bir eğitimi başlattı. On dört bininci adımda sağlayıcı kapasiteyi geri aldı. Süreç SIGTERM, yani sonlandırma sinyali, gördü ve hemen öldü. Kayıt, podun yerel diskine yazılıyordu. Disk de podla birlikte gitti. Yeni pod sıfırıncı adımdan açıldı. İki günlük kart saati panoda başarılı adım gibi durmuştu. Dayanıklı depo olmadan ara kayıt, kesinti anında yok olan bir dosyadır.

İkinci denemede kayıt nesne deposuna yazıldı. Aralık çok seyrekti. Kesinti, iki kayıt arasında geldi ve ekip yine uzun bir aralığı tekrar etti. Duyuru penceresi, sağlayıcının belgesinde yazar. Aralık, o pencereden sık olmalıdır. Sayıyı bu sayfa sabitlemez. Talep üzerine havuzda kesinti beklemezsiniz. Spot havuzda kesinti, planın parçasıdır. Rezervasyon ise süresi konuşulmuş bir taahhüttür. Birim bedel tarifededir, burada tutar yoktur.

## Kavram

Checkpoint, eğitimin kaldığı yerin tutarlı kopyasıdır. İçinde model ağırlıkları, optimizer durumu, adım sayacı ve rastgele sayı üretecinin durumu durur. Birini unutursanız devam eden koşu başka bir yola sapar. Veri yükleyicinin sırası da kayda değer. Aynı adım numarası, aynı minibatcın tekrarını önler. Kayıt, tek bir yazma gibi görünmelidir. Yarım dosya, yüklemede sessiz bozulma üretir. Önce geçici ada yazın, sonra kalıcı ada taşıyın.

Hata toleransı iki olayı ayırır. Süreç çökerse elastik ajan grubu aynı kayıtla yeniden kurar. Düğüm geri alınırsa yeni düğüm aynı depoyu okur. Her iki yolda da bütün işçiler aynı sayacı yükler. Rank sıfır yazıyorsa diğerleri yazmanın bitmesini bekler. Birden fazla işçinin aynı dosyaya yarışması kaydı böler. Okuma ucu, sayacı bir tensör olarak yayınlayıp grubu hizalar.

Spot, sağlayıcının geri çekebildiği kapasitedir. Talep üzerine kapasite, on-demand, siz bırakana kadar işte kalır. Rezervasyon, belirli bir süre için ayrılmış taahhüttür. Şekil, talep üzerine çizgiyi taban kabul edip diğerlerini daha kısa çubuklarla gösterir. Çubuklar örnek katsayıdır, tarife listesi olarak okunmaz. Seçim niteldir. Ara kayıt olgunsa ve iş bölünebiliyorsa spot havuzu anlamlıdır. Kayıt seyrekse ya da iş tek parça bitmeliyse talep üzerine ya da rezervasyon daha sakin bir yataktır.

Yeniden başlatma runbook'u, olayda izlenen adım listesi, kısadır. Depodaki son tutarlı kaydın sayacı okunur. İş, o sayaçtan bir sonraki adımla açılır. Sayaç sıfır görünüyorsa yükleme olmamıştır. Eski kayıtlar için saklama sayısı yazılır. Disk dolunca en yeni dosyayı silen bir temizlik, devam yolunu da siler. Saklama, en yeniyi tutar.

```mermaid
sequenceDiagram
  participant S as "Sağlayıcı"
  participant W as "Eğitim işi"
  participant K as "Dayanıklı depo"
  W->>K: Adım model ve sayaç yazılır
  S->>W: Kesinti duyurusu gelir
  W->>K: Son kayıt kapanır
  S->>W: Süreç durur
  W->>K: Yeni süreç aynı sayacı okur
  K-->>W: Eğitim kaldığı adımdan sürer
```

Nasıl okunur? Zaman yukarıdan aşağı akar. İş kaydı depoya yazar, duyuru gelince son kaydı kapatır, süreç durur ve yeni süreç aynı sayacı okuyup kaldığı adımdan sürer.

```mermaid
stateDiagram-v2
  [*] --> Bekliyor
  Bekliyor --> Calisiyor: kart
  Calisiyor --> Kayit: adim
  Kayit --> Calisiyor: devam
  Calisiyor --> Kesildi: spot
  Kesildi --> Bekliyor: sayac
  Calisiyor --> Tamam
  Tamam --> [*]
```

Nasıl okunur? İş bekler, kart ayrılınca çalışır ve her adımda kayıt yazar. Spot duyurusu kesinti durumuna alır. Yeni süreç sayacı okuyunca yeniden bekleyen kuyruğa döner ve tamam durumu ayrı bir çıkıştır.

![Talep üzerine, rezervasyon ve spot için göreli çubuklar](../assets/svg/s16-3-spot-maliyet.svg)

*Şekil. Çubuklar birim fiyatsız örnek katsayıdır. Spot çizgisi kesinti riskiyle birlikte okunur.*

## Uygulama

Yerel fonksiyon, sayaç ve model durumunu tek dosyaya yazar ve aynı dosyadan okur. weights_only açıktır. Kubernetes örneği, kaydı podun diskine bırakmaz, bir persistent volume claim bağlar. Birden fazla işçi okuyorsa erişim kipini deponun desteklediği paylaşıma göre seçin. Bulut örneği, nesne yolu ve SIGTERM ile kapanmayı yazar. Tutar alanı yoktur.

=== "Yerel"

    ```python
    import torch


    import os

    def write_checkpoint(path, step, model):
        blob = {"step": torch.tensor(step), "model": model.state_dict()}
        temporary = path + ".tmp"
        torch.save(blob, temporary)
        os.replace(temporary, path)


    def read_checkpoint(path, model):
        blob = torch.load(path, map_location="cpu", weights_only=True)
        model.load_state_dict(blob["model"])
        return int(blob["step"].item())
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: PersistentVolumeClaim
    metadata:
      name: ckpt
      namespace: ml-train
    spec:
      accessModes:
        - ReadWriteMany
      resources:
        requests:
          storage: 20Gi
    ---
    apiVersion: v1
    kind: Pod
    metadata:
      name: egitim-ckpt
      namespace: ml-train
    spec:
      restartPolicy: Never
      containers:
        - name: train
          image: egitim:local
          volumeMounts:
            - name: ckpt
              mountPath: /ckpt
      volumes:
        - name: ckpt
          persistentVolumeClaim:
            claimName: ckpt
    ```

=== "Bulut"

    ```yaml
    checkpoint:
      path: s3://egitim-kayit/ranker
      flush_on: SIGTERM
      keep_last: 3
      tariff: external
    ```


!!! warning "Sık yapılan hata"

- Ara kaydı kesilebilir düğümün yerel diskine yazmak. Düğüm geri alınca dosya da gider ve koşu sıfırdan açılır.
- Yalnızca modeli kaydedip optimizer ve sayacı atlamak. Devam eden koşu başka bir öğrenme yoluna sapar.

!!! tip "Bulutta yapmak"

Yönetilen nesne deposunda kayıt kovasını ekip etiketiyle açın ve yaşam döngüsü kuralını en yeni dosyaları tutacak şekilde yazın. Kesinti duyurusunun süresi sağlayıcı belgesindedir. Aralık seçimini o süreye göre yapın, bu depoya sabit bir saniye yazmayın. Birim bedeli tarife sayfasından okuyun.

## Kontrol

- [ ] Kayıtta model, optimizer durumu, adım sayacı ve rastgelelik durumu var.
- [ ] Dosya önce geçici ada yazılıp sonra kalıcı ada taşınıyor.
- [ ] Spot seçimini ara kaydın olgunluğuna bağladım ve tutar yazmadım.

## Daha fazlası

- [PyTorch model kaydı](https://pytorch.org/tutorials/beginner/saving_loading_models.html)
- [PyTorch Elastic](https://pytorch.org/docs/stable/elastic/run.html)
- [Eğitim verimliliği](verimlilik.md)
- [FinOps](finops.md)
