---
title: "Modül 06.1 — Neden deney takibi"
description: "Tekrarlanabilirlik, karşılaştırma ve denetim için her denemeyi kimlikli bir kayda bağlar."
tags: [deney, denetim, tekrar]
level: orta
duration: "25 dk"
---

# Modül 06.1 — Neden deney takibi

!!! abstract "Bu bölümde"

    - Üç ayrı motivasyonun tek bir klasörle neden karşılanamadığını görürsünüz.
    - Tekrar, karşılaştırma ve denetim sorularını ayrı kayıt alanlarına bağlarsınız.
    - Kayıtsız denemeyi, yapılmamış deneme sayan bir ekip kuralı yazarsınız.

## Neden

Denetçi, altı ay önceki skoru sorar. Ekip modeli bulur, veriyi bulamaz, onaylayan kişiyi hatırlamaz. İkinci bir ekip aynı hafta iki modeli karşılaştırır, biri başka bir test kesimindedir. Üçüncü ekip aynı kodu yeniden çalıştırır, tohum yazılmadığı için başka bir F1 alır. Üç acı, üç ayrı 'neden' cümlesidir.

Deney takibi bu üç cümleyi tek kimlikte toplar. Tekrar, aynı kimliği yeniden yürütmektir. Karşılaştırma, aynı sorunun kimliklerini yan yana koymaktır. Denetim, kimliğin sonradan okunabilmesidir. Biri eksikse klasör dolu olsa da takip yoktur.

## Kavram

Tekrar, bir başkasının aynı commit, aynı veri özeti, aynı tohum ve aynı özellik sürümüyle metriği tolerans içinde yeniden basmasıdır. Klasör kopyalamak tekrar değildir. Tekrarın girdisi kayıttaki parametrelerdir. Çıktısı, yeni bir çalıştırmanın aynı metriği yazmasıdır.

Karşılaştırma, birincil metriği ve koruma metriğini birlikte okur. Tek sayı, pahalı bir yan etkiyi gizler. Karşılaştırma ancak kesim ve veri sürümü sabitse geçerlidir. Aksi halde tablo, modelleri değil verileri sıralar. Bu kural, sistem tasarımındaki metrik hunisinin kayıt halidir.

Denetim, 'kim, hangi veri, hangi kararla bu dosyayı üretti' sorusunun cevabıdır. Cevap, çalıştırma kimliği ve onun parametreleridir. Sohbet ve e-posta cevap değildir. Denetim, model kötü niyetli olsun diye değil, altı ay sonra ekip değişsin diye kurulur.

Kural serttir: kayda girmeyen deneme, karar toplantısına gelmez. Bu, merakı yasaklamaz. Merak da bir çalıştırma açar. Açılmayan merak, tekrar edilemeyen bir iddiadır. İddia, liderlik tablosuna yazılmaz.

```mermaid
flowchart TD
  A["Deneme"] --> B["Kimlik"]
  B --> C["Tekrar"]
  B --> D["Karşılaştırma"]
  B --> E["Denetim"]
```

**Nasıl okunur?** Her deneme önce kimlik alır. Tekrar, karşılaştırma ve denetim bu kimliğin üç ayrı okumasıdır. Kimlik yoksa üç okuma da yapılamaz.

![Tekrarlanabilirlik posteri](../assets/svg/s06-3-tekrarlanabilirlik.svg)

*Şekil. Tekrar, commit, veri, tohum ve özellik sürümü aynı anda sabitlenince mümkündür.*


Tekrarın tohum sözleşmesi [tekrarlanabilirlik](../02-temeller/tekrarlanabilirlik.md) sayfasındadır. Karşılaştırmanın metrik hunisi [metrikler](../03-sistem-tasarimi/metrikler.md) dosyasındadır. Kayıt sunucusunun kurulumu [MLflow Tracking](mlflow-tracking.md) bölümündedir.

## Uygulama

Toplantı kapısı, dört alan dolu değilse denemeyi gündeme almaz.

=== "Yerel"

    ```python
    def toplantiya_girer(kayit: dict[str, str]) -> bool:
        for alan in ("commit", "veri_surumu", "feature_surumu", "tohum"):
            if not kayit.get(alan):
                return False
        return True
    ```

=== "Kayıt"

    ```yaml
    kural: kayitsiz-deneme-yok
    zorunlu:
      - commit
      - veri_surumu
      - feature_surumu
      - tohum
    birincil_metrik: f1
    koruma_metrik: gereksiz_red
    ```

`toplantiya_girer` yanlışsa skor slaytta yer almaz. Koruma metriği boşsa birincil metrik tek başına karar üretmez. Kural, deneyin açıklama alanına da yazılır.

!!! warning "Sık yapılan hata"

    Yalnız en iyi skorun klasörünü saklayıp diğer denemeleri silmek, neden o skorun seçildiğini denetimsiz bırakır.

    Aynı tabloda farklı test kesimlerini sıralamak, karşılaştırmayı tekrar edilebilir bir iddia olmaktan çıkarır.

!!! tip "Bulutta yapmak"

    Yönetilen kayıt da aynı dört alanı zorunlu kılar. Alanlar boşken metrik kabul eden bir hizmet, ekip kuralına göre kullanılmaz. İstemci, alanları doldurmadan `log_metric` çağırmaz.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Kayıtsız bir skor toplantı notuna girmiyor.
- [ ] Tekrar için commit, veri, özellik sürümü ve tohum aynı kayıttan okunuyor.
- [ ] Birincil metrik ile koruma metriği birlikte yazıyor.

## Daha fazlası

- [MLflow belgesi](https://mlflow.org/docs/latest/)
- [Sistem tasarımı notları](https://huyenchip.com/machine-learning-systems-design/design-a-machine-learning-system.html)
