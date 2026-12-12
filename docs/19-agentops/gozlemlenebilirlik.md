---
title: "Modül 19.4 — Gözlemlenebilirlik"
description: "İç içe iz, adım maliyeti ve sonsuz araç döngüsünü aynı çalıştırmada görmek."
tags: [agentops, izleme, maliyet]
level: ileri
duration: 30 dk
---

# Modül 19.4 — Gözlemlenebilirlik

!!! abstract "Bu bölümde"

    - Her araç çağrısını çocuk span yaparsınız.
    - Adım bazında token ve süre yazarsınız.
    - Aynı aracın tekrarını döngü alarmına bağlarsınız.

## Neden

Bir çalıştırma gece boyunca token yaktı. Sabah toplam maliyet büyüktü, hangi adımın tekrar ettiği görünmüyordu. Kök span tek satırdı. Ayrıntıya inilince aynı arama aracının küçük bir argüman farkıyla yüzlerce kez çağrıldığı çıktı. Döngü alarmı olsaydı tavanın ilk aşımında koşu kesilirdi.

Başka bir vakada toplam süre makuldü, bir araç span'i ise dış sistemde kilitli kalmıştı. İç içe iz olmadan ekip modeli suçladı. Span ayrımı, beklemeyi modele değil araca bağladı. Agent gözlemlenebilirliği, kök iznin altında adım, araç ve model span'lerinin durmasıdır.

## Kavram

Kök span, görev kimliği, ekip, bütçe ve tavanları taşır. Her adım bir çocuk spandır. Araç çağrısı onun altında, model çağrısı yanında durur. Span, süre, token, araç adı ve sonuç kodunu yazar. Ham bilet metni yazmaz. Maske, span açılmadan uygulanır. OpenTelemetry GenAI alanları bu ağacı dışa aktarır. MLflow Tracing veya Langfuse aynı ağacı gösterebilir.

Adım maliyeti, o adımın girdi ve çıktı tokenidir. Toplam, adımların toplamıdır. Bir adım bütçenin yarısını yiyorsa o adımın araç sonucu şişmiştir. Şişme, çoğu zaman sınırsız belge yapıştırmaktır. Tavan, belge özetini kısaltır. Kısaltma eval'de görev başarısını düşürüyorsa araç şemasına sayfa limiti yazılır.

Döngü tespiti, aynı araç adı ve aynı argüman özetinin pencerede tekrarını sayar. Eşik örneğin üçtür. Eşik aşılınca koşu durur, insan kuyruğuna not düşer ve yeni model çağrısı yapılmaz. Farklı argümanla meşru tekrar, özet değiştiği için alarm olmaz. Özetin içinde kişisel veri bulunmaz. Özet, aracın adı ve hedef kimliğidir.

Alarm, bütçe yüzde seksen ve döngü eşiği için ayrıdır. İkisi aynı kanalda bağırırsa nöbetçi ayırmaz. Destek platformunda agent alarmı, RAG asistanının token alarmından ayrı bir etikettir. Etiket yoksa geceki agent deneyi, asistan bütçesini yer ve panel tek bir yangın gösterir.

```mermaid
sequenceDiagram
  participant Kok as "Gorev span"
  participant Adim as "Adim span"
  participant Arac as "Arac span"
  participant Alarm as "Dongu alarmi"
  Kok->>Adim: "Adim ac"
  Adim->>Arac: "Cagri"
  Arac-->>Alarm: "Ayni ozet ucuncu kez"
  Alarm-->>Kok: "Kosu durur"
```

Nasıl okunur? Görev span'i adım span'ini, adım da araç span'ini açar. Aynı özet üçüncü kez gelince alarm kök koşuyu durdurur.

![Trajectory tablosu, span ağacının eval karşılığıdır](../assets/svg/s19-3-trajectory.svg)

*Şekil. Gözlenen araç span adı ile aynı satırdadır. İz yoksa tablo da yoktur.*

## Uygulama

Döngü sayacı, araç adı ve hedef kimliğini anahtar yapar.

```python
def dongu_mu(sayac: dict, arac: str, hedef: str, esik: int = 3) -> bool:
    anahtar = f"{arac}|{hedef}"
    sayac[anahtar] = sayac.get(anahtar, 0) + 1
    return sayac[anahtar] >= esik
```

Dönüş doğruysa çalışan model çağırmaz, kök span'i `dongu` durumuyla kapatır ve görev dosyasına `durdu` yazar. Eşik konfigurasyondadır, kodun içine gömülü sihirli sayı olarak kalmaz. Token alanları her araç span'ine eklenir.

!!! warning "Sık yapılan hata"

    Yalnızca toplam tokena bakıp döngüyü kaçırmak. Toplam, hangi aracın tekrar ettiğini söylemez.

    Span'e ham bilet metnini yazmak. İz deposu, müşteri verisinin geniş kopyası olur.

!!! tip "Bulutta yapmak"

    Yönetilen bir iz ürünü ağacı çizer. Döngü eşiği, maske ve ekip etiketi sizin alarm kaydınızdadır.

## Kontrol

- [ ] Örnek bir koşuda en az iki iç içe span ve ayrı token sayıları var.
- [ ] Aynı araç ve hedef üçüncü kez gelince koşu duruyor.
- [ ] Agent alarmı, RAG token alarmından ayrı etiket taşıyor.

## Daha fazlası

Span alanlarının ortak adı OpenTelemetry belgesindedir.

- [OpenTelemetry GenAI](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
- [Langfuse](https://langfuse.com/docs)
