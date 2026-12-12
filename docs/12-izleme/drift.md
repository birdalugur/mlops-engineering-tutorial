---
title: "Modül 12.4 — Drift"
description: "Veri, kavram, etiket ve tahmin kaymasını PSI, KS ve uzaklık ölçüleriyle ayırır."
tags: [drift, psi, ks]
level: ileri
duration: 35 dk
---

# Modül 12.4 — Drift

!!! abstract "Bu bölümde"

- Dört drift türünü aynı histogramda birleştirmeden okursunuz.
- PSI, KS, Jensen-Shannon ve Wasserstein ölçülerinin ne sorduğunu görürsünüz.
- Eşiği alarm yorgunluğuyla birlikte kalibre edersiniz.

## Neden

Kampanya haftasında başvuranların gelir histogramı sağa kaydı. PSI (nüfus kararlılık endeksi, iki binin paylarını karşılaştıran bir skordur) gelir özelliğinde şeklin başlangıç bandının üstüne çıktı. Ekip modeli aynı gün yeniden eğitti. Ertesi hafta etiketler geldi ve gecikme oranı, kaymadan önceki ilişkiyle hâlâ açıklanıyordu. Girdi değişmiş, girdi ile etiket arasındaki ilişki durmuştu. Yeniden eğitim, henüz gelmemiş etiketin yerine kampanyanın gürültüsünü öğrendi.

Bu sahne, ölçüyü aksiyondan ayırmanın nedenini gösterir. Veri drift'i girdinin dağılımıdır. Concept drift, ilişkinin değişmesidir ve etiket ister. Tahmin drift'i, çıktı skorunun kaymasıdır ve sessiz hatanın adayıdır. Etiket drift'i, gelen etiketlerin taban oranının değişmesidir. Dört soru dört kapıdır. Histogram, birinci sorunun resmidir. Şekildeki kayma, concept drift kanıtı olarak yazılmaz.

## Kavram

PSI, referans ve canlı pencereyi aynı binlere böler ve payların farkını ağırlıklar. Bin sayısı ve bin sınırları skoru değiştirir. Sınırlar referans pencerede sabitlenir, canlı pencerede yeniden icat edilmez. Şekildeki başlangıç bantları öğreticidir. On binde birin altı izleme, orta bant inceleme, üst bant runbook diye okunur. Bant, alarm yorgunluğuyla kalibre edilir. Kalibrasyon notu, hangi özelliğin doğal olarak oynadığını yazar.

KS (Kolmogorov-Smirnov, iki dağılımın birikimli fonksiyonları arasındaki en büyük uzaklık) bin seçimine daha az bağlıdır ve tek bir özellik için sıra farkını okur. Jensen-Shannon, iki dağılımın ortalamasına göre simetrik bir uzaklıktır ve kategori paylarında okunaklıdır. Wasserstein, kütleyi bir yerden bir yere taşımanın maliyetini sorar ve sıralı sayısal kaymada anlamlıdır. Dört ölçü aynı eşiği paylaşmaz. Pano, ölçü adını eksen başlığına yazar.

Concept drift için etiket penceresi şarttır. Etiket gecikmesi uzunsa, girdi kayması bir hipotez olarak kalır ve performans tahmini ayrı sayfadadır. Tahmin drift'i, skor histogramının kaymasıdır. Skor kayıp girdi duruyorsa model veya özellik kodu değişmiştir. Etiket taban oranı kayıp girdi duruyorsa dünyanın sonucu değişmiştir. Her cümle, hangi pencerenin karşılaştırıldığını söyler. Pencere yazılmazsa skor, iki ekipte iki anlama gelir.

Referans pencere, eğitim kümesinin tamamı olmak zorunda değildir. Mevsimlik bir işte geçen yılın aynı ayı daha adil bir referanstır. Pencere seçimi model kartına yazılır. Canlı pencere, alarmın baktığı süredir. Çok kısa pencere gürültü üretir. Çok uzun pencere kaymayı geç haber verir. İkisi de kayıtlıdır.

