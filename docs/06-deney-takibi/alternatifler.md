---
title: "Modül 06.4 — Alternatifler"
description: "Weights and Biases, Neptune, Comet ve ClearML seçimini ekip kaydının zorunlu alanlarına göre yapar."
tags: [wandb, neptune, clearml]
level: orta
duration: "25 dk"
---

# Modül 06.4 — Alternatifler

!!! abstract "Bu bölümde"

    - Grafik zenginliğinin köken alanlarını neden ikame etmediğini görürsünüz.
    - Karşılaştırma ölçütlerini barındırma, bölge, kilit ve zorunlu şema olarak yazarsınız.
    - Seçilmeyen aracı karar kaydında bırakırsınız.

## Neden

Ekip, daha güzel bir paralel koordinat grafiği için aracı değiştirir. Yeni araçta commit alanı isteğe bağlıdır. İki ay sonra denetim sorusu yine cevapsızdır. Grafik duruyordur, köken durmuyordur. Araç değişimi, [neden](neden.md) sayfasındaki üç soruyu yeniden cevaplamadan yapılmıştır.

Weights and Biases, Neptune, Comet ve ClearML aynı beşliyi farklı işletme modelleriyle sunar. Biri yönetilen hizmeti öne alır, biri kendi sunucunuzu kurmayı kolaylaştırır. Seçim, grafiğin teması değil, verinin bölgesi, kilidin sizde olması ve zorunlu parametrenin reddedilmesidir.

## Kavram

Ortak ölçüt dörttür. Metadatayı ve artefaktı kendi bölgenizde tutabiliyor musunuz. Zorunlu parametre boşken metrik kabul ediliyor mu. Kayıt dışa aktarılabiliyor mu. Eğitim kodu araca kilitleniyor mu. Dördü yazılmadan demo izlenmez.

Yönetilen hizmet, sunucu nöbetini azaltır. Bedeli, çalıştırma içeriğinin o hizmetin bölgesine gitmesidir. Avrupa veya Kanada yerleşimi varsa bölge, kararın ilk satırıdır. Bölge uyuşmuyorsa grafik zenginliği değerlendirmeye girmez. Bu sayfa hukuki tavsiye değildir. Yerleşim kararı kurumun kendi incelemesidir.

Kendi kurulan sunucu, nöbeti ekibe bırakır ve kaydı içeride tutar. MLflow 3.18.1 bu çizginin laboratuvar seçimidir. Başka bir açık kaynak sunucu, aynı zorunlu alanları dolduruyorsa karar kaydında aday olabilir. Aday, dışa aktarma biçimi olmadan seçilmez. İleride araç değişince tarih silinmemelidir.

Kod kilidi, `log_metric` çağrısının her yere dağılmasıdır. İnce bir sarmalayıcı, zorunlu alanları tek yerde tutar ve alttaki aracı değiştirir. Sarmalayıcı yoksa araç değişimi, bütün eğitim betiklerinin yeniden yazılmasıdır. Karşılaştırma, sarmalayıcının mümkün olup olmadığını da sorar.

```mermaid
flowchart TD
  A["Bölge uygun mu"] -->|hayır| B["Aday değil"]
  A -->|evet| C["Zorunlu alan reddi var mı"]
  C -->|hayır| B
  C -->|evet| D["Dışa aktarma var mı"]
  D -->|evet| E["Karar kaydı"]
```

**Nasıl okunur?** Aday önce bölge, sonra zorunlu alan reddi, sonra dışa aktarma sorusundan geçer. Biri tıkanırsa aday olmaz. Üçü de açıksa karar kaydına yazılır.

![Paralel koordinat karşılaştırması](../assets/svg/s06-1-paralel-koordinat.svg)

*Şekil. Grafik, araç seçiminin sonucu olabilir; seçimin gerekçesi bölge ve zorunlu alandır.*


Laboratuvar seçimi [Tracking](mlflow-tracking.md) sayfasındaki MLflow sunucusudur. Karar kaydı biçimi [design doc](../03-sistem-tasarimi/design-doc.md) düzenidir. Özellik sürümü alanı, hangi araç seçilirse seçilsin [sahiplik](../05-feature-store/sahiplik.md) dizesiyle aynıdır.

## Uygulama

Sarmalayıcı, dört alan boşsa alttaki araca çağrı yapmaz. Araç adı parametredir.

=== "Yerel"

    ```python
    def log_metrik(arac: str, kayit: dict[str, str], f1: float) -> None:
        for alan in ("commit", "veri_surumu", "feature_surumu", "tohum"):
            if not kayit.get(alan):
                raise RuntimeError(alan)
        if f1 < 0 or f1 > 1:
            raise ValueError("f1")
        if arac not in {"mlflow", "wandb", "neptune", "comet", "clearml"}:
            raise ValueError(arac)
    ```

=== "Kayıt"

    ```yaml
    adr: 0014
    sorun: grafik icin araci degistirmek kokeni bos birakti
    karar: mlflow
    secilmeyen: yalniz yonetilen grafik hizmeti
    sonuc: zorunlu dort alan sarmalayicide
    ```

Fonksiyon, aracın HTTP çağrısını yapmadan önce kapıyı kapatır. ADR, seçilmeyen hizmeti de saklar. Bölge uyuşmazlığı bu ADR'ye satır olarak eklenir.

!!! warning "Sık yapılan hata"

    Aracı demo grafiğine bakarak seçmek, boş commit ile metrik kabul eden bir hizmeti içeri alır.

    Eğitim betiğinin her satırına araç çağrısı gömmek, sonraki değişimi bütün repoya yayar.

!!! tip "Bulutta yapmak"

    Yönetilen hizmet seçildiyse bölge ve dışa aktarma ADR'de bağlantı olarak durur. Eğitim rolünün anahtarı kısa ömürlüdür. Aynı sarmalayıcı, adres değişince laboratuvar sunucusuna da bakar.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Araç kararında bölge, zorunlu alan ve dışa aktarma yazıyor.
- [ ] Sarmalayıcı boş köken alanını reddediyor.
- [ ] Seçilmeyen araç karar kaydında duruyor.

## Daha fazlası

- [Weights and Biases belgesi](https://docs.wandb.ai/)
- [MLflow belgesi](https://mlflow.org/docs/latest/)
