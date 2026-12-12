---
title: "Modül 04.9 — Veri-merkezli AI"
description: "Skoru model yarışından önce veri dilimini, etiketi ve kapsamı düzelten bir döngüye bağlar."
tags: [veri-merkezli, dilim, kalite]
level: temel
duration: "25 dk"
---

# Modül 04.9 — Veri-merkezli AI

!!! abstract "Bu bölümde"

    - Aynı model ailesinde tur atmanın neden plato yaptığını görürsünüz.
    - Hata dilimini, etiket yönergesini ve kapsam boşluğunu ayrı iyileştirme işleri olarak yazarsınız.
    - Veri değişimini de bir deney olarak kaydedip model değişimiyle karıştırmazsınız.

## Neden

Ekip üç haftadır ağaç derinliğini ve öğrenme hızını tarar. AUC binde bir oynar. Hata analizi ise tek bir ülkede ve tek bir ürün grubunda toplanmıştır. Etiket yönergesi o grupta çelişkilidir. Yeni bir algoritma, çelişkili etiketin üstünde aynı platoyu tekrarlar.

Veri-merkezli döngü, değişen şeyi model ağırlığı değil veri yapar. Önce dilim, sonra etiket, sonra kapsam. Her değişiklik bir sürüm ve bir deney kaydıdır. Böylece binde birlik model farkı ile gerçek bir etiket düzeltmesi aynı tabloda karışmaz.

## Kavram

Döngü bir hata dilimiyle açılır. Dilim, ülkenin, kanalın veya tutar bandının içinde skorun çöktüğü yerdir. Ortalama metrik dilimi gizler. İyileştirme, ortalama için değil, yazılmış dilim için tanımlanır. Dilim yoksa veri işi de model yarışı gibi kör kalır.

Etiket düzeltmesi, yönergedeki çelişkiyi kapatır ve etiket sürümünü artırır. Eski sürümle yeni sürümün skoru, aynı model koduyla ölçülür. Kod da değişirse farkın kaynağı ayrışmaz. Bu yüzden veri turu, model kodunu dondurur.

Kapsam genişletmesi, dışlanan grubu bilinçli ekler. Eklenen grup, dokümantasyondaki kompozisyon bölümünü ve sözleşme sürümünü değiştirir. Sessiz genişleme, veri-merkezli iyileştirme değil, kontrolsüz bir kaymadır.

Döngü kapanırken karar yazılır. Dilim kapandıysa model yarışı yeniden açılabilir. Kapanmadıysa yeni bir algoritma turu ertelenir. Erteleme, tembellik değil, ölçümün dürüst kalmasıdır. Kaynak, hata diliminin raporudur.

```mermaid
stateDiagram-v2
  [*] --> HataDilimi
  HataDilimi --> EtiketSurumu: "yönerge düzeltildi"
  EtiketSurumu --> Kapsam: "grup eklendi"
  Kapsam --> Olcum: "kod donuk"
  Olcum --> HataDilimi: "dilim açık"
  Olcum --> ModelYarisi: "dilim kapandı"
```

**Nasıl okunur?** Döngü hata diliminden etiket sürümüne ve kapsama gider. Ölçüm, kod donukken yapılır. Dilim hâlâ açıksa döngü başa döner. Kapandıysa model yarışı yeniden başlar.

![Veri sorunları piramidi](../assets/svg/s04-3-veri-piramidi.svg)

*Şekil. Veri-merkezli döngü, piramidin altındaki etiket ve kapsam sorunlarını model yarışından önce kapatır.*


Dilim ölçümü [değerlendirme disiplini](../06-deney-takibi/degerlendirme.md) ile aynı kesimi kullanır. Etiket sürümü [etiketleme](etiketleme.md), kapsam [dokümantasyon](dokumantasyon.md) sayfasına yazılır. Model kodunun donuk kalması, deney kaydında tek bir commit ile görünür.

## Uygulama

Veri turu, model commit'i değişmişse ölçümü reddeder. Dilim raporu boşsa tur açılmaz.

=== "Yerel"

    ```python
    def veri_turu_gecerli(model_commit: str, olcum_commit: str, dilim: str) -> bool:
        if not dilim:
            raise ValueError("dilim yok")
        return model_commit == olcum_commit
    ```

=== "Kayıt"

    ```yaml
    veri_turu: 12
    dilim: TR-elektronik
    etiket_surumu: yonerge@5
    model_commit: a1b2c3d
    olcum_commit: a1b2c3d
    ```

İki commit alanı aynı dize olmalıdır. Etiket sürümü artmış, model commit'i sabit kalmıştır. Ölçüm farkı bu yüzden veri turuna aittir. Dilim adı, raporun başlığıyla aynı yazılır.

!!! warning "Sık yapılan hata"

    Etiket yönergesini düzeltirken modeli de değiştirmek, hangi değişikliğin skoru taşıdığını gizler.

    Ortalama AUC plato yaptı diye veri turunu atlamak, tek ülkede biriken hatayı görünmez bırakır.

!!! tip "Bulutta yapmak"

    Dilim raporu uzak bir analiz ortamında da üretilebilir. Tur kaydı yine commit ve etiket sürümünü taşır. Yönetilen bir AutoML taraması, açık dilim varken başlatılmaz. Tarama, döngünün 'dilim kapandı' geçişinden sonra açılır.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Her veri turunun bir hata dilimi adı var.
- [ ] Ölçüm sırasında model commit'i değişmiyor.
- [ ] Etiket veya kapsam değişince ilgili sürüm numarası da artıyor.

## Daha fazlası

- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010)
- [scikit-learn tuzaklar](https://scikit-learn.org/stable/common_pitfalls.html)