Çok özellikli bir modelde her sütun ayrı skor üretir. Hepsini aynı eşikle sayfalamak, yorgunluk üretir. Önce işi etkileyen az sayıda özellik izlenir. Diğerleri haftalık rapordadır. Sayfa ile rapor ayrı kanallardır.

```mermaid
flowchart TD
  A["Canlı pencere"] --> B["Şema kapısı"]
  B --> C["Veri drift"]
  B --> D["Tahmin drift"]
  E["Etiket penceresi"] --> F["Concept drift"]
  E --> G["Etiket drift"]
  C --> H["Kalibre eşik"]
  D --> H
  F --> H
  G --> H
  H --> I["İnceleme veya runbook"]
```

Nasıl okunur? Canlı pencere şema kapısından geçer, veri ve tahmin kayması oradan okunur. Concept ve etiket kayması etiket penceresini bekler. Eşik, dört skoru aynı eylem kutusuna bağlamadan önce kalibre edilir.

![Referans ile canlı pencerenin histogramı](../assets/svg/s12-1-drift-histogram.svg)

*Şekil. Kayma bir belirtidir. İlişkinin değiştiği ayrıca etiket penceresinde aranır.*

![PSI için başlangıç bantları](../assets/svg/s12-3-psi.svg)

*Şekil. Bantlar başlangıç değeridir ve alarm yorgunluğuyla kalibre edilir.*

## Uygulama

Yerel fonksiyon, iki pay vektöründen basit bir PSI toplamı üretir. Bin sınırları çağıranın işidir. Üretimde aynı hesap, sabit referans sınırlarıyla koşar. Kubernetes işi raporu bir nesneye yazar. Bulut kaydı, hangi ölçünün sayfa açtığını sabitler. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    import math


    def psi(referans: list[float], canli: list[float]) -> float:
        toplam = 0.0
        for p, q in zip(referans, canli):
            p = min(max(p, 1e-6), 1.0)
            q = min(max(q, 1e-6), 1.0)
            toplam += (q - p) * math.log(q / p)
        return toplam


    if __name__ == "__main__":
        assert psi([0.5, 0.5], [0.5, 0.5]) < 1e-9
        assert psi([0.8, 0.2], [0.2, 0.8]) > 0.5
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: CronJob
    metadata:
      name: drift-pencere
      namespace: ml-prod
    spec:
      schedule: "15 * * * *"
      jobTemplate:
        spec:
          template:
            spec:
              restartPolicy: Never
              containers:
                - name: olc
                  image: drift-olc:yerel
                  args: ["--referans", "egitim-penceresi", "--canli", "1s"]
    ```

=== "Bulut"

    ```yaml
    drift:
      referans: mevsimlik_ay
      canli: 1s
      olculer:
        - psi
        - ks
      sayfa: is_kritik_ozellik
      rapor: haftalik
    ```


!!! warning "Sık yapılan hata"

- Canlı pencerede bin sınırlarını yeniden hesaplamak. PSI, referansta kilitlenen sınırla okunur.
- Girdi kayması görülür görülmez etiketsiz yeniden eğitim başlatmak. İlişki henüz ölçülmemiştir.

!!! tip "Bulutta yapmak"

Yönetilen not defteri veya iş hizmetinde referans pencerenin kimliğini raporun içine yazın. Kimliksiz bir PSI, iki hafta sonra hangi dünyayla kıyaslandığını unutur. Eşik değişikliği, pano ekran görüntüsüyle değil depodaki kural dosyasıyla yapılır.

## Kontrol

- [ ] Dört drift türü için hangi pencerenin gerektiğini yazdım.
- [ ] PSI bin sınırını referansta kilitledim.
- [ ] Sayfa açan özellik listesini haftalık rapor listesinden ayırdım.

## Daha fazlası

- [SciPy istatistik başvurusu](https://docs.scipy.org/doc/scipy/reference/stats.html)
- [Evidently belgesi](https://docs.evidentlyai.com/)
- [Evidently ve alternatifler](evidently.md)
- [Etiket gecikmesi](etiket-gecikmesi.md)
