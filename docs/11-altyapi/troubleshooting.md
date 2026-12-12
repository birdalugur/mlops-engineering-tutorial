---
title: "Modül 11.9 — Sorun giderme"
description: "Pending, ImagePullBackOff ve OOMKilled için describe, log ve olay sırasını izler."
tags: ["troubleshooting", "oomkilled", "pending"]
level: ileri
duration: "25 dk"
---

# Modül 11.9 — Sorun giderme

!!! abstract "Bu bölümde"

    - Yanlış günlüğe bakıp yarım saat kaybedilen bir pod'u görürsünüz.
    - Üç sık durumun ilk komutunu ayırırsınız.
    - Olay satırını yeniden başlatmadan okumayı alışkanlık yaparsınız.

## Neden

Pod `CrashLoopBackOff` döner. Nöbetçi imajı yeniden çeker, limit artırır, düğümü boşaltır. Üçü de durumu değiştirmez. `kubectl logs --previous` açılınca süreç daha ilk satırda `MLOPS_KOVA` yok diye çıkar. Olay, konteynerin çıkış kodunu yazıyordur. Describe edilmeden yapılan her müdahale, asıl nedeni örter.

Başka bir pod `Pending` kalır. CPU yeter, GPU yetmez. Bir diğeri `ImagePullBackOff` verir çünkü etiket silinmiştir ve çekme sırrı başka namespace'tedir. Üç durum üç ilk komut ister. Aynı komutu üçünü de iyileştirmez. Görsel bu ayrımı bir poster gibi tutar.

## Kavram

İlk komut `kubectl describe pod` ve olay listesidir. Olay, zamanlayıcının, kubelet'in ve runtime'ın cümlesidir. Log, sürecin kendi çıktısıdır. İkisi farklı kaynaktır. Pending pod'da süreç hiç başlamamıştır, log boştur, olay doludur. `Insufficient` ile biten olay, isteğin havuza sığmadığını söyler. `untolerated taint` düğümün lekesine tolerans olmadığını söyler. `unbound PVC` diskin bağlanmadığını söyler.

`ImagePullBackOff` imaj adını, etiketi ve çekme sırrını sorar. Ad yanlışsa olay `not found` der. Sır yanlış namespace'teyse `unauthorized` der. `latest` bu hatayı gizler çünkü etiket bir gün var, ertesi gün yoktur. Sabit etiket veya özet, hatayı tekrar üretilebilir kılar.

`OOMKilled` limitin aşıldığını söyler. Limit artmadan restart, aynı öldürmeyi tekrarlar. Artış da ölçüsüz olmaz. Profil, gerçek tepeyi gösterir. `CrashLoopBackOff` sürecin kapandığını söyler, nedeni önceki logdadır. `--previous` bayrağı son çöken konteynerin çıktısını verir. Bu sıra labdaki bozuk pod'larda da aynıdır: describe, olay, önceki log, ancak ondan sonra manifest değişikliği.

```mermaid
flowchart LR
  A["Describe"] --> B["Olay"]
  B --> C["Pending"]
  B --> D["ImagePull"]
  B --> E["OOM veya çökme"]
  E --> F["Önceki log"]
```

Nasıl okunur? Describe olayları açar. Olay pending, imaj veya bellek dalına ayrılır. Çökme dalı önceki loga gider. Log, pending dalında boştur.

![Pod sorun giderme karar ağacı](../assets/svg/s11-3-troubleshooting.svg)

*Şekil. İlk kutu describe'dur. Durum, bir sonraki komutu seçer. Yeniden başlatma ağacın kökü değildir.*

## Uygulama

Fonksiyon durum dizesine göre ilk bakılacak yeri söyler. Bilinmeyen durum describe'da kalır, körlemesine limit artırmaz.

```python
def ilk_bakis(durum: str) -> str:
    if durum == "Pending":
        return "describe-olay"
    if durum == "ImagePullBackOff":
        return "imaj-ve-cekme-sirri"
    if durum in {"OOMKilled", "CrashLoopBackOff"}:
        return "onceki-log"
    return "describe-olay"
```

`Pending` olay ister, log değil. `ImagePullBackOff` imaj adı ve çekme sırrını ister. `OOMKilled` önceki log ve limit ister. Komutlar `kubectl describe pod` ve `kubectl logs POD --previous` şeklindedir. Manifest, bu çıktı okunmadan değiştirilmez.

!!! warning "Sık yapılan hata"

    - Pending pod'da log aramak. Süreç başlamamıştır. Olay, zamanlayıcının reddini yazar.
    - OOMKilled pod'u aynı limitle yeniden başlatmak. Limit veya istek, tepe belleğe göre güncellenmeden döngü sürer.

!!! tip "Bulutta yapmak"

    Yönetilen Kubernetes aynı olay satırlarını API'de tutar. Bulutun konsol özeti, `describe` çıktısının yerine geçmez çünkü olay cümlesini kısaltabilir. GPU pending satırı kota ekranıyla birlikte okunur. Kota artışı bu dersin uydurduğu bir bilet değildir.

## Kontrol

- [ ] Pending pod için ilk kanıt `kubectl describe` olay satırıdır.
- [ ] ImagePullBackOff için imaj özü ve çekme sırrının namespace'i kontrol edilmiştir.
- [ ] OOMKilled sonrası limit, ölçülen tepeye göre güncellenmeden pod körlemesine yeniden başlatılmaz.

## Daha fazlası

- [Pod hata durumları](https://kubernetes.io/docs/tasks/debug/debug-application/determine-reason-pod-failure/)
- [kubectl describe](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_describe/)
