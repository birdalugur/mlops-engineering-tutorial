---
title: "Modül 13.4 — Adalet"
description: "Fairlearn ile demografik eşitliği ölçer, ölçüm sınırını ve etik çerçevesini görürsünüz."
tags: [adalet, fairlearn, olcum]
level: ileri
duration: 25 dk
---

# Modül 13.4 — Adalet

!!! abstract "Bu bölümde"

- Demografik eşitliği seçim oranı farkı olarak hesaplarsınız.
- Fairlearn çerçeve raporunun grup satırını okursunuz.
- Ölçümün sınırını ve etik çerçeveyi yazılı tutarsınız.

## Neden

Öncelik modeli tüm kümede yüksek doğruluk gösterir. Gece ve gündüz gruplarında olumlu banda çıkma oranı belirgin ayrılır. Ortalama doğruluk bu ayrımı tek satırda gizler. Operasyon, gece taleplerini daha seyrek hızlandırır. Ekip bunu bir süre şans sanır. Grup raporu yazılınca fark düzenli durur. Adalet ölçümü, ortalamanın yanında grup seçim oranını da kapıya koyar.

Fairlearn, grup metriklerini ve kısıtlı modelleri ölçen açık bir kütüphanedir. Demografik eşitlik, olumlu karar oranının gruplar arasında yakın olmasıdır. Kütüphane bu farkı seçim oranlarının uç değerleri arasındaki açıklık olarak verir. Bu ölçüm sayfası hukuki tavsiye değildir. Yasa tarihi, madde numarası ve sertifika kodu vermez. Ölçüm, ekibin tanımladığı özellik üzerinde bir sayının nasıl okunacağını gösterir.

## Kavram

Seçim oranı, bir grupta olumlu banda düşen tahminlerin payıdır. Demografik eşitlik, bu payların gruplar arasında yakın durmasını sorar. Fairlearn içindeki demographic parity difference, grup seçim oranlarının en büyüğü ile en küçüğü arasındaki farktır. MetricFrame aynı oranı grup satırı olarak yazar. Sentetik grup adları bu sayfada kasıtlıdır. Gerçek bir nüfus hakkında sonuç ilan etmez. Hassas özelliği ekip, veri koruma kurallarının izin verdiği alanla sınırlar.

Ölçümün sınırı açıktır. Küçük grupta oran gürültülüdür. Ekip, kapıdan önce asgari grup büyüklüğünü yazar. Aralık olmadan tek fark, ipucudur. Etiketlerin kendisi yanlı toplanmışsa oran, o yanlılığı sürdürür. Grup tanımı değişince sayı değişir. Demografik eşitlik olumlu karar oranına bakar. Eşitlenmiş oranlar, hata oranını etikete koşullar. İkisi ayrı sorudur. Tek sayı, incelemenin girdisi olarak kalır.

Operasyon dilimi ile hassas özellik aynı tabloya konabilir ve ayrı soru taşır. Kanal dilimi ürün kalitesini izler. Hassas özellik, ekibin ölçmeye yetkili olduğu grup ayrımını izler. İkisini aynı eşikle susturmak, iki sorudan birini görünmez kılar. Rapor her satırda örneklem büyüklüğünü de yazar. Büyüklük yoksa fark okunmaz.

Ekip, hangi büyüklükte farkın inceleme açacağını önceden yazar. İnceleme, etiket toplama biçimini, özellik listesini ve ürün kuralını birlikte okur. Sayı incelemenin girdisidir. İncelemenin kendisi bir cümledir ve sahibi vardır.

Modeli bir kısıtla yeniden uydurmak ayrı bir karardır. Kısıt, bir oranı yakınlaştırırken başka bir hata oranını açabilir. Fairlearn bu ödünleşimi göstermek için vardır. Bu sayfa kısıtlı eğitim reçetesi vermez. Önce ölçümü doğru okumayı ister. Ölçüm okunmadan kısıt, rastgele bir düğmedir.

```mermaid
mindmap
  root((Adalet ölçümü))
    Seçim oranı
      Demografik eşitlik
      Grup farkı
    Sınır
      Küçük grup
      Etiket yanlılığı
    Etik
      Ölçüm çerçevesi
      İnceleme sahibi
```

Nasıl okunur? Kök, ölçümü üç dala ayırır. Seçim oranı sayıyı, sınır o sayının zayıf kaldığı yeri, etik ise incelemenin sahibini tutar.

![Grup satırlarını andıran dilim tablosu](../assets/svg/s13-1-heatmap.svg)

*Şekil. Sentetik tablo, ortalama artarken bir satırın gerileyebileceğini gösterir. Adalet raporu da satır satır okunur.*

## Uygulama

Yerel betik, sentetik iki grup üzerinde Fairlearn seçim oranını ve demografik eşitlik farkını basar. Grup adları sentetiktir. Kubernetes işi raporu test ad alanında üretir. Bulut kaydı asgari grup büyüklüğünü ve inceleme sahibini taşır.

=== "Yerel"

    ```python
    import numpy as np
    from fairlearn.metrics import (
        MetricFrame,
        demographic_parity_difference,
        selection_rate,
    )

    y_true = np.array([1, 0, 1, 1, 0, 0, 1, 0])
    y_pred = np.array([1, 1, 1, 0, 0, 0, 1, 0])
    grup = np.array(["gece", "gece", "gece", "gece", "gunduz", "gunduz", "gunduz", "gunduz"])

    cerceve = MetricFrame(
        metrics=selection_rate,
        y_true=y_true,
        y_pred=y_pred,
        sensitive_features=grup,
    )
    fark = demographic_parity_difference(y_true, y_pred, sensitive_features=grup)
    print(cerceve.by_group.to_dict())
    print(float(fark))
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: adalet-raporu
      namespace: ml-test
    spec:
      backoffLimit: 0
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: fairlearn
              image: skor-test:yerel
              command: ["python", "adalet_raporu.py"]
    ```

=== "Bulut"

    ```yaml
    adalet:
      metrik: demografik_esitlik_farki
      asgari_grup: ekip_yazisi
      inceleme_sahibi: model_sahibi
      hukuki_sonuc: yok
    ```


!!! warning "Sık yapılan hata"

- Tüm küme doğruluğunu adalet ilanı saymak. Seçim oranı grup satırında ayrıca durur.
- Küçük gruptaki tek farkı kapı diye kurmak. Ekip önce asgari büyüklüğü ve aralığı yazar.

!!! tip "Bulutta yapmak"

Raporu yönetilen bir iş çıktısı olarak saklayın. Ham hassas özelliği günlük etiketine koymayın. Özelliğin adı ve grup büyüklüğü yeter. Eşik değişikliği depodaki inceleme notuyla gelsin. Konsoldan kaydırılan fark, sonraki hafta gerekçesiz kalır.

## Kontrol

- [ ] Sentetik gruplarda seçim oranını ve farkı ürettim.
- [ ] Asgari grup büyüklüğünü kapıdan önce yazdım.
- [ ] Sayfanın hukuki tavsiye olmadığını ekip notuna ekledim.

## Daha fazlası

- [Fairlearn kullanıcı kılavuzu](https://fairlearn.org/main/user_guide/)
- [Fairlearn adalet metrikleri](https://fairlearn.org/main/user_guide/assessment/common_fairness_metrics.html)
- [Dayanıklılık](dayaniklilik.md)
- [Model testleri](model-testleri.md)
