---
title: "Modül 02.9 — Tekrarlanabilirlik"
description: "Tohum, iş parçacığı ve kilitli ortamla aynı veri üzerinde aynı metriği yeniden üretir."
tags: [seed, tekrarlanabilirlik, determinizm]
level: temel
duration: "25 dk"
---

# Modül 02.9 — Tekrarlanabilirlik

!!! abstract "Bu bölümde"

    - Aynı komutun iki çalıştırmada neden farklı F1 bastığını katman katman ayırırsınız.
    - Tohumun tek bir kütüphanede kalmasının yetmediğini ve ortam kilidinin parçası olduğunu görürsünüz.
    - İkinci çalıştırmayı bir iddia olarak kilitleyip sapmayı kapıda yakalarsınız.

## Neden

Gece işi aynı commit ve aynı veri özetiyle iki kez çalışır. F1 birinci koşuda 0,812, ikincide 0,807 gelir. Kimse modeli değiştirmediğini söyler. İnceleme, tohumun yalnız bir kütüphanede sabitlendiğini, veri çerçevesi örneklemesinin başka bir üreteç kullandığını ve iş parçacığı sayısının düğümde farklı olduğunu gösterir. Skor farkı modelden değil, yürütmedendir.

Tekrarlanabilirlik, bu kanalların hepsini aynı sözleşmeye bağlar. Tohum tek yerden okunur ve kullanılan her üretece yazılır. İş parçacığı ve sayısal çekirdek sayısı yapılandırmadadır. Ortam kilidi, sayısal kitaplığın aynı derlemesini getirir. İkinci koşu, bir iddia olarak aynı metriği basmak zorundadır.

## Kavram

Tekrarlanabilir koşu, aynı kod, aynı veri özeti, aynı yapılandırma ve aynı ortam kilidiyle aynı metriği üretir. Bu dörtlüden biri kayıt dışındaysa sapma yorumlanamaz. Metrik farkı, ancak dörtlü sabitken modele ait sayılır.

Rastgelelik birden fazla üreteçten gelir. Yorumlayıcının kendi üreteci, sayısal dizilerin üreteci ve veri çerçevesinin örneklemesi ayrı durabilir. Tohumu birine yazıp diğerini boş bırakmak, koşular arasında kayan bir örneklem bırakır. Sözleşme, kullanılan her üretecin aynı tohumdan beslenmesidir.

Sayısal çekirdek de bir üreteç gibi davranır. İş parçacığı sayısı, indirgeme sırasını değiştirir. İki düğüm farklı çekirdek sayısıyla aynı toplamı milimetrik farklı bir sırada biriktirebilir. Eğitim işi çekirdek sayısını yapılandırmadan okur ve günlüğe yazar. Böylece sapma görüldüğünde ilk karşılaştırılan alan budur.

Bazı hızlandırıcı yolları bit düzeyinde tekrar etmeyebilir. O durumda sözleşme, bit özdeşliği yerine ilan edilen bir toleranstır. Tolerans, iş değeriyle karıştırılmaz; o, yürütmenin gürültü bandıdır. Bandın dışındaki sapma hâlâ arızadır. Bandın kendisi yapılandırmada yazılır ve değişince deney olarak kayda geçer.

```mermaid
stateDiagram-v2
  [*] --> OrtamKilitli
  OrtamKilitli --> TohumYazildi: "üreteçler bağlandı"
  TohumYazildi --> IlkKosu
  IlkKosu --> IkinciKosu: "aynı veri özeti"
  IkinciKosu --> Kapali: "metrik toleransta"
  IkinciKosu --> Acik: "sapma"
```

**Nasıl okunur?** Durumlar ortam kilidinden tohumun yazılmasına, oradan iki koşuya ilerler. İkinci koşu toleransın içindeyse kapı kapanır, dışındaysa sapma açık kalır ve model karşılaştırması yapılmaz.

![Kilit dosyası infografiği](../assets/svg/s02-3-lockfile.svg)

*Şekil. Aynı metrik, kilitli ortam ve tek tohum sözleşmesi birlikte durunca beklenir.*


Tohum, [yapılandırma modelinin](kod-kalitesi.md) bir alanıdır. Veri özetinin sürümü [veri versiyonlama](../04-veri/versiyonlama.md) sayfasında bağlanır. Koşunun kaydı [deney takibi](../06-deney-takibi/index.md) modülüne yazılır. Bu sayfadaki tolerans, iş metriğinin kendisi değildir.

## Uygulama

Tek fonksiyon, kullanılan üreteçlerin hepsine aynı tohumu yazar. İkinci koşu mutlak farkı toleransla karşılaştırır.

=== "Yerel"

    ```python
    import os
    import random

    import numpy as np


    def tohumlari_yaz(tohum: int) -> None:
        os.environ["PYTHONHASHSEED"] = str(tohum)
        random.seed(tohum)
        np.random.seed(tohum)
        os.environ["OMP_NUM_THREADS"] = "1"


    def ayni_mi(bir: float, iki: float, tolerans: float = 1e-9) -> bool:
        return abs(bir - iki) <= tolerans
    ```

=== "Komut"

    ```bash
    TOHUM=42 EGITIM_VERISI=data/egitim.parquet uv run egit --cikis /tmp/kosu-a
    TOHUM=42 EGITIM_VERISI=data/egitim.parquet uv run egit --cikis /tmp/kosu-b
    python -c "import json,pathlib; a=json.loads(pathlib.Path('/tmp/kosu-a/metrik.json').read_text()); b=json.loads(pathlib.Path('/tmp/kosu-b/metrik.json').read_text()); assert abs(a['f1']-b['f1'])<=1e-9"
    ```

Komutlar repo kökünden, aynı kilit ve aynı veri özetiyle çalışır. `PYTHONHASHSEED` süreç açılmadan önce ortamda durmalıdır; süreç içinden yazmak o çalıştırmanın karma sırasını geriye dönük değiştirmez. Bu yüzden giriş noktası tohumu okur okumaz üreteçleri kurar.

!!! warning "Sık yapılan hata"

    Yalnız `numpy` tohumunu sabitleyip standart kütüphane üretecini ve örnekleme çağrısını boş bırakmak, veri çerçevesi karışınca skoru kaydırır.

    İş parçacığı sayısını makinenin çekirdek sayısına bırakmak, dizüstü ile küme arasında indirgeme sırasını değiştirir. Fark küçük görünür ve modele atfedilir.

!!! tip "Bulutta yapmak"

    Kümedeki iş tanımı tohumu ve iş parçacığı sayısını açıkça yazar. Hızlandırıcı kullanılan işte bit özdeşliği ilan edilmiyorsa tolerans aynı tanımda durur. İki koşu farklı düğüm görüntülerinde çalışıyorsa önce imaj etiketini ve kilit özetini karşılaştırın. Sapma, toleransın dışındaysa model incelemesine geçilmez.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Aynı tohum, aynı veri özeti ve aynı kilit ile iki koşu tolerans içinde aynı metriği basıyor.
- [ ] Tohum; yorumlayıcı, sayısal dizi ve örnekleme üreteçlerinin hepsine yazılıyor.
- [ ] İş parçacığı sayısı yapılandırmada ve deney kaydında görünüyor.

## Daha fazlası

- [NumPy rastgele üreteç](https://numpy.org/doc/stable/reference/random/index.html)
- [scikit-learn tuzaklar](https://scikit-learn.org/stable/common_pitfalls.html)
