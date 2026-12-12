---
title: "Modül 21.7 — İzleme"
description: "Klasik yolun gecikmesi, dilim F1 ve PSI alarmını tatbikatta üretmek."
tags: [capstone, izleme, drift]
level: ileri
duration: 30 dk
---

# Modül 21.7 — İzleme

!!! abstract "Bu bölümde"

    - Dört pano kutusundan klasik yola ait olanları kurarsınız.
    - PSI eşiğini alarm ve eğitim kuyruğuna bağlarsınız.
    - Tatbikatta alarmın gerçekten düştüğünü görürsünüz.

## Neden

Öncelik modeli iki hafta sessizce kaydı. Ortalama F1 yeşildi, kritik dilim düşmüştü. Pano yalnızca ortalama gösteriyordu. Dilim kutusu olsaydı nöbetçi aynı gün görürdü. Şekildeki dört kutu bu yüzden ayrıdır.

Drift alarmı da tanımsızdı. PSI eşiği aşılınca kimse eğitim işini kuyruğa koymadı. İzleme, grafiğin varlığı değil, alarmın bir işe bağlanmasıdır. M4'ten sonraki işletim bu bağdır.

## Kavram

Pano kutuları şöyledir. p95, Prometheus'tan klasik skor yolunun gecikmesidir. Sağlıklı örnek seksen milisaniyenin altıdır. F1 dilim, eval işinden gelir ve eşiğin üstüdür. PSI, Population Stability Index, canlı özelliğin eğitim dağılımına göre kaymasıdır. Evidently veya eşdeğeri bu sayıyı üretir. Sağlıklı örnek 0.1 altıdır. Token kutusu RAG yoluna aittir ve bu sayfanın klasik alarmına karışmaz.

Alarm, p95, kritik F1 ve PSI için ayrıdır. PSI alarmı eğitim kuyruğuna mesaj bırakır. Mesaj, insan onayı olmadan üretimi değiştirmez. Otomatik eğitim, aday üretir. Takma ad yine eval kapısından geçer. Böylece drift, sessiz bir üretim değişimi olmaz.

Tatbikat, sentetik bir kayma enjekte eder ve PSI alarmının düştüğünü, eğitim işinin kuyruğa girdiğini gösterir. Gerçek müşteri verisi enjekte edilmez. Tatbikat notu, saati ve ekranı yazar. Not yoksa kutu çizilmiş sayılır, bağlanmış sayılmaz.

Klasik yolun izi ile RAG izi aynı panoda yan yana durabilir, aynı eşikte birleşmez. Biri kırmızıysa diğeri yeşil kalabilir. Nöbetçi runbook'u hangi kutunun hangi geri almayı çağırdığını söyler.

Runbook, her alarm adı için tek bir ilk eylem yazar. Gecikme alarmında hazır olma ve replika sayısı, regresyon alarmında takma adın geri alınması, drift alarmında eğitim kuyruğunun dolması. Üç eylem aynı cümlede birleşirse nöbetçi yanlış kuyruğu çalıştırır. Tatbikat, eylemlerden birini seçer ve süreyi ölçer: alarmdan ilk eyleme kadar geçen dakika. Dakika, güvenilirlik ekseninin kanıt cümlesidir. Dakika yazılmadan 'izledik' demek, kutunun çizildiğini gösterir, bağlandığını göstermez. Token alarmının eylemi bu runbook'ta ayrı satırdır ve GPU eklemek diye başlamaz. Önce bütçe ve önbellek bakılır.

```mermaid
flowchart LR
  A["Canli skor"] --> B["p95"]
  A --> C["Dilim F1"]
  A --> D["PSI"]
  D --> E["Egitim kuyrugu"]
  E --> F["Aday, eval sonra"]
```

Nasıl okunur? Canlı skor üç ölçüye ayrılır. PSI, eğitim kuyruğuna gider. Kuyruk aday üretir, üretim takma adı ancak eval'den sonra değişir.

![Capstone pano özeti](../assets/svg/s21-4-dashboard.svg)

*Şekil. Dört kutu demo'da açıktır. p95 ve PSI klasik yola, token RAG yoluna aittir.*

## Uygulama

Alarm, üç eşikten birini aşınca ad döner.

```python
def alarm(p95_ms: float, f1_kritik: float, psi: float) -> str | None:
    if p95_ms >= 80:
        return "gecikme"
    if f1_kritik < 0.80:
        return "regresyon"
    if psi >= 0.1:
        return "drift"
    return None
```

Eşikler şekildeki sağlıklı örneklerle aynıdır ve tasarım belgesindeki SLO ile çelişirse belge kazanır. `drift` dönüşü eğitim kuyruğuna mesaj yazar, takma adı değiştirmez. Tatbikat bu dönüşü bir kez üretir.

!!! warning "Sık yapılan hata"

    Yalnızca ortalama F1 çizmek. Kritik dilim, ortalamanın arkasında düşer.

    PSI alarmını doğrudan üretime bağlamak. Alarm aday üretir, kapı takma adı çevirir.

!!! tip "Bulutta yapmak"

    Prometheus ve bir drift kütüphanesi yerel olarak da örnek üretir. Yönetilen izleme, aynı eşikleri taşır.

## Kontrol

- [ ] Panoda p95, dilim F1 ve PSI ayrı kutu.
- [ ] PSI eşiği aşılınca eğitim kuyruğunda mesaj var, takma ad değişmedi.
- [ ] Tatbikat notu bir alarmın saatini yazıyor.

## Daha fazlası

Prometheus ve Evidently belgeleri ölçülerin kaynağıdır.

- [Prometheus](https://prometheus.io/docs/introduction/overview/)
- [Evidently](https://docs.evidentlyai.com/)
