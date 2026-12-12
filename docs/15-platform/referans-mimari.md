---
title: "Modül 15.3 — Referans mimari"
description: "Veri, özellik, eğitim, kayıt defteri, tahmin hizmeti ve izleme katmanlarının sözleşmesini yan yana okutur."
tags: [mimari, kayıt-defteri, özellik-deposu]
level: ileri
duration: 25 dk
---

# Modül 15.3 — Referans mimari

!!! abstract "Bu bölümde"

- Altı katmanın giriş ve çıkış sözleşmesini ayrı ayrı yazarsınız.
- Eğitim ile yayın arasındaki özellik tanımı kopuşunu katmana bağlarsınız.
- Kayıt defterinin soy ağacı olmadan yayının nasıl boş kaldığını görürsünüz.

## Neden

Eğitim işi gelir alanını son otuz günün ortalamasıyla üretiyordu. Yayın servisi aynı adı taşıyan alanı son isteğin ham değeri sandı. İki iş aynı depodan okuyordu, aynı fonksiyonu çağırmıyordu. Skorlar kaydı, şikayet artınca fark edildi. Özellik deposu olsaydı tanım bir kez yazılır, iki taraf aynı sürümü okurdu. Katman eksikliği, model hatası gibi göründü.

Referans mimari, her ekibin yeniden çizeceği bir poster olarak durmaz. Ortak sözleşmedir. Veri katmanı nesneyi ve sürümünü saklar. Özellik katmanı tanımı paylaşır. Eğitim katmanı işi çalıştırır. Kayıt defteri modeli ve soyunu tutar. Tahmin hizmeti, serving, isteğe cevap verir. İzleme katmanı hizmet sağlığı ile karar kalitesini ayrı sinyallerde okur. Sıra bozulunca geri alma hangi halkadan döneceğini bilemez.

## Kavram

Veri katmanı eğitim diliminin adresini ve zaman penceresini yazar. Özellik deposu, feature store, bu dilimden üretilen değerin adını, sahibini ve tazeliğini tutar. Eğitim kodu özelliği dosyadan kopyalamaz, depodan ister. Yayın kodu aynı isteği aynı sürümle yapar. İki kod yolu ayrı formül büyütürse depo sözleşmesi bozulmuş demektir. Sözleşme testi bu sapmayı yayın öncesi yakalar.

Eğitim katmanı iş kuyruğuna girer, hızlandırıcıyı kota içinden alır ve artefaktı kayıt defterine bırakır. Kayıt defteri sürüm, aşama, metrik ve veri adresini birlikte saklar. Aşama, modelin deneme, doğrulama veya üretim durumunda olduğunu söyler. Soy ağacı, hangi kod ve hangi veri ile üretildiğini gösterir. Soy satırı boşsa yayın kapısı açılmaz.

Tahmin hizmeti kayıt defterindeki onaylı sürümü çalıştırır. İzleme, gecikme ve hata ile birlikte tahmin dağılımını ve gelen etiket geldikçe kaliteyi okur. Altı katman bir halka oluşturur. İzleme sinyali veri sözleşmesine geri döner. Halka kopuksa ekip yalnızca servis yeşiline bakar. Referans resim, her halkanın sahibini de yazar. Sahip boşsa katman süs olarak kalır.

Açık birleşim bu resmi parçalardan kurar. Nesne deposu, özellik deposu, hat, kayıt defteri ve yayın servisi ayrı araçlar olabilir. Sözleşme, araç logosundan önce gelir. Araç değişince giriş ve çıkış adları yerinde kalır. Bu sayfa belirli bir dağıtımın sürümünü seçmez. Sürüm tablosu o pinleri taşır.

```mermaid
flowchart LR
  A["Veri"] --> B["Özellik deposu"]
  B --> C["Eğitim"]
  C --> D["Kayıt defteri"]
  D --> E["Tahmin hizmeti"]
  E --> F["İzleme"]
  F --> A
```

Nasıl okunur? Soldan sağa halka, verinin özellik ve eğitim üzerinden kayıt defterine, oradan tahmin hizmetine geçtiğini gösterir. İzlemeden veriye dönen ok, sinyalin sözleşmeyi yeniden beslediğini anlatır.

![Referans mimarinin portal ve altyapı katmanlarıyla ilişkisi](../assets/svg/s15-1-platform-katman.svg)

*Şekil. Üstte portal ve orkestrasyon, altta hesaplama ve depolama durur. Altı işlev bu katmanlara dağılır.*

## Uygulama

Yerel fonksiyon, altı addan birini kabul etmeyen katman sözleşmesini reddeder. Kubernetes örneği onaylı imajla yayın dağıtımını kurar. İmaj etiketi platformun onay listesinden gelir. Bulut belgesi aynı altı katmanı yönetilen adlarla eşler. Fiyat ve ürün sürümü bu sayfada yoktur.

=== "Yerel"

    ```python
    KATMANLAR = ("veri", "ozellik", "egitim", "kayit", "yayin", "izleme")


    def sozlesme(katman: str, giris: str, cikis: str) -> dict[str, str]:
        if katman not in KATMANLAR:
            raise ValueError("bilinmeyen katman")
        if not giris or not cikis:
            raise ValueError("giris ve cikis zorunlu")
        return {"katman": katman, "giris": giris, "cikis": cikis}
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: skor-yayin
      namespace: skor-ekibi
    spec:
      replicas: 2
      selector:
        matchLabels:
          app: skor-yayin
      template:
        metadata:
          labels:
            app: skor-yayin
        spec:
          containers:
            - name: api
              image: registry.local/skor-yayin:onayli
              ports:
                - containerPort: 8080
    ```

=== "Bulut"

    ```yaml
    katmanlar:
      veri: nesne-deposu
      ozellik: ozellik-deposu
      egitim: yonetilen-is
      kayit: model-kaydi
      yayin: cevrimici-uc
      izleme: metrik
    sahip: platform
    ```


!!! warning "Sık yapılan hata"

- Eğitim kodu ile yayın kodunun özellik formülünü ayrı dosyalarda büyütmesi. Aynı ad, ayrı anlam üretir.
- Kayıt defterine metrik yazıp veri adresini ve kod sürümünü boş bırakmak. Geri alma hangi artefakta döneceğini bilemez.

!!! tip "Bulutta yapmak"

Yönetilen kayıt ve yayın hizmetlerinde modelin aşama adını yereldekiyle aynı tutun. Veri bölgesi ile yayın bölgesi veri yerleşimi kararınıza uysun. Özellik adı yüksek kardinaliteli kullanıcı kimliği taşımasın.

## Kontrol

- [ ] Altı katmanın her biri için bir giriş ve bir çıkış cümlesi yazdım.
- [ ] Özellik tanımının eğitim ve yayında aynı sürümden okunduğunu kontrol ettim.
- [ ] Kayıt defterinde soy satırı boşsa yayını durduran kuralı ekledim.

## Daha fazlası

- [Kubeflow tanıtımı](https://www.kubeflow.org/docs/started/introduction/)
- [MLflow belgesi](https://mlflow.org/docs/latest/index.html)
- [Özellik deposu belgesi](https://docs.feast.dev/)
- [Çok kiracılık](cok-kiracilik.md)
