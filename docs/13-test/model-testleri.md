---
title: "Modül 13.3 — Model testleri"
description: "Değişmezlik, yön beklentisi, dilim ölçümü ve regresyonla model davranışını kilitlersiniz."
tags: [model, dilim, regresyon]
level: ileri
duration: 25 dk
---

# Modül 13.3 — Model testleri

!!! abstract "Bu bölümde"

- CheckList düzeninde değişmezlik ve yön beklentisini yazarsınız.
- Dilim ölçümünün ortalamadan ayrı okunduğunu görürsünüz.
- Altın çiftlerle regresyonu sürekli entegrasyona bağlarsınız.

## Neden

Aday model, fatura cümlesini yüksek banda koyar. Aynı cümlenin sonuna nezaket kapanışı eklenince orta banda düşer. El denemesinde kimse kapanış eklemez. Üretimde temsilciler cümleyi uzatır. Öncelik bir günden diğerine değişir. Müşteri aynı olayı iki kez yazar. Davranış testi, ilgisiz bir eklemenin sınıfı oynatmamasını baştan kilitler.

İkinci kaçış dilimdedir. Tüm küme skoru artar, kısa metin düşer. CheckList (davranış testlerini asgari işlev, değişmezlik ve yön beklentisi olarak yazan düzen) bu iki kaçışı aynı dosyada toplar. Regresyon testi, bir kez doğru kabul edilen çifti sonraki her değişiklikte yeniden koşar. Sürekli entegrasyon (CI, bu dosyayı her birleştirme isteğinde otomatik çalıştıran kapı) kırmızıysa aday ilerlemez.

## Kavram

Asgari işlev testi, sistemin küçük ve açık bir örneği doğru sınıfa koymasını ister. Fatura cümlesi yüksek, düz rapor cümlesi orta banttır. Bu çiftler ürün sözleşmesidir. Değişmezlik (invariance, ilgisiz bir değişiklikten sonra tahminin aynı kalması) nezaket kapanışını, fazla boşluğu ve eşdeğer bir selamı dener. Tahmin aynı sınıfta kalır. Yön beklentisi (directional expectation, girdi bilinçli ağırlaşınca skorun beklenen yöne gitmesi) sakin bir cümle ile kesinti bildiren cümleyi kıyaslar. Ağır cümlenin bandı daha düşük olamaz.

Dilim (slice, alt grup üzerinde ayrı ölçüm) tüm kümenin yanında durur. Kanal, metin uzunluğu ve vardiya ayrı satırdır. Adayın tüm kümede artıp bir satırda gerilemesi kapıyı düşürür. Pay, ekibin yazdığı toleranstır. Tolerans sonsuzsa dilim testi süs olarak kalır. Rapor, düşen dilimin adını yazar. Ortalama tek satır olarak raporda durur ve kararı tek başına vermez.

Regresyon kümesi altın çiftlerden oluşur. Çift bir kez gözden geçirilir ve sürümü kilitlenir. Yeni model aynı çiftte başka sınıf üretirse iş kırmızı olur. Küme büyüdükçe her çift bir gerekçe taşır. Gerekçesiz çift, bir süre sonra kimsenin savunamadığı bir kilit olur. Testler saldırı üretmez. Anlamı belli, ürün dilinde yazılmış örneklerdir.

Eğitim metriği bir sayıdır. Davranış testi bir cümle ve bir sınıftır. İkisi birlikte okunur. Sayı artıp cümle bozuluyorsa kapı kırmızıdır. Cümleler yeşil kalıp sayı düşünce de ekip nedeni ayrıca yazar. İki sinyal farklı soru sorar.

Örnekleri ürün sahibiyle birlikte seçin. Mühendis tek başına nezaket cümlesi üretir, vardiyanın gerçek kalıbını kaçırabilir. Kısa metin, telefon notu ve gece kaydı ürün dilinden gelsin. Test dosyası o örnekleri düz metin olarak saklar. Gizli bir üretim kuralı testin içine gömülmez.

```mermaid
flowchart TD
  A["Aday model"] --> B["Değişmezlik"]
  B --> C["Yön beklentisi"]
  C --> D["Dilim ölçümü"]
  D --> E["Altın regresyon"]
  E --> F["Kalite kapısı"]
```

Nasıl okunur? Aday yukarıdan aşağı dört davranış kapısından geçer. Bir kapı kırmızıysa kalite kararı ilerlemez.

![Şampiyon ve adayın dilim ısı haritası](../assets/svg/s13-1-heatmap.svg)

*Şekil. Sentetik tabloda kısa metin satırı adayda geriler. Kapı bu satırın adını yazar.*

## Uygulama

Yerel testler, depodaki öncelik kurallarının davranışını kilitler. Fatura yüksek, rapor orta, kesinti daha ağır banttır. Nezaket kapanışı sınıfı değiştirmez. Kod saldırı örneği üretmez. Kubernetes işi aynı dosyayı koşar. Bulut kaydı dilim payını ekibin toleransı olarak taşır.

=== "Yerel"

    ```python
    SIRA = {"medium": 0, "high": 1, "urgent": 2}


    def oncelik(metin: str) -> str:
        m = metin.casefold()
        if "kesildi" in m or "500" in m:
            return "urgent"
        if "fatura" in m or "ödeme" in m:
            return "high"
        return "medium"


    def test_degismezlik() -> None:
        assert oncelik("Fatura gecikti") == oncelik("Fatura gecikti. İyi günler.")


    def test_yon_beklentisi() -> None:
        sakin = oncelik("Bilgi rica ediyorum")
        agir = oncelik("Hizmet kesildi")
        assert SIRA[agir] > SIRA[sakin]


    def test_altin() -> None:
        assert oncelik("Fatura iki kez çekildi") == "high"
        assert oncelik("Rapor tarihi yanlış") == "medium"
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: davranis-testi
      namespace: ml-test
    spec:
      backoffLimit: 0
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: pytest
              image: skor-test:yerel
              command: ["python", "-m", "pytest", "-q", "labs/13-test"]
    ```

=== "Bulut"

    ```yaml
    model_kapisi:
      testler: [degismezlik, yon, dilim, altin]
      dilim_payi: ekip_toleransi
      dusen_dilim: is_kirmizi
      saldiri_kodu: yok
    ```


!!! warning "Sık yapılan hata"

- Yalnızca tüm küme skorunu artırmak ve kısa metin satırını rapordan çıkarmak. Düşen dilim kapıyı kırmızı bırakır.
- Nezaket veya boşluk gibi ilgisiz eklemeyi test etmemek. Üretim metni laboratuvar cümlesinden uzundur.

!!! tip "Bulutta yapmak"

Davranış dosyasını yönetilen derlemede her birleştirme isteğinde koşun. Dilim tablosunu aynı işin çıktısı olarak saklayın. Eşiği panelden elle kaydırıp depodaki toleranstan ayırmayın. Düşen dilimin adı, işin günlüğünde düz metin olarak görünsün.

## Kontrol

- [ ] Bir değişmezlik örneği ve bir yön beklentisi örneği yazdım.
- [ ] Kısa metin diliminin düşmesinin kapıyı kırmızı yaptığını gösterdim.
- [ ] Altın çiftler bir dosyada kilitli ve her işte yeniden koşuyor.

## Daha fazlası

- [CheckList bildirisi](https://aclanthology.org/2020.acl-main.442/)
- [scikit-learn model değerlendirme](https://scikit-learn.org/stable/modules/model_evaluation.html)
- [pytest assert](https://docs.pytest.org/en/stable/how-to/assert.html)
- [Adalet](adalet.md)
