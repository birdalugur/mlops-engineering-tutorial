---
title: "Modül 19.7 — Dağıtım"
description: "Agent'ı kuyruk, zaman aşımı, idempotent araç ve hız sınırıyla servis olarak çalıştırmak."
tags: [agentops, dagitim, kuyruk]
level: ileri
duration: 30 dk
---

# Modül 19.7 — Dağıtım

!!! abstract "Bu bölümde"

    - Agent'ı istek iş parçacığında sonsuza kadar tutmazsınız.
    - Her yan etkili araca idempotent anahtar yazarsınız.
    - Hız sınırını ekip ve görev türüne göre koyarsınız.

## Neden

Agent, API isteğinin içinde çalışıyordu. Bir araç dış sistemde bekleyince HTTP işçileri tükendi, RAG asistanı da cevap veremez oldu. Aynı süreç iki ürünü birden düşürdü. Kuyruk olsaydı agent görevi işçi havuzunda yürür, API kısa bir görev kimliği döndürürdü.

Yeniden deneme de ikinci bir iade açtı. Araç, aynı görev kimliğini ikinci kez yeni bir işlem sandı. Idempotent anahtar, aynı işin ikinci yan etkisini keser. Dağıtım, modeli ölçeklemekten önce bu iki sözleşmeyi kurar: kuyruk ve tek yan etki.

## Kavram

Servis, görevi kabul eder, kimlik üretir ve 202 döner. Çalışan, kuyruktan kimliği alır. İstemci kimlikle durum sorar. Durumlar kuyrukta, çalışıyor, onay bekliyor, bitti, durdu olabilir. API işçisi model döngüsüne girmez. Böylece yavaş bir agent, asistanın p95 değerini şişirmez.

Zaman aşımı iki düzeydir. Araç çağrısı kendi süresinde kesilir. Görev toplam süresi de sınırlıdır. Aşım, görevi `durdu` yapar ve açık araç sürecini sonlandırır. Sessizce arka planda süren artık süreç, gece token yakar. Süre değerleri görev türüne göre yazılır. Araştırma kısa, onaylı iade insanın dönüşüne kadar bekleyebilir ama o bekleyiş model çağrısı değildir.

Idempotent anahtar, görev kimliği ve adım numarasının birleşimidir. Araç bu anahtarı gördüyse önceki sonucu döner, yeni yan etki açmaz. Okuma araçları doğal olarak tekrar edilebilir. Yazma araçları anahtarsız yayınlanmaz. Hız sınırı, ekip başına eşzamanlı görev ve günlük token tavanıdır. Aşım, yeni görevi reddeder, çalışan görevleri yarıda kesmez.

Sürüm, agent servisinin imajı ile araç şeması sürümünü birlikte pinler. Canary, yeni şemayı küçük bir görev dilimine verir. Trajectory eval geçmeden dilim büyümez. Geri alma, önceki imaj etiketidir. Destek platformunda bu servis ayrı Deployment'tır. RAG servisi onun sağlığına bağlı değildir.

```mermaid
stateDiagram-v2
  [*] --> Kuyrukta
  Kuyrukta --> Calisiyor: "isci aldi"
  Calisiyor --> OnayBekliyor: "yan etki"
  OnayBekliyor --> Calisiyor: "sinyal"
  Calisiyor --> Bitti: "adim tavan icinde"
  Calisiyor --> Durdu: "zaman asimi"
```

Nasıl okunur? Görev kuyruktan çalışana geçer. Yan etki onay bekler. Süre aşılırsa durum durdu olur. Adımlar tavan içinde biterse durum bitti olur.

![Onay, dağıtım durum makinesinin bir halidir](../assets/svg/s19-2-tehdit.svg)

*Şekil. İnsan kutusu, çalışan servisin içinde değil, onay durumunda durur.*

## Uygulama

Kabul ucu işçi tutmaz. Kimlik üretir ve kuyruğa yazar.

```python
def kabul(ekip: str, tur: str, acik: int, tavan: int) -> dict | None:
    if acik >= tavan:
        return None
    return {"ekip": ekip, "tur": tur, "durum": "kuyrukta"}
```

`None` dönüşü 429 olur. Çalışan, `durum` kuyrukta olan kaydı alır ve `calisiyor` yapar. Yazma aracı çağrılmadan önce `gorev_id` ve `adim` anahtarı araç günlüğünde aranır. Varsa önceki sonuç dönülür. API podu ile çalışan podu ayrı kaynak limitleri taşır.

!!! warning "Sık yapılan hata"

    Agent döngüsünü HTTP isteğinin içinde çalıştırmak. Tek yavaş araç, asistan işçilerini de bitirir.

    Yazma aracını anahtarsız yeniden denemek. İkinci deneme ikinci iade açar.

!!! tip "Bulutta yapmak"

    Yönetilen kuyruk ve Kubernetes bu ayrımı kolaylaştırır. Hangi görev türünün eşzamanlı tavanı olduğu sizin kapasite kaydınızdadır.

## Kontrol

- [ ] Kabul ucu görev kimliği döndürüyor ve model çağrmıyor.
- [ ] Aynı yazma anahtarı ikinci kez yeni işlem açmıyor.
- [ ] Agent Deployment'ı RAG Deployment'ından ayrı.

## Daha fazlası

Kuyruk ve Deployment belgeleri resmi Kubernetes ve seçtiğiniz kuyruk ürünündedir.

- [Kubernetes Deployment](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
- [Temporal](https://docs.temporal.io/)
