---
title: "Modül 07.9 — Retraining"
description: "Takvim, drift ve performans tetiklerini maliyet kapısıyla yeniden eğitime bağlar."
tags: ["retraining", "drift", "maliyet"]
level: orta
duration: "25 dk"
---

# Modül 07.9 — Retraining

!!! abstract "Bu bölümde"

    - Her gece GPU yakan ama metriği kıpırdamayan bir takvimi okursunuz.
    - Üç tetikleyiciyi maliyet ve kalite kapısından geçirirsiniz.
    - Yeni sürümün ancak eşik geçilince alias aldığını yazarsınız.

## Neden

Churn modeli her gece 02:00'de yeniden eğitilir. GPU iki saat doludur. Son on dört champion ile challenger arasındaki AUC farkı üçüncü basamaktadır. Veri bölümü de çoğu gece aynı satır sayısındadır. Takvim, verinin değiştiğini varsayar. Fatura artar, alias yerinde durur, nöbetçi her sabah yeşil bir iş görür ve bunun öğrenme olduğunu sanır.

Cuma günü kavram kayması (concept drift: girdiler benzerken çıktı ilişkisinin değişmesi) başlar. İptal oranı kampanya yüzünden kayar. Takvim ertesi geceyi bekler. Beklemek bu sefer pahalıdır çünkü iş metriği aynı gün bozulmuştur. Tetikleyici tek başına takvim olunca hem boş geceler yanar hem gerçek kayma geç kalır. Retraining, bir maliyet kapısı ve bir kalite kapısı olan bir karardır.

## Kavram

Üç tetik meşrudur ve üçü de aynı eğitim grafına düşer. Takvim, düzenli tazelik ister; haftalık bir iş, günde bir işten daha ucuz olabilir ve birçok tabloda yeterlidir. Olay tetikleyicisi, drift alarmından veya yeni bir veri varlığından uyanır. Drift burada dağılımın eğitimdeki hâline göre kaymasıdır. Performans tetikleyicisi, iş metriği veya gecikmeli etiketle hesaplanan hata kötüleşince uyanır. Üçü de bir aday üretir. Aday, maliyet kapısına girer: son başarılı eğitimden bu yana veri gerçekten değişmiş mi, GPU kotası var mı, aynı kod ve aynı veri ile bitmiş bir çalıştırma zaten var mı.

Maliyet kapısı kapalıysa eğitim başlamaz ve bu bir hatadır denmez. Açıkssa [ML pipeline deseni](ml-pipeline.md) baştan sona yürür. Kalite kapısı geçilirse challenger alias güncellenir. Champion'a terfi ayrı bir onaydadır. Geçilmezse alias durur, eski champion serviste kalır. Böylece kötü bir gece üretimi değiştirmez. Idempotent çalıştırma, aynı veri kimliği için ikinci bir eğitim pod'u açmaz.

Retraining ile Continuous Training (CT, yeni veriyle eğitimin otomatikleşmesi) aynı grafı paylaşır. CT'nin tetik kaynağı bu sayfadaki üç olaydan biridir. İzleme modülü alarmı üretir, bu modül alarmı işe çevirir. İkisini tek cron'da eritmek, alarmın da takvimin de maliyetini gizler.

```mermaid
stateDiagram-v2
  state "İzleniyor" as izleniyor
  state "Aday" as aday
  state "Eğitim" as egitim
  state "Kayıt" as kayit
  [*] --> izleniyor
  izleniyor --> aday: "takvim, drift veya metrik"
  aday --> egitim: "maliyet kapısı açık"
  aday --> izleniyor: "maliyet kapısı kapalı"
  egitim --> kayit: "kalite geçti"
  egitim --> izleniyor: "kalite kaldı"
  kayit --> izleniyor
```

Nasıl okunur? İzleme hali üç olaydan biriyle adaya döner. Maliyet kapısı kapalıysa ok yeniden izlemeye gider ve eğitim kutusu çalışmaz. Kalite geçilince kayıt, geçilmezse yine izleme gelir.

![Aynı veri kimliğiyle ikinci eğitimin atlanması](../assets/svg/s07-3-idempotency.svg)

*Şekil. İkinci tetik aynı bölümü görürse yeni GPU işi açmaz, mevcut çalıştırmayı işaretler.*

## Uygulama

Aday sözlüğü tetik nedenini, veri kimliğini ve son eğitimin kimliğini taşır. Kimlikler aynıysa fonksiyon eğitimi reddeder. AUC eşiği ayrıdır ve ancak eğitim çalışırsa uygulanır.

```python
def egitim_adayi(aday: dict, auc: float | None) -> str:
    if aday["veri_kimligi"] == aday["son_veri_kimligi"]:
        return "atla"
    if aday["gpu_kota"] <= 0:
        return "atla"
    if auc is None:
        return "egit"
    if auc < 0.80:
        return "kayit-yok"
    return "challenger"
```

Aynı veri kimliği `atla` döner, GPU yanmaz. Kota sıfırsa yine `atla` döner. Eğitim bittikten sonra AUC 0,79 ise `kayit-yok`, 0,86 ise `challenger` döner. Champion güncellemesi bu fonksiyonda yoktur. Onay, registry modülündeki terfi kapısındadır.

!!! warning "Sık yapılan hata"

    - Her gece, veri kimliği değişmeden GPU açmak. Tetik, kimlik karşılaştırmasından sonra iş kurar. Aynı kimlik no-op'tur.
    - Drift alarmını doğrudan champion alias'ına bağlamak. Alarm aday üretir. Alias, kalite kapısı ve onay olmadan hareket etmez.

!!! tip "Bulutta yapmak"

    Yönetilen eğitim işi (SageMaker Training, Vertex Custom Job, Azure ML job) aynı kapı fonksiyonunu bir adım olarak çağırır. Spot veya düşük öncelikli kapasite maliyet kapısının parçasıdır; kesinti, idempotent işte yeniden denemeyle örtülür. Bölgeyi veri ve GPU kotasıyla birlikte seçin. Saatlik ücreti konsoldan okuyun, bu sayfa fiyat uydurmaz.

## Kontrol

- [ ] Aynı veri kimliğiyle gelen ikinci tetik yeni eğitim pod'u açmaz.
- [ ] AUC eşiği altındaki yeniden eğitim challenger alias'ını güncellemez.
- [ ] Takvim, drift ve performans tetikleri aynı grafı ve aynı kapıyı çağırır.

## Daha fazlası

- [Airflow Asset zamanlaması](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/assets.html)
- [Dagster sensörleri](https://docs.dagster.io/guides/automate/sensors)
