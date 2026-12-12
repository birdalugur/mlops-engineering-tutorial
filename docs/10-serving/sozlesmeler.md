---
title: "Modül 10.10 — Servis sözleşmeleri"
description: "API sürümü, şema evrimi ve geriye uyumluluğu istemciyi kırmadan yönetir."
tags: ["api", "sema", "uyumluluk"]
level: ileri
duration: "25 dk"
---

# Modül 10.10 — Servis sözleşmeleri

!!! abstract "Bu bölümde"

    - Zorunlu alan eklemenin eski istemciyi nasıl kırdığını görürsünüz.
    - İsteğe bağlı ekleme ile kırıcı değişikliği ayırırsınız.
    - Sürümü yolda veya medya tipinde açık taşırsınız.

## Neden

Servis `bakiye` alanını zorunlu yapar. Eski mobil istemci alanı göndermez. Dün 200 alan çağrı bugün 422 alır. Yayın yeşildir çünkü yeni istemci testte geçmiştir. Sözleşme testi eski istemciyi çalıştırmamıştır. Skorlar sessizce düşer, hata oranı mobil sürümünde artar, ortalama hata ise eşik altında kalır.

Sözleşme, modelin AUC'sinden ayrı bir kapıdır. Geriye uyumlu değişiklik eski istemciyi 200'de bırakır. Kırıcı değişiklik yeni bir majör yoldur ve eski yol champion süre boyunca ayakta kalır. İkisini aynı yolda eritmek, canary'yi de anlamsız kılar çünkü her iki yüzde de aynı kırıcı şemayı görür.

## Kavram

Şema evriminin güvenli yönü, isteğe bağlı alan eklemektir. Eski istemci alanı görmez, yeni istemci kullanır. Varsayılan, skorun anlamını değiştirmez. Güvensiz yön, alanı yeniden adlandırmak, tipini değiştirmek veya zorunlu yapmaktır. Bu bir majör sürümdür. Majör, `/v2/skor` gibi ayrı bir yolda veya içerik tipinin sürüm parametresinde durur. Eski yol, trafik ölçümü sıfıra inene kadar kapanmaz.

Cevap da sözleşmedir. Yeni bir alan eklemek çoğu istemci için güvenlidir. Alan silmek veya tip değiştirmek kırıcıdır. İstemci bilinmeyen alanı yok sayacak şekilde yazılır. Yok saymayan istemci, her eklemede kırılır. OpenAPI, bu kuralların makinece okunan halidir. CI, eski şema ile yeni şemayı karşılaştırır ve kırıcı farkta birleşmeyi durdurur.

Model sözleşmesi ile API sözleşmesi aynı dosya değildir. Modelin girdi tensörü değişince API de değişebilir. İkisi birden majör olur. Yalnızca modelin iç ağırlığı değiştiyse API yerinde kalır ve canary yeter. Bu ayrım [yayın stratejisi](deployment-stratejileri.md) seçimini de belirler. Kırıcı API, küçük yüzdeli canary ile değil, ayrı yolla açılır.

```mermaid
flowchart LR
  A["Şema farkı"] --> B["Uyumluluk kontrolü"]
  B --> C["Aynı yol"]
  B --> D["Yeni majör yol"]
```

Nasıl okunur? Şema farkı kontrole girer. Güvenli fark aynı yolda kalır. Kırıcı fark yeni majör yola gider. Aynı yola giden kırıcı ok yoktur.

![Sözleşme kırılımının yayın stratejisine etkisi](../assets/svg/s10-1-deploy-stratejileri.svg)

*Şekil. Kırıcı şema, canary panelinde yüzdeyle açılmaz. Ayrı yol, blue-green veya yeni bir Service ister.*

## Uygulama

Fonksiyon, yeni zorunlu alan veya silinen alan varsa majör ister. Yalnızca isteğe bağlı ekleme varsa aynı yol yeter.

```python
def surum_karari(zorunlu_eklendi: bool, alan_silindi: bool) -> str:
    if zorunlu_eklendi or alan_silindi:
        return "major"
    return "ayni-yol"
```

Zorunlu alan eklendiyse `major` döner ve `/v1` şeması olduğu gibi kalır. İkisi de yanlışsa `ayni-yol` döner, isteğe bağlı alan aynı OpenAPI dosyasına eklenir. CI bu fonksiyonu şema farkının çıktısıyla çağırır. `major` iken eski yolun testi de yeşil olmak zorundadır.

!!! warning "Sık yapılan hata"

    - Zorunlu alanı aynı yola ekleyip yalnızca yeni istemciyi test etmek. Eski istemci 422 alır. Sözleşme testi her iki istemciyi de çalıştırır.
    - Kırıcı şemayı canary yüzdesiyle açmak. Her iki sürüm de aynı yolu kırar. Kırılım ayrı yoldadır.

!!! tip "Bulutta yapmak"

    API ağ geçidi sürüm yolunu ayrı bir backend'e bağlayabilir. Eski yolun kapanması, trafik grafiği sıfır olduktan sonra bir commit'tir. Ağ geçidi, şema uyumluluğunu sizin yerinize test etmez. Test CI'dadır. İstek başına ücret konsoldan okunur.

## Kontrol

- [ ] Kırıcı şema değişikliği yeni bir majör yolda açılır, eski yol testte yeşildir.
- [ ] İsteğe bağlı alan eklemesi eski istemciyle 200 döner.
- [ ] OpenAPI farkı CI'da üretilir ve kırıcı fark birleşmeyi durdurur.

## Daha fazlası

- [OpenAPI](https://spec.openapis.org/oas/latest.html)
- [FastAPI şema](https://fastapi.tiangolo.com/tutorial/response-model/)
