---
title: "Modül 09.1 — ML için CI/CD farkı"
description: "Kodun yanında veri ve modelin de tetiklediği üç hattı birbirinden ayırır."
tags: ["cicd", "ct", "tetikleyici"]
level: orta
duration: "25 dk"
---

# Modül 09.1 — ML için CI/CD farkı

!!! abstract "Bu bölümde"

    - Yeşil birim testin bozuk şemayı kaçırdığı bir birleştirmeyi görürsünüz.
    - CI, CD ve CT'nin girdi ve çıktısını ayrı yazarsınız.
    - Hangi değişikliğin hangi işi açacağını bir fonksiyonla sabitlersiniz.

## Neden

Uygulama deposunda bir özellik bayrağı değişir. CI iki dakika sürer, yeşildir, imaj prod'a gider. Aynı sabah veri sözleşmesindeki bir sütun yeniden adlandırılmıştır. Bayrak işi veri testini çalıştırmadığı için şema kırığı birleşir. Model hâlâ eski adı bekler. Hata, deploy'dan saatler sonra skor sapması olarak gelir. Kök neden bir test eksikliği gibi durur. Eksik olan, değişikliğin türüne göre iş seçilmemesidir.

Klasik uygulama hattında girdi koddur, çıktı imajdır. ML hattında girdi kod, veri veya model olabilir. Çıktı da imaj, yeni bir model sürümü veya yalnızca bir manifest commit'i olabilir. Üçünü tek yeşil tikte toplamak, pahalı olanı sık, ucuz olanı seyrek çalıştırır. Ayrım bu maliyeti de düzeltir.

## Kavram

CI kod birleşmeden önce güven verir. Lint, birim testi, veri sözleşmesi testi ve küçük örneklemle duman eğitim burada durur. Duman eğitim tam veri ve tam GPU istemez. İmaj derlemesi CI'nın son adımı olabilir, itme ise CD'nin işidir. Böylece her başarısız test registry'ye çöp imaj bırakmaz. İsterseniz derlemeyi CI'da yapıp itmeyi CD'ye bırakırsınız. Önemli olan champion alias'ının CI'da hareket etmemesidir.

CD, birleşmiş bir özü stage'e kendiliğinden, prod'a onayla taşır. Taşıdığı şey çoğu zaman bir manifest commit'idir. Model dosyasını CD eğitmez. CT eğitir. CT'nin girdisi yeni bölüm, drift alarmı veya elle bir veri aralığıdır. Çıktısı registry sürümüdür. Sürüm kapıdan geçince CD uyanır. Döngü tek yöndedir: CT model üretir, CD onu dağıtır, CI ikisinin kodunu korur.

Bu ayrım [orkestrasyon](../07-orkestrasyon/ml-pipeline.md) desenini iptal etmez. CT, o desenin zamanlanmış halidir. CI, desenin kodunun testidir. CD, desenin yayın adımının git karşılığıdır. Üç işin günlükleri de ayrıdır. Nöbetçi, skor sapmasında önce CT çalıştırmasına, pod açılmadığında CD manifestine, test kırmızıysa CI günlüğüne bakar.

```mermaid
flowchart LR
  A["Pull request"] --> B["CI"]
  C["Yeni bölüm"] --> D["CT"]
  B --> E["İmaj özü"]
  D --> F["Model sürümü"]
  E --> G["CD"]
  F --> G
```

Nasıl okunur? Pull request CI'da kalır ve imaj özü üretir. Yeni bölüm CT'de model sürümü üretir. CD ikisini de alır. Bölüm okunun CI kutusuna girişi yoktur.

![Üç tetikleyicinin ayrı hatlara gitmesi](../assets/svg/s09-1-uc-tetikleyici.svg)

*Şekil. Kod, veri ve model aynı iş kuyruğuna dökülmez.*

## Uygulama

Fonksiyon pahalı işi ancak veri türünde açar. Kod türü duman ile sınırlıdır. Model türü dağıtımdır, eğitim değildir.

```python
def is_plani(tur: str) -> list[str]:
    if tur == "kod":
        return ["lint", "test", "duman"]
    if tur == "veri":
        return ["dogrula", "egit", "kayit"]
    if tur == "model":
        return ["manifest"]
    raise ValueError("tur yok")
```

Kod planında `egit` yoktur. Veri planında `lint` yoktur. Model planı tek adımdır: manifest. Bilinmeyen tür istisna verir ve boş bir GPU kuyruğu açmaz. Bu liste, Actions workflow dosyalarının `if` koşullarına birebir yazılır.

!!! warning "Sık yapılan hata"

    - Her push'ta tam eğitimi CI'da çalıştırmak. Tam eğitim CT'dedir. CI küçük örneklemle duman yapar.
    - Model alias hareketini yeniden eğitim saymak. Alias hareketi CD'yi, yani manifesti, açar.

!!! tip "Bulutta yapmak"

    Bulut build hizmeti CI'nın derleme adımını devralabilir. Eğitim işi ayrı bir kuyruktadır ve build dakikasıyla faturalanmaz. İkisini aynı projede açmak kimliği de ayırır: build kimliği registry'ye iter, eğitim kimliği kova yazar, dağıtım kimliği yalnızca manifest deposuna commit atar.

## Kontrol

- [ ] Kod pull request'inin iş listesinde tam veri eğitimi yoktur.
- [ ] Yeni bölüm olayı CT grafını açar ve imaj derlemez.
- [ ] Alias hareketi bir manifest commit'i üretir, yeni bir eğitim başlatmaz.

## Daha fazlası

- [GitHub Actions iş akışları](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows)
- [DVC CI örnekleri](https://dvc.org/doc/user-guide/integrations/cml)
