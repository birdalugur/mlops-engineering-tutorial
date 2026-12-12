---
title: "Modül 09.8 — Pipeline güvenliği"
description: "Sır, en az yetki, bağımlılık taraması ve provenance ile CI işini daraltır."
tags: ["guvenlik", "trivy", "oidc", "slsa"]
level: orta
duration: "25 dk"
---

# Modül 09.8 — Pipeline güvenliği

!!! abstract "Bu bölümde"

    - Günlüğe düşen bir bulut anahtarının nelere yettiğini görürsünüz.
    - Trivy, pip-audit ve en az yetkiyi işe bağlarsınız.
    - SLSA çerçevesinde provenance'ın neyi kanıtladığını adlandırırsınız.

## Neden

Bir pull request, bağımlılık kurarken `set -x` açık bir betik çalıştırır. Betik ortamı basar. `AWS_SECRET_ACCESS_KEY` iş günlüğünde düz metindir. Anahtar prod kovasına yazabildiği için logu gören herkes modeli değiştirebilir. İkinci olay bir action pin'idir. Action, `v1` dalındadır ve dalın ucu gece değişir. CI, incelediğiniz kodu değil, dalın yeni ucunu çalıştırır.

Pipeline güvenliği, model kartından önce gelen kapıdır. Sır kısa ömürlüdür, izin dardır, bağımlılık taranır, üretilen imajın hangi işten çıktığı provenance (üretim tanıklığı) ile yazılır. SLSA bu tanıklığın çerçevesidir. Bu sayfa bir seviye numarası dayatmaz. Tanıklığın üretilmesini ve imzasız, taramasız imajın champion olmamasını ister.

## Kavram

En az yetki, workflow `permissions` bloğudur. CI okur. Yorum yazan iş yalnızca pull request yazar. CD `id-token: write` ile OIDC ister, statik anahtar istemez. Üçüncü parti action commit özüne sabitlenir. Fork'tan gelen pull request, sırlara erişen işi çalıştırmaz. `pull_request_target` ile sır okumak, fork koduna sırrı açar. Bu olay türü, güvenilmeyen kodla aynı workflow'da kullanılmaz.

Tarama iki katmandır. `pip-audit` Python kilidindeki bilinen açıklıkları arar. Trivy imaj katmanını ve bağımlılığı tarar. Kırmızı tarama, işin çıkış kodunu bozar ve imaj itilmez. İstisna, süre ve gerekçe ile kayıt altına alınır, sessizce `|| true` ile yutulmaz. SBOM, taramanın girdi listesidir ve registry sürümüne [imza dersindeki](../08-registry-paketleme/model-card.md) gibi bağlanır.

Provenance, işin hangi depo, hangi commit ve hangi workflow'dan imaj ürettiğini imzalı bir dosyada tutar. SLSA bu dosyanın nasıl üretileceğini tanımlar. Doğrulama, kümenin kabul anında yapılır. Provenance, modelin AUC'sini kanıtlamaz. Kaynağın izini kanıtlar. İkisi de champion öncesinde durur. Kurs pin'leri [sürüm tablosundadır](../ek/surum-tablosu.md).

```mermaid
flowchart LR
  A["Dar izin"] --> D["İmaj"]
  B["pip-audit"] --> D
  C["Trivy"] --> D
  D --> E["Provenance"]
  E --> F["Kabul"]
```

Nasıl okunur? İzin, Python taraması ve imaj taraması imaj kutusunda birleşir. Provenance o imaja eklenir. Kabul, provenance olmadan champion'a geçmez.

![Güvenlik kapısının üç tetikte de durması](../assets/svg/s09-1-uc-tetikleyici.svg)

*Şekil. Kod, veri ve model işlerinin üçü de dar izin ve tarama olmadan champion üretmez.*

## Uygulama

Fonksiyon tarama bulgularını ve izin genişliğini birlikte reddeder. `|| true` bu fonksiyonda yoktur. Boş bulgu ve dar izin birlikte geçiş ister.

```python
def yayin_izinli(bulgu: int, id_token: bool, statik_anahtar: bool) -> bool:
    if bulgu > 0 or statik_anahtar or not id_token:
        return False
    return True
```

Bir bulgu, statik anahtar veya eksik OIDC `False` döndürür ve itme adımı çalışmaz. Üçü de temizse `True` döner, provenance dosyası imajla birlikte yazılır. Trivy ve pip-audit komutları lab işinde bu fonksiyona bulgu sayısı verir. Sıfırdan büyük sayı kırmızıdır.

!!! warning "Sık yapılan hata"

    - Tarama komutunun sonuna `|| true` eklemek. Bulgu işi yeşil bitirir. Bulgu sayısı sıfır değilse çıkış kodu bozulur.
    - Fork pull request'inde `pull_request_target` ile sır okumak. Güvenilmeyen kod, sırın olduğu ortamda çalışmış olur.

!!! tip "Bulutta yapmak"

    Bulutun gizli yöneticisi, CI'ya statik anahtar vermek için kullanılmaz. OIDC rolü yeter. KMS ile imzalanan provenance, kabul denetleyicisinin güvendiği kimliktir. Tarama hizmetinin fiyatı konsoldan okunur. Bu sayfa bir ürün lisansı yazmaz.

## Kontrol

- [ ] Workflow dosyasında statik bulut anahtarı ve `|| true` ile yutulan tarama yoktur.
- [ ] Trivy veya pip-audit bulgusu sıfırdan büyükken imaj itilmez.
- [ ] Üretilen imajın provenance dosyası depo, commit ve workflow adını taşır.

## Daha fazlası

- [SLSA](https://slsa.dev/spec/latest/)
- [Trivy](https://trivy.dev/docs/latest/)
