---
title: "Modül 16.10 — GPU bulutları"
description: "Hiperscaler, GPU bulutu ve kendi veri merkezi arasında talep, veri yeri ve yetenekle karar verir."
tags: [bulut, on-prem, kapasite]
level: ileri
duration: 25 dk
---

# Modül 16.10 — GPU bulutları

!!! abstract "Bu bölümde"

- Hiperscaler, özel GPU bulutu ve kendi veri merkezinin rolünü ayırırsınız.
- Kararı talep şekli, veri ikameti ve işletme yeteneğiyle kurarsınız.
- Kart ailesinin adını güncel katalogdan okur, tutar yazmazsınız.

## Neden

Bir ekip üç aylık bir deneme için üç yıllık taahhütlük bir havuz açtı. Deneme bitince kuyruk boşaldı, taahhüt sürdü. Finans, boş ayları projenin başarısızlığı olarak yazdı. Kapasite şekli ile sözleşme şekli uyuşmamıştı. Dalgalı iş, kesilebilir veya talep üzerine havuzda koşabilirdi. Taahhüt, yıl boyu dolu kuyruk için durur. Süre, kartın adına bakılarak seçilmez.

Başka bir ekip veriyi kendi merkezinden çıkaramıyordu. Özel bir GPU bulutu daha geniş kart ailesi vadediyordu. Veri aktarımı kuralı kapıyı kapattı. Kart ailesi, verinin oturduğu yerin yanında anlamlıdır. Hiperscaler ise kimlik, ağ ve nesne deposunu kartın yanında hazır tutar. Seçim, katalogdaki en yeni ada göre yapılmaz. İşletme yeteneği, veri yeri ve talep şekli birlikte bakar.

## Kavram

Hiperscaler, geniş kimlik, ağ, depolama ve yönetilen Kubernetes kataloğu olan genel buluttur. GPU burada bir düğüm havuzu ailesidir. Ailenin adı sağlayıcının güncel kataloğundadır. Bu sayfa aile adı ve tutar listelemez. Avantaj, kartın yanındaki hizmetlerin aynı hesapta durmasıdır. Ağ, nesne deposu ve kimlik hazırdır. Sınır, kıt kart ailesinde kotanın gecikmesi ve düğümler arası ağın her havuzda aynı olmamasıdır.

GPU bulutu, hızlandırıcı kapasitesine odaklanan özel sağlayıcıdır. Kıt kartlara daha doğrudan erişim vadeder. Platformun geri kalanını siz taşırsınız. Kuyruk, operatör, izleme ve maliyet etiketi sizin paketinizdir. Veri ikameti ve ağ yolu ayrıca konuşulur. Katalog vaadi, verinin o bölgeye gidebildiği gün anlamlıdır. Sözleşmeyi kart adedi üzerinden kurmadan önce ara kayıt ve çete çizelgeleme olgunluğunu yazın.

Kendi veri merkezi, on-prem, kartın ve verinin sizin işlettiğiniz tesiste durmasıdır. Yıl boyu dolu bir kuyruk, veri çıkış yasağı ve Kubernetes ile sürücü işletebilen bir ekip bu yatağı anlamlı kılar. Dolu olmayan bir salon, taahhüdün tesis halidir. Sürücü, GPU Operator, Kueue ve yedek parça aynı işletme yüküdür. Bu yükü taşımayan ekip, katalogdaki kartı alsa da kuyruğu işletemez.

Karar rehberi niteldir. Sürekli dolu kuyruk, veri tesiste ve ekip kümeyi işletiyorsa kendi veri merkezi öne çıkar. Sürekli dolu kuyruk ve veri bulutta kalabiliyorsa hiperscaler rezervasyonu sakin bir yataktır. Dalgalı iş ve olgun ara kayıt, kesilebilir havuzu açar. Kayıt seyrekse talep üzerine havuz daha az sürpriz üretir. Birim bedel her seçenekte tarifededir. Şekildeki çubuklar örnek katsayı olarak kalır. Çok düğümlü all-reduce, ortak gradyan birleştirme, gerekiyorsa ağın adı da karara yazılır. NVLink düğüm içidir. Düğümler arası kumaş ayrıca doğrulanır.

