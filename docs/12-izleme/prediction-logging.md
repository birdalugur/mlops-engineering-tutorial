---
title: "Modül 12.11 — Tahmin kaydı"
description: "Tahmin kaydını gizlilik süzgeci, örnekleme ve etiket birleştirme düzeniyle kurar."
tags: [prediction-logging, gizlilik, ornekleme]
level: ileri
duration: 30 dk
---

# Modül 12.11 — Tahmin kaydı

!!! abstract "Bu bölümde"

- Tahmin kaydının hangi alanları taşıdığını sözleşmeyle yazarsınız.
- Ham kimlik ve ham metni süzgeçte düşürürsünüz.
- Örnekleme ile etiket birleştirmeyi aynı anahtarda tutarsınız.

## Neden

Bir skor servisi, hata ayıklansın diye isteğin tamamını günlüğe basıyordu. Satırda ulusal kimlik, ham adres ve model skoru yan yanaydı. Drift işi bu günlüğü okuyunca analiz kolaylaştı. Aynı kolaylık, kaydın gereksiz yere kişisel veri taşımasıydı. Silme talebi geldiğinde satır, üç ayrı depoya çoğalmıştı. Tahmin kaydı, bir analiz kolaylığı olarak tasarlanmış, bir veri sözleşmesi olarak tasarlanmamıştı.

Tahmin kaydı, karar anının yeniden kurulabilir özetidir. Özet, model sürümü, özellik özeti, skor, eşik ve karar taşır. Ham belge ve doğrudan kimlik taşımaz. Kayıt, drift ölçümünün, denetimin ve etiket gelince kalite hesabının ortak girdisidir. Sözleşme yazılmazsa her tüketici kendi kopyasını üretir ve kopyalar birbirinden ayrılır.

## Kavram

Alan listesi allowlist'tir. Allowlist dışında kalan alan yazılmaz. Özellikler, ham değer yerine bin, özet veya referans penceresine göre bir uzaklık olarak durabilir. Skor ve eşik, kalite hesabı için gerekir. Model sürümü ve özellik kodunun özeti, hangi dünyanın karar verdiğini söyler. İstek kimliği, trace ile birleşmek için durur ve metrik etiketi olmaz.

Örnekleme, her isteği saklamadan dağılımı okumaktır. Oran sabittir ve kayıt başlığında yazar. Hata ve uç skor her zaman saklanır. Normal istek, orana tabidir. Oran değişince eski pencereyle kıyas, oranın kendisini kayma sanabilir. Bu yüzden oran bir alandır. Etiket birleştirme, istek kimliği veya karar anahtarıyla yapılır. Anahtar, kişisel kimliğin yerine geçen ve süresi tanımlı bir eşleştirme anahtarı olabilir. Süre, gizlilik notundadır.

Süzgeç, yazmadan önce çalışır. Depoda tutulan satırı sonradan maskelemek, kopyaların maskesiz kaldığı anı silmez. Şema testi, yasak alan adlarını reddeder. Test kırmızıysa servis yeni sürümü almaz. Kayıt deposu, saklama süresi ve erişim rolü taşır. Analiz rolü, ham günlüğe değil bu sözleşmeli tabloya bakar.

Bu sayfa hukuki tavsiye değildir. Amaç sınırlaması ve silme talebi resmi metne bakılarak okunur. Burada yapılan iş, kaydın en baştan az alan taşımasıdır. Az alan, silme talebinin yüzeyini küçültür. Hukuki sonuç, resmi kaynağın işidir.

Kayıt, eğitim tablosunun kendisi değildir. Eğitim, etiket ve nokta zamanı doğruluğuyla ayrı bir hat kurar. Tahmin kaydını olduğu gibi eğitime basmak, servisin gördüğü hatayı bir sonraki modele öğretir. Hat, bir kapıdan geçer.

```mermaid
sequenceDiagram
  participant S as "Servis"
  participant F as "Süzgeç"
  participant K as "Tahmin kaydı"
  participant E as "Etiket birleştirme"
  S->>F: karar anı
  F->>K: allowlist alanlar
  E->>K: anahtar ile etiket
```

Nasıl okunur? Servis karar anını süzgece verir. Süzgeç allowlist dışını düşürür ve kayda yazar. Etiket sonra aynı anahtarla birleşir. Ham kimlik bu akışta depolanmaz.

![Tahmin kaydından okunan dağılım kayması](../assets/svg/s12-1-drift-histogram.svg)

*Şekil. Histogram, sözleşmeli kayıttan üretilir. Ham istek metni bu şeklin girdisi değildir.*

## Uygulama

Yerel fonksiyon, yasak alanları düşürür ve eksik zorunlu alanı reddeder. Kubernetes nesnesi allowlist'i tutar. Bulut kaydı, örnekleme oranını ve saklama alanını yazar. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    YASAK = {"ulusal_kimlik", "ham_adres", "ham_metin"}
    ZORUNLU = {"model", "skor", "esik", "iz"}


    def kayit(ham: dict) -> dict:
        eksik = ZORUNLU - ham.keys()
        if eksik:
            raise ValueError("zorunlu alan eksik")
        izin = ZORUNLU | {"ozet", "oran"}
        return {k: v for k, v in ham.items() if k in izin and k not in YASAK}


    if __name__ == "__main__":
        satir = kayit({"model": "skor", "skor": 0.2, "esik": 0.5, "iz": "a", "ham_metin": "gizli"})
        assert "ham_metin" not in satir
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: tahmin-sozlesme
      namespace: ml-prod
    data:
      allowlist: |
        model
        skor
        esik
        iz
        ozet
        oran
      yasak: |
        ulusal_kimlik
        ham_adres
        ham_metin
    ```

=== "Bulut"

    ```yaml
    kayit:
      ornekleme: dusuk
      her_zaman: hata_ve_uc_skor
      saklama: politikadan
      egitim_girdisi: ayri_hat
    ```


!!! warning "Sık yapılan hata"

- Hata ayıklama için ham isteği üretim kaydına basmak. Allowlist, hata ayıklama modunda da durur.
- Örnekleme oranını alan olarak yazmamak. Oran değişince dağılım kıyası bozulur.

!!! tip "Bulutta yapmak"

Yönetilen günlük hizmetinde sözleşmeli tabloyu ham akıştan ayrı bir hedefe yazın. Analiz rolüne ham akışı vermeyin. Saklama süresi, iki hedefte ayrı politika olsun. Süre sayısını resmi saklama kararından alın, bu sayfa süre uydurmaz.

## Kontrol

- [ ] Allowlist ve yasak alan listesini teste bağladım.
- [ ] Örnekleme oranını kayıt alanına koydum.
- [ ] Tahmin kaydının eğitim tablosu olmadığını hat notuna yazdım.

## Daha fazlası

- [OpenTelemetry belgesi](https://opentelemetry.io/docs/)
- [Google SRE: Monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
- [Drift](drift.md)
- [Olay yönetimi](olay.md)
