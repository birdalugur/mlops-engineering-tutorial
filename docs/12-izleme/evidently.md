---
title: "Modül 12.5 — Evidently ve alternatifler"
description: "Evidently raporunu kapıya bağlar ve WhyLabs, NannyML, Arize ile Fiddler seçeneklerini ayırır."
tags: [evidently, nannyml, rapor]
level: ileri
duration: 30 dk
---

# Modül 12.5 — Evidently ve alternatifler

!!! abstract "Bu bölümde"

- Raporu slayt olarak değil, çıkış kodu olan bir kapı olarak kurarsınız.
- Test paketinin referans ve canlı veri sözleşmesini yazarsınız.
- Araç seçimini hangi sorunun yanıtlandığına göre yaparsınız.

## Neden

Ekip her pazartesi Evidently raporu üretip bir klasöre koyuyordu. Raporun içinde onlarca grafik vardı. Kimse eşiği kırmızıyı bir iş kaydına bağlamamıştı. Bir özellik sözlüğü değişti. Rapor kırmızıydı ve klasörde duruyordu. Üç gün sonra iş metriği bozulunca ekip raporu aradı. Araç çalışmış, operasyon çalışmamıştı.

Evidently, veri ve tahmin kayması ile veri kalitesi için rapor ve test üreten bir kütüphanedir. Test, çıkış koduna bağlanınca kapıdır. Rapor, insanın okuduğu ayrıntıdır. WhyLabs ve whylogs profil çıkarır. NannyML, etiket gecikirken performans kestirmeye odaklanır. Arize ve Fiddler, barındırılan izleme ürünleridir. Seçim, sorunun adıyla yapılır. Ürün adı, sorunun yerine geçmez.

## Kavram

Bir Evidently koşusu iki tablo ister. Referans tablo, kilitli penceredir. Canlı tablo, son penceredir. İkisinin sütun adı ve tipi aynı sözleşmededir. Sözleşme bozulursa rapor, drift skoru değil şema hatası üretir. Test paketi, boş oran, değer aralığı ve seçilen uzaklık için eşik taşır. Eşik, drift sayfasındaki kalibrasyon notundan gelir. Kütüphane varsayılanı, ekibin eşiği diye ilan edilmez.

Raporun Grafana'ya taşınması, her grafiği elle çizmek anlamına gelmez. Testin sonucu bir metriğe yazılır. Pano o metriği ve rapor bağlantısını gösterir. Bağlantı yoksa nöbetçi sayıyı görür, nedeni göremez. Metrik, özellik başına bir sayaç veya bir ölçü olabilir. Özellik adı etiket olacaksa liste kısadır. Yüzlerce sütunu etiket yapmak, kardinaliteyi şişirir.

Alternatifler aynı kapıya oturabilir. whylogs profili, ham satırı taşımadan dağılım özeti üretir ve gizlilik için yararlıdır. NannyML, etiket gelmeden kalite kestirimi gerektiğinde devreye girer. Barındırılan ürün, ekibin depo ve kimlik modeline uyuyorsa seçilir. Uymuyorsa açık kütüphane, işin içine gömülür. Karar kaydı, veri ikametini ve kimin panoyu sahiplendiğini yazar. Fiyat bu sayfada yoktur.

Test paketi sürümü, model sürümüyle birlikte anılır. Paket değişince eşik değişmiş olabilir. Eski olay, eski paketle okunur. Bu yüzden paket kimliği raporun başlığındadır. Kimlik, bir git işareti veya içerik özetidir.

Kırmızı test, otomatik yeniden eğitim emri değildir. Kırmızı test bir inceleme kaydıdır. İnceleme, şema, veri drift'i ve concept drift hipotezini sırayla eleler. Eylem sayfası, kaydın hangi sonuçta eğitime gideceğini yazar.

```mermaid
sequenceDiagram
  participant P as "Pencere işi"
  participant E as "Test paketi"
  participant M as "Metrik"
  participant G as "Pano"
  participant K as "İnceleme kaydı"
  P->>E: referans ve canlı tablo
  E->>M: geçti veya kaldı
  E->>G: rapor bağlantısı
  M->>K: kırmızı test
```

Nasıl okunur? Pencere işi iki tabloyu teste verir. Test, metrik ve rapor bağlantısı üretir. Kırmızı metrik inceleme kaydını açar. Kayıt, eğitim emri değildir.

![Test eşiğinin okunduğu PSI bantları](../assets/svg/s12-3-psi.svg)

*Şekil. Bant, kütüphane varsayılanı olarak değil kalibre edilmiş bir başlangıç olarak durur.*

## Uygulama

Yerel fonksiyon, boş oran eşiğini uygulayan küçük bir kapıdır. Evidently çağrısı aynı sözleşmeyle bu kapının arkasına eklenir. İçe aktarma yolu, kurulu sürüme göre değişir. Sürüm pinlerini kursun sürüm tablosundan alın. Kubernetes işi raporu bir dosyaya yazar. Bulut kaydı, ürün seçimini soru cümlesiyle tutar.

=== "Yerel"

    ```python
    def bos_oran(sutun: list, esik: float) -> bool:
        if not sutun:
            return False
        oran = sum(v is None or v == "" for v in sutun) / len(sutun)
        return oran <= esik


    if __name__ == "__main__":
        assert bos_oran([1, None, 3, 4], 0.3) is True
        assert bos_oran([None, None, 1], 0.3) is False
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: CronJob
    metadata:
      name: evidently-kapi
      namespace: ml-prod
    spec:
      schedule: "0 * * * *"
      jobTemplate:
        spec:
          template:
            spec:
              restartPolicy: Never
              containers:
                - name: rapor
                  image: drift-rapor:yerel
                  args: ["--cikis", "/rapor/son.html"]
    ```

=== "Bulut"

    ```yaml
    arac:
      soru: etiket_yokken_performans
      aday:
        - nannyml
      soru_drift: acik_kutuphane
      aday_drift:
        - evidently
        - whylogs
      fiyat_yok: true
    ```


!!! warning "Sık yapılan hata"

- HTML raporu üretip çıkış kodunu yok saymak. Kapı, sürecin dönüş değerindedir.
- Her sütunu metrik etiketi yapmak. Liste, işi etkileyen özelliklerle sınırlıdır.

!!! tip "Bulutta yapmak"

Yönetilen pano hizmetinde rapor dosyasının adresini alarm notuna koyun. Adres, insan okusun diye durur. Sayfalama kararı, dosyanın varlığına değil test metriğine bakar. Dosya gecikirse alarm, raporu beklemeden kaydı açar.

## Kontrol

- [ ] Referans ve canlı tablo için sütun sözleşmesi yazdım.
- [ ] Kırmızı testin inceleme kaydı açtığını, eğitimi doğrudan başlatmadığını not ettim.
- [ ] Araç seçimini bir soru cümlesine bağladım.

## Daha fazlası

- [Evidently belgesi](https://docs.evidentlyai.com/)
- [NannyML belgesi](https://nannyml.readthedocs.io/en/stable/)
- [whylogs belgesi](https://whylogs.readthedocs.io/en/latest/)
- [Drift](drift.md)
