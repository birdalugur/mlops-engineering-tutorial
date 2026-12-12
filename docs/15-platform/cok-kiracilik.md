---
title: "Modül 15.4 — Çok kiracılık"
description: "Ad alanı, kota, ağ izolasyonu, tüketim raporu ve sanal küme ile aynı kümede ekipleri ayırır."
tags: [kiracılık, kota, izolasyon]
level: ileri
duration: 25 dk
---

# Modül 15.4 — Çok kiracılık

!!! abstract "Bu bölümde"

- Kiracıyı ad alanı, kota ve ağ politikasıyla sınırlarsınız.
- Showback ile chargeback ölçümünü fiyat yazmadan ayırırsınız.
- Sanal kümenin ne zaman ad alanından ileri gittiğini seçersiniz.

## Neden

Tek bir not defteri, paylaşılan hızlandırıcı havuzunu öğleden sonra doldurdu. Skor eğitimi kuyrukta kaldı. İki iş aynı ad alanındaydı. Kota, isteyen ile tavanı karşılaştırmıyordu. Ağ politikası da yoktu. Not defteri süreci, skor servisinin uç noktasına küme içinden serbestçe gidebiliyordu. Gürültülü komşu, hem süreyi hem sınırı bozdu.

Çok kiracılık, aynı platformda ekiplerin birbirinin kaynağını ve verisini tüketmeden çalışmasıdır. Kiracı, bir ekip veya bir ürün ortamıdır. Sınır üç parçadır. Ad alanı nesneleri gruplar. Kota tavanı sayıya bağlar. Ağ politikası hangi akışın kabul edildiğini yazar. Üçü birlikte yazılınca paylaşım adil kalır. Biri eksikse diğer ikisi güzel durur, komşu yine taşar.

## Kavram

Ad alanı, namespace, Kubernetes nesnelerinin mantıksal bölmesidir. Her kiracı kendi ad alanını alır. Kota, resource quota, o bölmenin işlemci, bellek, pod ve hızlandırıcı tavanıdır. İstek tavanı aşarsa iş bekler, komşunun podunu silmez. Limit aralığı, tek podun da makul bir pay istediğini denetler. Tavanlar platform ekibinin kaydıdır. Bu sayfa örnek sayılar gösterir, fiyat koymaz.

Ağ izolasyonu, network policy ile akışı sınırlar. Varsayılan kabul herkese açıksa kota dolsa bile veri yolu açıktır. Kiracı, kendi ad alanından gelen trafiği kabul eder. Platformun gözlem uçları ayrıca yazılır. Showback, tüketilen işlemci saatini, hızlandırıcı saatini ve depolama miktarını ekibe gösterir. Chargeback, aynı ölçümü ekibin maliyet merkezine işler. Birim fiyatsız rapor da karar verdirir. Fiyat, finans takviminin işidir.

vcluster, paylaşılan kümenin içinde ayrı bir kontrol düzlemi açan sanal kümedir. Kiracı kendi özel kaynak tanımını kuracaksa veya kendi küme API yüzeyine ihtiyaç duyuyorsa ad alanı yetmez. Sanal küme daha ağır bir sınırdır. Çoğu ekip ad alanı, kota ve ağ politikasıyla yaşar. Sanal küme, o üçü yetmeyince açılır. Her sanal kümenin de kotası ve sahibi vardır.

Tüketim raporu haftalık okunur. Rapor üç birim sayar. İşlemci saati, hızlandırıcı saati, depolama günü. Para birimi finans takviminde kalır. Ekip kendi tavanına yaklaşıyorsa kuyruk görünür. Tavan sürekli doluysa yol haritasına kapasite maddesi yazılır. Boş tavan da bir gözlemdir. Ayrılmış duran pay, başka ekibin işini geciktirir.

```mermaid
flowchart TD
  A["Kiracı"] --> B["Ad alanı"]
  B --> C["Kota"]
  B --> D["Ağ politikası"]
  B --> E["Tüketim raporu"]
  C --> F["Kuyruk"]
  D --> F
```

Nasıl okunur? Kiracı önce ad alanına iner. Kota, ağ politikası ve tüketim raporu aynı bölmeden çıkar. Kuyruk, tavan ve ağ sınırı yazıldıktan sonra adil bekleyişi gösterir.

![Kiracılığın hesaplama ve depolama katmanındaki yeri](../assets/svg/s15-1-platform-katman.svg)

*Şekil. Ad alanı ve kota hesaplama katmanında durur. Depolama katmanı kiracıya ayrı önek verir.*

## Uygulama

Yerel fonksiyon, istenen kaynağı tavanla karşılaştırır ve aşan adları döndürür. Kubernetes belgesi kota ile ağ politikasını aynı kiracıda yan yana koyar. Örnek tavanlar öğretim içindir. Bulut belgesi showback birimlerini sayar, birim fiyat yazmaz.

=== "Yerel"

    ```python
    def asilan_kaynak(
        istenen: dict[str, float], tavan: dict[str, float]
    ) -> list[str]:
        return sorted(
            ad for ad, deger in istenen.items() if ad in tavan and deger > tavan[ad]
        )
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ResourceQuota
    metadata:
      name: skor-kota
      namespace: skor-ekibi
    spec:
      hard:
        requests.cpu: "4"
        requests.memory: 8Gi
        pods: "10"
    ---
    apiVersion: networking.k8s.io/v1
    kind: NetworkPolicy
    metadata:
      name: skor-izolasyon
      namespace: skor-ekibi
    spec:
      podSelector: {}
      policyTypes:
        - Ingress
      ingress:
        - from:
            - namespaceSelector:
                matchLabels:
                  platform.ml/tenant: skor
    ```

=== "Bulut"

    ```yaml
    model: showback
    kiraci: skor-ekibi
    birimler:
      - cpu_saat
      - gpu_saat
      - depolama_gb_gun
    rapor: risk-ekibi
    fiyat_yok: true
    ```


!!! warning "Sık yapılan hata"

- Bütün ekipleri tek ad alanında bırakıp kotayı küme geneline yazmak. Gürültülü komşu ayırt edilemez.
- Showback raporuna birim fiyat uydurup faturayı bu belgeden kesmek. Fiyat güncel satıcı sayfasında durur.

!!! tip "Bulutta yapmak"

Yönetilen hesapta proje veya ad alanı etiketini yereldeki kiracı adıyla eşleyin. Hızlandırıcı kotasını işlemci kotasından ayrı yazın. Ağ politikasını gözlem uçlarını kesecek şekilde genişletmeyin. Kimliği etiket yapan yüksek kardinaliteli alan açmayın.

## Kontrol

- [ ] Her kiracı için ad alanı, kota tavanı ve ağ politikası yazdım.
- [ ] Showback birimlerini saydım, birim fiyat eklemedim.
- [ ] Sanal kümeyi, ad alanı yetmeyen ihtiyaç için ayrı bir karar olarak not ettim.

## Daha fazlası

- [Kubernetes kota belgesi](https://kubernetes.io/docs/concepts/policy/resource-quotas/)
- [Kubernetes ağ politikası](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [vcluster tanıtımı](https://www.vcluster.com/docs/vcluster/introduction)
- [Geliştirme ortamları](notebook.md)
