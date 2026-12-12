---
title: "Modül 21.5 — Registry ve imza"
description: "Öncelik modeli ile prompt sürümünü kayda almak ve artefaktı imzalamak."
tags: [capstone, registry, imza]
level: ileri
duration: 30 dk
---

# Modül 21.5 — Registry ve imza

!!! abstract "Bu bölümde"

    - Model ve prompt için ayrı kayıt tutarsınız.
    - Üretim takma adını eval geçmeden çevirmezsiniz.
    - Artefakt özetini imza ile sabitlersiniz.

## Neden

Servis, dosya yolundan model yüklüyordu. Yolun içeriği sessizce değişti, F1 raporu eski dosyaya aitti. Registry ve özet olsaydı süreç, özeti tutmayan dosyayı reddederdi.

Prompt da aynı gün dosya kopyasıydı. Model takma adı yeni, prompt takma adı eskiydi. İz tek sürüm gösterdiği için çelişki görülemedi. İki kayıt, iki takma ad ister.

## Kavram

Model Registry, model sürümünün kaydıdır. Her sürüm veri hash'i, özellik tanımı, metrik ve artefakt özeti taşır. Üretim takma adı bir sürümü gösterir. Geri alma, takma adın önceki sürüme dönmesidir. Silmek, geri alma değildir.

İmza, artefakt özetinin güvenilir bir anahtarla onaylanmasıdır. Onaysız veya özeti tutmayan dosya pod'a bağlanmaz. Anahtar, depoda düz metin durmaz. Capstone'da imza adımı en azından özet kontrolü olarak kanıtlanır. Tam bir kurumsal imza altyapısı yoksa sınır ADR'de yazılır ve rubrikte güvenlik ekseni bu sınırı okur.

Prompt kaydı MLflow 3.18.1 Prompt Registry'dir. Model kaydı ile aynı izleme sunucusunda durabilir, aynı takma ad cümlesine sıkışmaz. `production` model ile `production` prompt ayrı nesnelerdir. İstek ikisini birden yazar.

Aday durumdan üretim durumuna geçiş, klasik eval ve gerekiyorsa RAG eval kapısından sonra olur. M3 taşı bu geçiştir. Taş, dosya kopyalanınca değil, takma ad değişince tamamdır.

Takma ad değişikliği bir olay kaydıdır: kim, hangi sürümden hangisine, hangi raporun bağlantısıyla. Kayıt yoksa rubrik otomasyon puanı, manifestoda sürüm yazsa bile eksik kalır. İmza anahtarı yoksa özet eşitliği yine zorunludur ve sınır cümlesi güvenlik kartına yazılır. Cümle, 'imza sonra' diye geleceği ertelemez. Bugünkü kontrolün adını söyler. Prompt kaydında da aynı olay satırı vardır. İki satırın saatleri demo sırasında yan yana okunur. Biri diğerinden günlerce eskiyse izleyiciye bunun bilinçli bir geri alma mı yoksa unutulmuş bir takma ad mı olduğu söylenir.

```mermaid
stateDiagram-v2
  [*] --> Aday
  Aday --> Imzali: "ozet tutuyor"
  Imzali --> Uretim: "eval gecti"
  Uretim --> Onceki: "geri alma"
  Onceki --> Uretim: "yeniden secim"
```

Nasıl okunur? Aday, özeti tutunca imzalı olur. Eval geçince üretim takma adını alır. Geri alma önceki sürüme döner.

![M3, registry taşıdır](../assets/svg/s21-2-milestone.svg)

*Şekil. Model taşı, eval geçmeden yayın taşının önüne geçmez.*

## Uygulama

Özet tutmuyorsa takma ad değişmez.

```python
def takma_ad_uygun(ozet: str, beklenen: str, eval_gecti: bool) -> bool:
    return ozet == beklenen and eval_gecti
```

Prompt için aynı işlev ayrı bir ad uzayında çağrılır. Model özeti ile prompt özeti karşılaştırılmaz. MLflow 3.18.1 pin'i sürüm tablosundadır. İz, dönen iki sürüm numarasını bilet kaydına yazar.

!!! warning "Sık yapılan hata"

    Dosya yolunu sürüm sanmak. Yolun içeriği değişince rapor yalan söyler.

    Model takma adı ile prompt takma adını tek numara yapmak. Geri alma biri için erken, diğeri için geç kalır.

!!! tip "Bulutta yapmak"

    Yönetilen bir registry imza ekranını da sunabilir. Hangi takma adın eval istediği sizin geçiş kuralınızdır.

## Kontrol

- [ ] Model sürümünde veri hash'i, metrik ve özet var.
- [ ] Özeti tutmayan dosya yüklenmiyor.
- [ ] Prompt sürümü model sürümünden ayrı izde görünüyor.

## Daha fazlası

Kayıt belgesi ve sürüm tablosu aşağıdaki bağlantılardadır.

- [MLflow model kaydı](https://mlflow.org/docs/latest/ml/model-registry/)
- [MLflow Prompt Registry](https://mlflow.org/docs/latest/genai/prompt-registry/)
