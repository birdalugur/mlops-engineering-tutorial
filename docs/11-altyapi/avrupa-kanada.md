---
title: "Modül 11.7 — Avrupa ve Kanada"
description: "Küme, kova ve kaydı verinin durduğu bölgede konumlar. Hukuki tavsiye değildir."
tags: ["bolge", "yerlesim", "hibrit"]
level: ileri
duration: "25 dk"
---

# Modül 11.7 — Avrupa ve Kanada

!!! abstract "Bu bölümde"

    - Verinin bir bölgede, skorun başka bölgede üretildiği bir akışı görürsünüz.
    - Avrupa ve Kanada bölgelerini işletmeci seçenekleriyle yan yana koyarsınız.
    - Bu sayfanın yasal hüküm yazmadığını açık tutarsınız.

## Neden

Eğitim kovası bir Avrupa bölgesindedir. GPU kotası dolunca iş başka kıtadaki bir bölgeye kayar. Skor dosyası orada yazılır, geri kopyalanır. Gece işi yeşildir. Ekip, verinin hangi ülkede işlendiğini manifestten okuyamaz çünkü bölge adı değer dosyasında yoktur, kümenin varsayılanıdır. Varsayılan, hesabı açan kişinin seçtiği yerdir ve değişebilir.

Bu sayfa o boşluğu kapatır. Bölge adı kodda durur. Küme, kova ve registry aynı bölge adını paylaşır. Başka bölgeye taşma ayrı bir karardır, sessiz bir kota kaçışı değildir. Hukuki tavsiye değildir. Hangi verinin nerede durmasının zorunlu olduğu, bu dersin uyduracağı bir madde değildir. Ders, seçilen yerleşimi tekrar üretilebilir kılar.

## Kavram

Yerleşim, üç kaynağın bölge alanıdır: nesne deposu, küme ve model kaydı. Üçü aynı kodla yazılır. Büyük bulutlarda Avrupa bölgeleri ve Kanada bölgeleri ayrı adlarla vardır. Örnek adlar, hesabınızda gerçekten açık olan bölgeyle değiştirilir. Avrupa'da küme işleten başka işletmeciler de vardır. OVHcloud, Scaleway ve Hetzner bu bağlamda sık anılır. Kanada'da büyük bulutların Kanada bölgeleri ve yerel işletmeciler aynı yerleşim cümlesine girer. İsim, bir uygunluk rozeti değildir. İsim, kontrol düzleminin ve diskin hangi şirkette durduğudur.

Şirket içi veya hibrit küme, aynı manifesti farklı bir API ucuna bağlar. GitOps yolu değişmez, kubeconfig ve bölge etiketi değişir. Veri şirket içinde kalacaksa kova da şirket içindedir, bulut GPU'suna sessizce bağlanmaz. Bağlanacaksa bu bir çıkış kararıdır ve değer dosyasında görünür.

Denetim izi, bölge adının plan çıktısında ve pod'un düğüm etiketinde okunmasıdır. Etiket yoksa işin nerede koştuğu sonradan yazılamaz. Yedek de aynı yerleşimdedir. Başka bölgeye yedek, ayrı bir karar satırı ister. Bu modül yasa tarihi, madde numarası veya ceza tutarı yazmaz. O konular için hukuk danışmanı ve şirketin kendi politikası okunur.

```mermaid
flowchart LR
  A["Veri bölgesi"] --> D["Aynı bölge"]
  B["Küme bölgesi"] --> D
  C["Kayıt bölgesi"] --> D
```

Nasıl okunur? Üç kaynak aynı bölge kutusunda buluşur. Biri farklıysa ok tamamlanmaz ve iş o fark açıkça yazılmadan diğer bölgeye taşınmaz.

![Bölge seçiminin bulut ve açık satırlara uygulanması](../assets/svg/s11-2-bulut-matris.svg)

*Şekil. Matrisin her sütunu bir bölge alanı taşır. Açık satır da aynı alanları boş bırakmaz.*

## Uygulama

Fonksiyon üç bölge dizesini karşılaştırır. Biri boşsa veya diğerlerinden farklıysa yerleşim kabul edilmez. Hukuki sonuç üretmez, yalnızca tekrar edilebilirliği kontrol eder.

```python
def yerlesim_tutarli(kova: str, kume: str, kayit: str) -> bool:
    if not kova or not kume or not kayit:
        return False
    return kova == kume == kayit
```

Üçü de `eu-central-1` gibi aynı dizeyse `True` döner. Kayıt boşsa veya küme başka bölgedeyse `False` döner ve plan uygulanmaz. Dize, hesabınızda açık olan bölgenin adıdır. Fonksiyon bir ülkenin hukuken yeterli olduğunu söylemez. Hukuki tavsiye değildir.

!!! warning "Sık yapılan hata"

    - GPU kotası dolunca işi kodda yazmayan bir bölgeye kaydırmak. Bölge değer dosyasındadır, kota kaçışı ayrı bir incelemedir.
    - İşletmeci adını hukuki uygunluk saymak. Ad, diskin durduğu yerdir. Yükümlülük bu sayfada hüküm olarak yazılmaz.

!!! tip "Bulutta yapmak"

    Seçilen bulutun bölge listesi konsoldan okunur ve değer dosyasına pinlenir. Avrupa veya Kanada bölgesi kapalıysa plan o ada apply etmez, sessizce başka bölge seçmez. Şirket içi küme aynı değer alanını `onprem` gibi açık bir etiketle doldurur. Ücret bölgeye göre değişir ve buraya kopyalanmaz.

## Kontrol

- [ ] Kova, küme ve kayıt değer dosyasında aynı bölge dizesini taşır.
- [ ] Başka bölgeye çıkış, ayrı bir karar satırı olmadan açılmaz.
- [ ] Belgede yasa maddesi, yürürlük tarihi veya ceza tutarı uydurulmamıştır.

## Daha fazlası

- [Kubernetes düğüm etiketleri](https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/)
- [Terraform sağlayıcı bölge yapılandırması](https://developer.hashicorp.com/terraform/language/providers/configuration)
