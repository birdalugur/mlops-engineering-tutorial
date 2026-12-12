---
title: "Modül 12.1 — Başarısızlık türleri"
description: "Sessiz hata, veri bozulması, drift ve geri besleme döngüsünü ayrı operasyon sinyallerine ayırır."
tags: [basarisizlik, drift, sessiz-hata]
level: ileri
duration: 30 dk
---

# Modül 12.1 — Başarısızlık türleri

!!! abstract "Bu bölümde"

- Servisin ayakta kalması ile kararın bozulmasını ayırırsınız.
- Dört başarısızlık türünün hangi katmanda göründüğünü okursunuz.
- Geri besleme döngüsünü bir sonraki eğitim penceresine bağlarsınız.

## Neden

Ödeme risk servisi gece boyunca iki yüz yanıt döndürdü. Gecikme panosu sakindi. Sabah operasyon, reddedilen işlem oranının bir günde iki katına çıktığını iş raporundan gördü. Özellik hattı, döviz kuru alanını boş bırakmış, model boş değeri eğitimde görmediği bir koda çevirmişti. Hata kodu yoktu. Karar vardı ve karar yanlıştı. Ekip önce kapasiteye baktı, çünkü panoda yalnızca kapasite duruyordu.

Sessiz hata, isteğin başarılı görünüp sonucun sözleşmeden çıkmasıdır. Veri bozulması, şema, boş oran veya birim kaymasıyla gelir. Drift, dünyanın referans pencereden uzaklaşmasıdır. Geri besleme döngüsü, modelin kendi kararının bir sonraki etiketi veya özelliği değiştirmesidir. Dört tür aynı grafikte üst üste binince müdahale yanlış katmana gider. Bu sayfa her tür için bir belirti ve bir ilk kapı yazar.

## Kavram

Sessiz hata, HTTP durumunun yeşil kaldığı bozulmadır. Belirtisi, iş kuralıyla çelişen bir tahmin oranıdır. Örnek, skorun tamamının tek bir banda yığılması veya reddin ani sıçramasıdır. İlk kapı, tahmin dağılımının referans bandıyla karşılaştırılmasıdır. Bant, model kartındaki beklenen çıktı aralığından gelir. Aralık yoksa sessiz hata, ancak müşteri şikayetiyle duyulur.

Veri bozulması, sözleşmenin kırılmasıdır. Sütun kaybolur, birim değişir, kategori sözlüğü yeni bir değer alır veya zaman damgası geleceğe kayar. Bu tür, drift testinden önce şema testiyle yakalanır. Şema geçmeden dağılım skoru okunmaz. Çünkü boş sütunun histogramı, dünyanın değiştiğini söylemez. Hattın kırıldığını söyler. Kapı, satırı eğitime ve sunuma vermeden önce sözleşmeyi koşar.

Drift, sözleşme dururken ilişkinin veya girdinin kaymasıdır. Veri drift'i girdi dağılımındadır. Concept drift, girdi ile etiket arasındaki ilişkidedir. İkisi aynı histogramda görünmez. Histogram kayması, concept drift kanıtı olarak tek başına yazılmaz. Geri besleme döngüsü ayrı bir türdür. Kredi modeli reddettiği kişiyi bir sonraki ay daha riskli bir havuza iterse, model kendi ürettiği dünyayı öğrenir. Kapı, kararın hangi özelliğe geri yazıldığını şemada işaretler.

Türler birbirine dönüşebilir. Bozuk bir birim, önce veri hatasıdır. Haftalarca düzeltilmezse eğitim penceresi o birime alışır ve sonraki düzeltme concept drift gibi görünür. Olay kaydı, ilk sapmanın tarihini taşır. Tarih yoksa ekip her seferinde modeli suçlar. Sahip, türü seçer ve runbook'un ilgili dalını açar.

Geri besleme için sorulacak cümle şudur. Bu tahmin, sonraki satırın bir sütununa yazılıyor mu? Yazılıyorsa sütunun adı, gecikmesi ve eğitimde kullanılıp kullanılmadığı kayıtlıdır. Kayıt yoksa döngü, bir quarter sonra skorun kendi kuyruğunu ısırmasıyla fark edilir. Önleme, o sütunu eğitimden çıkarmak veya karar anından önceki değeri kullanmaktır.

```mermaid
stateDiagram-v2
  [*] --> Saglikli
  Saglikli --> SessizHata: tahmin bandi
  Saglikli --> VeriBozuk: sema
  Saglikli --> Drift: dagilim
  Saglikli --> GeriBesleme: karar sutunu
  SessizHata --> Inceleme
  VeriBozuk --> Inceleme
  Drift --> Inceleme
  GeriBesleme --> Inceleme
  Inceleme --> Saglikli: kapı gecti
```

Nasıl okunur? Sağlıklı durum dört belirtiyle incelemeye ayrılır. İnceleme, ilgili kapı geçince yeniden sağlıklı duruma döner. Her ok bir türün ilk sinyalini taşır.

![Referans ve canlı pencerenin histogram kayması](../assets/svg/s12-1-drift-histogram.svg)

*Şekil. Histogram kayması bir belirti olarak okunur. Concept drift kanıtı ayrıca etiket ilişkisi ister.*

## Uygulama

Yerel fonksiyon, dört belirtiyi ayrı bayraklara böler ve ilk kapının adını döndürür. Kubernetes kaydı aynı kararı bir olay etiketi olarak taşır. Bulut kaydı, türü iş metriği panosunun açıklama alanına yazar. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    def tur(sema_ok: bool, band_ok: bool, dagilim_ok: bool, dongu: bool) -> str:
        if not sema_ok:
            return "veri_bozuk"
        if dongu:
            return "geri_besleme"
        if not band_ok:
            return "sessiz_hata"
        if not dagilim_ok:
            return "drift"
        return "saglikli"


    if __name__ == "__main__":
        assert tur(False, True, True, False) == "veri_bozuk"
        assert tur(True, True, True, True) == "geri_besleme"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: basarisizlik-kapi
      namespace: ml-prod
    data:
      kural: |
        sema once
        sonra tahmin bandi
        sonra dagilim
        karar sutunu ayri bayrak
    ```

=== "Bulut"

    ```yaml
    olay:
      servis: skor
      tur: sessiz_hata
      sahip: risk-model
      runbook: basarisizlik
    ```


!!! warning "Sık yapılan hata"

- Boş sütun histogramını drift diye etiketleyip modeli yeniden eğitmek. Önce şema kapısı onarılır.
- Modelin yazdığı kararı aynı isimle özelliğe geri verip bunu sıradan bir sütun sanmak. Döngü ayrı bayraktır.

!!! tip "Bulutta yapmak"

Yönetilen günlükte başarısızlık türünü sabit bir alan adı ile yazın. Serbest metin alanı aramayı kırar. Tür listesi bu dört adla sınırlı kalsın. Yeni bir tür eklemek, runbook ve pano sözleşmesinin değişmesidir.

## Kontrol

- [ ] Dört tür için bir belirti ve bir ilk kapı yazdım.
- [ ] Şema kırığını dağılım kaymasından önce sıraladım.
- [ ] Kararın geri yazıldığı sütunu şemada işaretledim.

## Daha fazlası

- [Google SRE: Monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
- [Prometheus genel bakış](https://prometheus.io/docs/introduction/overview/)
- [Metrik, log, trace](uc-ayak.md)
- [Drift](drift.md)
