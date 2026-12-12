---
title: "Modül 18.5 — Autoscaling"
description: "LLM replikasını CPU yerine kuyruk ve KV cache sinyaliyle ölçeklemek."
tags: [llmops, keda, autoscaling]
level: ileri
duration: 30 dk
---

# Modül 18.5 — Autoscaling

!!! abstract "Bu bölümde"

    - Ölçek sinyalini kuyruk ve KV doluluğundan alırsınız.
    - Sıfıra ölçeklemeyi soğuk başlangıç SLO'su ile birlikte yazarsınız.
    - GPU paylaşımını gürültülü komşu riskiyle sınırlarsınız.

## Neden

CPU yüzdesi düşük göründüğü için otomatik ölçekleme yeni pod açmadı. GPU belleği ve bekleme kuyruğu doluydu. Kullanıcı zaman aşımı aldı. LLM sürecinde CPU, darboğazın kendisi olmayabilir. Decode bellek bant genişliğine yaslanır. Doğru sinyal, kuyruk derinliği ve KV sayfa doluluğudur.

Gece trafiği düşünce replikalar sıfıra indi. Sabah ilk bilet on dakikalık soğuk başlangıç gördü. Sıfıra inmek maliyet için doğru olabilir. Destek SLO'su ilk dakikada cevap istiyorsa bir replika sıcak kalır veya önceden ısınmış bir önbellek podu bekler. Karar, maliyet ile ilk token süresi arasında yazılır.

## Kavram

KEDA, Kubernetes olaylarına göre ölçekleyen bir eklentidir. Ölçek nesnesi, kuyruk uzunluğu, özel metrik veya cron olabilir. LLM için metrik, bekleyen istek sayısı ve KV cache kullanım oranıdır. Eşik, 429 oranı yükselmeye başlamadan önce yeni replika isteyecek şekilde konur. Yeni replika hazır olma kapısını geçmeden trafiğe girmez. Aksi halde ölçekleme, hazır olmayan podları çoğaltır.

Scale-to-zero, isteksiz kalınca replikayı kapatmaktır. Uyanma süresi, model önbelleği sıcaksa kısalır. Soğuk indirme, gece tasarrufunu sabah SLO ihlaline çevirebilir. Destek platformunda mesai profili belliyse cron ile mesai öncesi bir replika kalkar. Mesai dışı tek sıcak replika, maliyetin alt sınırıdır.

GPU paylaşımı, bir kartı birden fazla sürece bölmektir. Küçük gömme modeli ile büyük üretim modeli aynı kartta birbirinin KV bütçesini yer. Paylaşım, ölçülmüş ve izole ise kabul edilir. İzole değilse ayrı havuz daha öngörülürdür. Gürültülü komşu, bir sürecin diğerinin TPOT'unu şişirmesidir. Bu şişme span'de görünür.

Ölçek tavanı bütçeye yazılır. Sonsuz tavan, hatalı bir istemcinin kart sayısını büyütmesidir. Tavan dolunca gateway 429 döner ve istemci geri çekilir. Geri çekilme, kullanıcıya sabit bir meşgul mesajı da olabilir. Sessiz kuyruk, temsilcinin ekranında donmuş bir bekleme olur.

```mermaid
stateDiagram-v2
  [*] --> Sicak
  Sicak --> Olcek: "kuyruk esigi"
  Olcek --> Sicak: "pod hazir"
  Sicak --> Uyku: "mesai disi"
  Uyku --> Sicak: "onceden isitma"
```

Nasıl okunur? Sıcak durum, kuyruk eşiğinde ölçek durumuna geçer ve pod hazır olunca geri döner. Mesai dışı uyku, önceden ısıtma ile yeniden sıcak olur.

![KV cache doluluğu ölçek sinyalidir](../assets/svg/s18-2-kv-cache.svg)

*Şekil. Bellek payı şişerken CPU sakin görünebilir. Ölçek kararı bu paya bakar.*

## Uygulama

Eşik işlevi, kuyruk ve KV oranını birlikte okur. İkisi de sınırın altındaysa replika artmaz.

```python
def replika_gerekli(kuyruk: int, kv_oran: float, kuyruk_esik: int = 8, kv_esik: float = 0.75) -> bool:
    return kuyruk >= kuyruk_esik or kv_oran >= kv_esik
```

KEDA ölçek nesnesi bu sözleşmenin kümedeki karşılığıdır. `kv_oran` metriği sunucunun Prometheus dışa aktarımından gelir. Hazır olma yeşil değilse yeni pod servise eklenmez. Tavan, namespace kotası ve ekip bütçesi ile aynı sayıda tutulur.

!!! warning "Sık yapılan hata"

    CPU yüzdesiyle GPU podu ölçeklemek. Sinyal, darboğazın durduğu yerden gelmez.

    Sıfıra inmeyi soğuk başlangıç süresini yazmadan açmak. Sabahın ilk bileti o süreyi yaşar.

!!! tip "Bulutta yapmak"

    Yönetilen Kubernetes ölçek nesnesini hazır verir. Hangi metriğin eşik taşıdığı ve mesai öncesi ısının kaç dakikayı SLO'dan düştüğü sizin kaydınızdadır.

## Kontrol

- [ ] Ölçek metriği kuyruk veya KV doluluğu ve eşik değerleri yazıyor.
- [ ] Hazır olmayan pod servise girmiyor.
- [ ] Sıfıra ölçek kararı, soğuk başlangıç süresiyle birlikte duruyor.

## Daha fazlası

KEDA ölçek sözleşmesi resmi belgededir.

- [KEDA](https://keda.sh/docs/latest/)
- [Kubernetes Deployment](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