```mermaid
flowchart TD
  A["Talep deseni"] --> B{"Kuyruk yıl boyu dolu mu"}
  B -->|"Evet"| C["Kendi küme veya rezervasyon"]
  B -->|"Hayır"| D["Kesintili havuz adayı"]
  D --> E{"Ara kayıt olgun mu"}
  E -->|"Evet"| F["Spot kapasite"]
  E -->|"Hayır"| G["Talep üzerine kapasite"]
```

Nasıl okunur? Üstten alta ok, önce kuyruğun yıl boyu dolu olup olmadığına, sonra ara kaydın olgunluğuna bakar. Dallar, taahhüt ile kesilebilir havuzu nitel olarak ayırır ve tutar taşımaz.

![Taahhüt ve kesilebilir kapasite için göreli çubuklar](../assets/svg/s16-3-spot-maliyet.svg)

*Şekil. Karar rehberi çubukları fiyat listesi olarak kullanmaz. Risk ve süreklilik birlikte okunur.*

## Uygulama

Yerel fonksiyon, dört evet hayır sorusundan bir yatak adı döndürür. Bu ad bir satın alma emri taşımaz. Kubernetes örneği, kendi kümedeki havuzun etiket ve lekesini yazar. Bulut örneği, hiperscaler havuzunun niyetini tutar alanı olmadan yazar. Kart ailesi kodu, sağlayıcı kataloğundan seçim anında okunur.

=== "Yerel"

    ```python
    def tercih(surekli_kuyruk, veri_yerel, ekip_isletebilir, kayit_olgun):
        if veri_yerel and surekli_kuyruk and ekip_isletebilir:
            return "kendi-veri-merkezi"
        if surekli_kuyruk:
            return "hiperscaler-rezervasyon"
        if kayit_olgun:
            return "kesilebilir-havuz"
        return "talep-uzerine"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Node
    metadata:
      name: gpu-node-ornek
      labels:
        workload: gpu-train
        nvidia.com/gpu.present: "true"
      annotations:
        capacity.decision: on-prem
    spec:
      taints:
        - key: nvidia.com/gpu
          value: present
          effect: NoSchedule
    ```

=== "Bulut"

    ```yaml
    pool:
      role: training
      providerCatalog: read-at-decision
      interruptible: false
      dataResidency: match-dataset
      tariff: external
    ```


!!! warning "Sık yapılan hata"

- Üç aylık deneme için uzun taahhüt açmak. Taahhüt, yıl boyu dolu kuyrukla aynı cümlede durur.
- Kart ailesinin adına bakıp verinin ikamet kuralını sonraya bırakmak. Veri gidemiyorsa katalog vaadi boşa düşer.

!!! tip "Bulutta yapmak"

Yönetilen havuzda leke, etiket ve kuyruk aromasını kendi kümenizle aynı adlarda tutun. Kart ailesi kodunu değişiklik kaydına, seçim gününün katalog bağlantısıyla yazın. Bağlantı bir fiyat kopyası taşımasın. Ağ kumaşının adını çok düğümlü işin tasarım belgesine ekleyin.

## Kontrol

- [ ] Talep şekli, veri ikameti ve işletme yeteneğini aynı kararda yazdım.
- [ ] Kart ailesi kodunu ve tutarı bu sayfaya gömmedim.
- [ ] Kesilebilir havuzu ara kayıt olgunluğuna bağladım.

## Daha fazlası

- [Google Cloud GPU](https://docs.cloud.google.com/compute/docs/gpus)
- [AWS Deep Learning AMI](https://docs.aws.amazon.com/dlami/latest/devguide/what-is-dlami.html)
- [FinOps](finops.md)
- [Lab](lab.md)
