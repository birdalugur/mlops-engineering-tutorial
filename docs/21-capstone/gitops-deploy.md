---
title: "Modül 21.6 — GitOps yayın"
description: "Öncelik modelini kümede GitOps ve canary ile yayınlamak."
tags: [capstone, gitops, canary]
level: ileri
duration: 35 dk
---

# Modül 21.6 — GitOps yayın

!!! abstract "Bu bölümde"

    - İstenen durumu Git'teki manifesto yaparsınız.
    - Canary dilimini eval geçmeden büyütmezsiniz.
    - Geri almayı önceki takma ada bağlarsınız.

## Neden

Yeni model kümede elle yayınlandı. Ertesi gün F1 dilimi düştü, kimse hangi manifestonun çalıştığını gösteremedi. Git'te duran kopya ile kümedeki kopya ayrışmıştı. GitOps, kümenin Git'i izlemesidir. Elle yapılan değişiklik bir sonraki eşitlemede geri gelir veya alarm olur.

Canary de yoktu. Yüzde yüz trafik yeni sürüme gitti. Küçük dilim olsaydı kritik sınıfın hatırlaması bir saatte görülür, takma ad geri alınırdı. M4 taşı bu disiplindir.

## Kavram

Manifesto, model sürümü, imaj digest'i ve trafik ağırlığını yazar. KServe veya eşdeğer bir servis bu manifestoyu skor uçuna çevirir. Hazır olma, modelin yüklenmiş olmasına bakar. Hazır olmayan sürüm trafik almaz. Klasik yol GPU istemez. Onu LLM havuzuna koymak M5 kapasitesini kirletir.

Canary, ağırlığın küçük bir yüzdesidir. Yüzde, hata ve dilim metriği eşiğin üstündeyken artar. Artış da Git commit'idir. Konsoldan çevrilen yüzde, istenen durumu bozar. RAG servisi bu canary'nin parçası olmak zorunda değildir. Onun yayını M5'te, kendi eval'iyle yürür.

Geri alma, önceki sürümün takma adını gösteren bir commit'tir. Silinen replica geri alma sayılmaz. Olay notu, neden dönüldüğünü bir cümle yazar. Bu cümle tatbikatın da malzemesidir.

İki yolun servis adı ayrıdır. Bilet API'si ikisini de çağırır ve kaydı birleştirir. Birinin 5xx dönmesi diğerinin skorunu gizlemez. API, başarısız yolu `yok` diye işaretler.

Eşitleme denetleyicisi, kümedeki elle değişikliği bir sonraki turda manifesto değerine çeker veya farkı alarm eder. Alarmı bir kez üretmek, M4 kanıtına yazılır. Canary yüzdesi de manifestodadır. Yüzdeyi kubectl ile çevirip commit etmemek, bir sonraki turda eski yüzdeye döner ve trafik sıçrar. Bu sıçrama, tatbikatın istenmeyen halidir. İstenen tatbikat, commit ile yüzdeyi düşürmektir. RAG servisinin Deployment'ı aynı repoda ayrı dizindedir ve bu canary yüzdesini miras almaz. Aksi halde eval'i kırmızı bir prompt, skor yolunun ağırlığını da değiştirir.

```mermaid
sequenceDiagram
  participant Git as "Manifesto"
  participant Kum as "Kume"
  participant Can as "Canary"
  participant Api as "Bilet API"
  Git->>Kum: "Esitle"
  Kum->>Can: "Kucuk agirlik"
  Can-->>Api: "Metrik esikte"
  Api->>Git: "Agirlik commit'i"
```

Nasıl okunur? Manifesto kümeyle eşitlenir, canary küçük ağırlık alır. Metrik eşikteyse ağırlık artışı yeni bir commit olur. API bu sürümü çağırır.

![Yayın, mimarideki sınıflandırma kutusunun canlı halidir](../assets/svg/s21-1-referans-mimari.svg)

*Şekil. KServe kutusu, Git'teki sürümle aynı digest'i taşır.*

## Uygulama

Ağırlık, metrik geçmeden büyümez.

```python
def agirlik(onceki: int, metrik_gecti: bool) -> int:
    if not metrik_gecti:
        return onceki
    return min(100, onceki + 10)
```

Artış on puandır ve üst sınır yüzdür. `metrik_gecti` yanlışsa ağırlık yerinde kalır. Commit mesajı model sürümünü yazar. RAG manifesto ayrı dizindedir ve bu işlevi paylaşmaz.

!!! warning "Sık yapılan hata"

    Kümede elle sürüm değiştirmek. Bir sonraki eşitleme veya kayıp bir manifesto sizi şaşırtır.

    Canary metriği yeşil olmadan yüzde yüze çıkmak. Küçük dilim, tam trafiğin provasıdır.

!!! tip "Bulutta yapmak"

    Yönetilen Kubernetes ve bir GitOps denetleyicisi eşitlemeyi üstlenir. Ağırlık kuralı sizin commit'inizdedir.

## Kontrol

- [ ] Çalışan sürümün digest'i Git manifestosuyla aynı.
- [ ] Canary ağırlığı metrik geçmeden artmıyor.
- [ ] Geri alma bir commit ile önceki takma ada dönüyor.

## Daha fazlası

KServe ve GitOps tanımları resmi belgelerdedir.

- [KServe](https://kserve.github.io/website/latest/)
- [OpenGitOps](https://opengitops.dev/)
