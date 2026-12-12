---
title: "Modül 10 — Lab"
description: "Aynı modeli FastAPI, BentoML ve KServe ile açar, yükler ve canary geri almasını dener."
tags: ["lab", "kserve", "locust", "canary"]
level: ileri
duration: "50 dk"
---

# Modül 10 — Lab

!!! abstract "Bu bölümde"

    - Üç servis yolunun aynı skor sözleşmesini taşıdığını adlandırırsınız.
    - Yük raporunu SLO ile karşılaştırırsınız.
    - Hata artınca canary ağırlığının 0 olduğunu görürsünüz.

## Neden

Lab tek bir skoru üç kapıda gösterir. FastAPI sözleşmeyi doğrular. BentoML aynı fonksiyonu paketler. KServe 0.21, küme varsa InferenceService olarak açar. Locust veya eşdeğer bir döngü p95 üretir. Argo Rollouts varsa yüzde 10 canary açılır ve hata eşiği aşılınca ağırlık 0'a iner. Küme yoksa ağırlık fonksiyonu yerelde aynı kararı verir. Bulut uç noktası labın parçası değildir.

Amaç, üç aracın üç farklı skor üretmemesidir. Sözleşme `yas` ve `bakiye` alanıdır. Biri alanı sessizce 0 sayarsa lab kapanmaz. İkinci amaç, SLO cümlesinin rapordaki p95 ile yan yana durmasıdır. Üçüncü amaç, hata 0,02 iken canary yüzdesinin 0 olmasıdır.

## Kavram

Komutlar repo kökünden çalışır. Dizin `labs/10-serving` altındadır. Önce derleme, sonra sözleşme betiği, sonra ağırlık betiği çalışır. KServe ve Locust, kind veya yerel Docker varsa pekiştirmedir. İkisi yoksa ilk üç gözlem bitiş ölçütünü karşılar. KServe YAML'i 0.21 alan adını kullanır ve `runtime` boş bırakılmaz.

Beklenen gözlem: derleme sıfırdır. Negatif yaş reddedilir. Ağırlık fonksiyonu yüksek hatada canary 0 döndürür. Locust çalıştıysa rapordaki p95, betikteki SLO sayısıyla aynı dosyada yazılıdır. p95 SLO'nun üstündeyse canary artırılmaz. Kind'da Rollout varsa `kubectl` ağırlığın 0 olduğunu gösterir. Elle yüzde bırakmak labın reddettiği yoldur.

İmaj özü `latest` değildir. Model URI'si bir sürüm numarası taşır. Üç kapı da aynı URI'yi veya aynı yerel dosyayı okur. Biri farklı dosya okursa skorlar ayrılır ve lab başarısızdır.

```mermaid
flowchart LR
  A["Sözleşme"] --> B["FastAPI"]
  A --> C["Bento"]
  A --> D["KServe"]
  D --> E["Canary ağırlığı"]
```

Nasıl okunur? Sözleşme üç kapağın ortak girdisidir. KServe'den canary ağırlığına giden ok, hata yüksekse 0'a döner. Sözleşmeyi atlayan bir kapı yoktur.

![Labın canary panelinde aradığı geri alma](../assets/svg/s10-1-deploy-stratejileri.svg)

*Şekil. Yüzde onluk dilim hata üretirse trafik champion paneline döner.*

## Uygulama

Gözlem: negatif yaş reddedilir, hata 0,02 iken canary 0 olur. Ağaç: [labs/10-serving](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/10-serving).

```python
def agirlik(hata: float) -> int:
    if hata > 0.01:
        return 0
    return 10


def _demo() -> None:
    assert agirlik(0.02) == 0
    assert agirlik(0.0) == 10
    print("geri")
    print("canary")


if __name__ == "__main__":
    _demo()
```

Repo kökünden:

```bash
python3 -m compileall -q labs/10-serving
python3 labs/10-serving/kapi.py
```

Beklenen gözlem: derleme sıfırla biter. Betik `geri` ve `canary` basar. `geri`, hata 0,02'de ağırlığın 0 olduğunu gösterir. Kind ve KServe 0.21 kuruluysa InferenceService hazırdır ve Rollout ağırlığı aynı kararı uygular. Kurulu değilse ilk iki komut labı kapatır.

!!! warning "Sık yapılan hata"

    - Üç kapıda üç farklı girdi alanı kullanmak. Sözleşme tektir. Biri 0 doldurursa lab kapanmaz.
    - Küme yok diye sözleşme testini de atlamak. Sözleşme ve ağırlık fonksiyonu kümesiz kapanır.

!!! tip "Bulutta yapmak"

    Lab bulut uç noktası açmaz. Yönetilen bir uç noktada aynı ağırlık kuralını denemek isterseniz stage alias'ını kullanın, champion trafiğini test yüküne açmayın. Kimlik kısa ömürlüdür.

## Kontrol

- [ ] Negatif veya eksik alan üç kapıda da skor üretmeden reddedilir.
- [ ] Hata 0,02 iken canary ağırlığı 0'dır.
- [ ] KServe kullanıldıysa sürüm 0.21 çizgisindedir ve runtime tanımsız değildir.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/10-serving)
- [KServe 0.21 kurulumu](https://kserve.github.io/website/docs/install/kserve-install)
