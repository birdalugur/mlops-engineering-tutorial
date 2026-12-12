---
title: "Modül 10.6 — Deployment stratejileri"
description: "Rolling, blue-green, canary, shadow ve A/B yayınını metrik eşiğine bağlar."
tags: ["canary", "shadow", "blue-green"]
level: ileri
duration: "25 dk"
---

# Modül 10.6 — Deployment stratejileri

!!! abstract "Bu bölümde"

    - Yüzde yüz rolling'in bozuk sürümü herkese açtığını görürsünüz.
    - Canary, shadow ve A/B'nin hangi soruyu sorduğunu ayırırsınız.
    - Hata artınca ağırlığın geri alındığı durum makinesini yazarsınız.

## Neden

Yeni öz rolling ile bütün pod'lara yayılır. Hata oranı yüzde ikiye çıkar, SLO yüzde birin altını ister. Yaygınlık bitmiştir, geri almak yeni bir rolling'dir ve o da dakikalar sürer. Bu sırada her istek bozuk sürüme gider. Canary olsaydı trafik yüzde onluk dilimde kalır, eşik bozulunca ağırlık sıfıra iner, champion pod'ları yerinde dururdu.

Shadow (ayna trafik) ise cevabı istemciye vermez. Yeni sürüm aynı isteği görür, skoru loglar, kullanıcı champion cevabını alır. Shadow kaliteyi ölçer, gecikme bütçesini kullanıcıya yüklemez. A/B, iki sürümün iş metriğini karşılaştırmak içindir ve yüzdeyi istatistik yeterince dolana kadar tutar. Üçü de rolling'in yerine rastgele seçilmez.

## Kavram

Rolling, pod'ları sırayla değiştirir. Geriye uyumlu ve düşük riskli yama için yeterlidir. Blue-green, iki tam ortam tutar ve trafiği bir anda ötekine keser. Geri alma bir kesmedir, kapasite iki kattır. Canary, küçük bir yüzdeyle başlar, metrik yeşilse yüzdeyi artırır, kırmızıysa sıfıra döner. Adımlar örneğin yüzde 5, 25 ve 100'dür. Sayılar SLO ve trafik hacmine göre yazılır, bu sayfa evrensel bir basamak dayatmaz.

Shadow, cevabı yutarak riski sıfırlar ve iş metriğini ölçemez çünkü kullanıcı yeni skoru görmez. Model skorunun champion'a yakınlığı ve yeni sürümün hata oranı shadow'da okunur. A/B, kullanıcıyı iki deneyime ayırır. Karar iş metriğidir, yalnızca p95 değildir. Multi-armed bandit, yüzdeyi sabit tutmak yerine ölçülen getiriyi artıran kola daha çok trafik verir. Bandit, kapısız bir canary değildir. Kötü kolun alt sınırı yine SLO'dur.

Strateji, değişikliğin türüne bakar. Sözleşme aynı ve yama küçükse rolling. Kapasite varsa ve anında geri kesme istenirse blue-green. Skor riski varsa canary veya önce shadow. İş metriği sorusu varsa A/B. Hepsinde champion pod'u silinmeden yeni öz yanına gelir. Geri alma, [rollback](../08-registry-paketleme/rollback.md) alias'ı ile aynı numaraya döner.

```mermaid
stateDiagram-v2
  state "Shadow" as shadow
  state "Yüzde 5" as canary5
  state "Yüzde 25" as canary25
  state "Tam yayın" as tam
  state "Geri alma" as geri
  [*] --> shadow
  shadow --> canary5: "skor farkı küçük"
  canary5 --> canary25: "hata ve p95 yeşil"
  canary25 --> tam: "yeşil"
  canary5 --> geri: "eşik kırıldı"
  canary25 --> geri: "eşik kırıldı"
  tam --> [*]
  geri --> [*]
```

Nasıl okunur? Shadow'dan küçük canary'ye, metrik yeşilse daha büyük dilime geçilir. Eşik kırılırsa hangi dilimde olunursa olunsun ok geri alma durumuna gider. Tam yaya, kırmızı oktan geçilmez.

![Dört yayın stratejisinin şeması](../assets/svg/s10-1-deploy-stratejileri.svg)

*Şekil. Paneller rolling, blue-green, canary ve shadow'un trafiği nasıl böldüğünü gösterir.*

## Uygulama

Fonksiyon hata ve p95 yeşilse bir sonraki yüzdeyi, değilse 0 döndürür. Yüzde listesi örnektir.

```python
def sonraki_yuzde(simdi: int, hata: float, p95_ms: float) -> int:
    if hata > 0.01 or p95_ms > 80:
        return 0
    basamak = [0, 5, 25, 100]
    yer = basamak.index(simdi) if simdi in basamak else 0
    if yer + 1 >= len(basamak):
        return 100
    return basamak[yer + 1]
```

Hata 0,02 ise fonksiyon 0 döner, trafik champion'da kalır. Hata 0,001 ve p95 40 iken şimdiki yüzde 5 ise dönüş 25 olur. 100'den sonra 100 kalır. Argo Rollouts veya Flagger bu sayıyı ağırlık olarak uygular. Elle yüzde artırmak bu fonksiyonun dışındadır.

!!! warning "Sık yapılan hata"

    - Skor riski olan modeli rolling ile yüzde yüze açmak. İlk adım shadow veya küçük canary'dir.
    - Shadow skorunu iş metriği sanmak. Kullanıcı yeni cevabı görmez. İş metriği A/B veya canary ister.

!!! tip "Bulutta yapmak"

    Bulutun uç nokta trafik yüzdesi aynı durum makinesini kurabilir. Yüzde, bulut konsolunda elle kaydırılmak yerine metrik alarmına bağlanır. İki tam ortam blue-green'in ücretidir. Ücret konsoldan okunur.

## Kontrol

- [ ] Yeni model özü önce shadow veya en fazla küçük bir canary yüzdesiyle trafik alır.
- [ ] Hata oranı eşiği aşılınca ağırlık 0'a döner ve champion pod'u ayaktadır.
- [ ] A/B deneyi, iş metriği ve yeterli örneklem yazılmadan yüzde yüz yapılmaz.

## Daha fazlası

- [Argo Rollouts](https://argo-rollouts.readthedocs.io/)
- [Flagger](https://docs.flagger.app/)
