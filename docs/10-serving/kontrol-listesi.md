---
title: "Modül 10 — Kontrol listesi"
description: "Canary geri almasını ve yük raporunun SLO ile karşılaştırmasını kanıt olarak ister."
tags: ["kontrol", "canary", "slo"]
level: ileri
duration: "15 dk"
---

# Modül 10 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Bitiş ölçütünü yük raporu ve otomatik geri alma olarak bölersiniz.
    - Yeşil pod'un SLO tuttuğu anlamına gelmediğini kontrol edersiniz.
    - Eksik maddeyi ilgili derse geri bağlarsınız.

## Neden

Demo, hazır bir InferenceService gösterir. Soru şudur: p95 SLO'nun neresindedir ve hata artınca ağırlık kendiliğinden sıfıra iner mi. Pod hazırdır, cevap ikisine de yoksa modül bitmemiştir. Yük raporu yoksa SLO bir dilektir. Geri alma elle yapıldıysa strateji canary değildir, nöbetçi prosedürüdür.

İkinci kanıt sözleşmedir. Eski istemci yeni yolda 422 alıyorsa yayın yeşil olsa da madde açıktır. Üçüncü kanıt ölçektir. GPU servisi CPU yüzdesine bakıyorsa liste kapanmaz. Bu üçü ekranda veya komut çıktısında durur.

## Kavram

Ölçüt gözlemdir. Yük ölçütü, Locust veya k6 raporundaki p95 ve hata oranının SLO cümlesiyle aynı notta durmasıdır. Canary ölçütü, hata eşiği aşılınca ağırlığın 0 olduğu bir denemenin kaydıdır. Sözleşme ölçütü, kırıcı değişikliğin eski yolu kırmadan yeni majörde açılmasıdır. Ölçek ölçütü, sinyalin işe uygun olması ve tavanın yazılı olmasıdır. KServe ölçütü, 0.21 pin'i ve kurulu runtime'dır.

Madde kapanmıyorsa yeni bir sunucu kurulmaz. Rapor yoksa [performans](performans.md), ağırlık elle ise [trafik](trafik.md), şema kırık ise [sözleşmeler](sozlesmeler.md) açılır. Lab komutları [lab](lab.md) sayfasındadır. Küme yoksa ağırlık betiği ve sözleşme betiği çekirdeği kapatır, Rollout pekiştirme kalır. KServe pin'i 0.21 değilse madde açık kalır. Release candidate etiketi, kararlı çizginin yerine yazılmaz. Batch skor maddesi de buradadır: aynı günün ikinci koşusu satır çoğaltıyorsa liste, çevrimiçi SLO yeşil olsa bile kapanmaz. İki desen iki kanıt ister.

Modül, canary'de hata artınca otomatik geri alma kanıtlandığında ve yük raporu SLO ile karşılaştırıldığında tamamlanır. Kanıt, bir cümle değil, ağırlık nesnesinin önceki ve sonraki halidir.

```mermaid
mindmap
  root(("Serving kaniti"))
    "Yuk"
      "p95 ve SLO"
    "Canary"
      "Agirlik sifir"
    "Sozlesme"
      "Eski yol ayakta"
```

Nasıl okunur? Kök, servis kanıtıdır. Yük dalı raporu, canary dalı geri almayı, sözleşme dalı eski yolu taşır. Yaprak, komutta aranacak çıktıdır.

![Kontrol listesinin yük maddesi](../assets/svg/s10-2-latency-throughput.svg)

*Şekil. p95 eğrisi SLO çizgisinin üstündeyse madde kapanmaz, replika sayısı bunu değiştirmez.*

## Uygulama

Fonksiyon rapor ve geri alma bayrağını birlikte ister. Biri eksikse modül bitmez.

```python
def modul_bitti(p95_olculdu: bool, slo_ile_karsilastirildi: bool, geri_alma: bool) -> bool:
    return bool(p95_olculdu and slo_ile_karsilastirildi and geri_alma)
```

Üçü doğruysa `True` döner. p95 ölçülüp SLO cümlesiyle yan yana konmamışsa `False` kalır. Geri alma elle yapıldıysa bayrak yanlış kalır. Bayraklar lab çıktısından ve ağırlık nesnesinden konur.

!!! warning "Sık yapılan hata"

    - Hazır pod'u SLO kanıtı saymak. Kanıt, yük raporundaki p95 sayısıdır.
    - Elle sıfırlanan yüzdeyi otomatik geri alma saymak. Olay, analiz nesnesinin ağırlığı kendisinin düşürdüğünü gösterir.

!!! tip "Bulutta yapmak"

    Yönetilen uç noktada aynı iki kanıt aranır: yük raporu ve trafik yüzdesinin eşiğe bağlı geri alınması. Konsolun yeşil sağlık rozeti ikisinin yerine geçmez. Liste, lab betikleriyle bulut hesabı olmadan da çekirdeğini kapatır.

## Kontrol

- [ ] Yük raporu p95 ve hata oranını SLO ile karşılaştırır.
- [ ] Hata eşiği aşılınca canary ağırlığı kendiliğinden 0 olur.
- [ ] Kırıcı API değişikliği eski istemciyi 422'ye düşürmez.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/10-serving)
- [Argo Rollouts](https://argo-rollouts.readthedocs.io/)
