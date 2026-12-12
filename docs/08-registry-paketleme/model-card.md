---
title: "Modül 08.5 — Model Card ve imza"
description: "Model Card, veri kartı, cosign imzası ve SBOM'u registry kaydına bağlar."
tags: ["model-card", "cosign", "sbom", "sigstore"]
level: orta
duration: "25 dk"
---

# Modül 08.5 — Model Card ve imza

!!! abstract "Bu bölümde"

    - Kartı olmayan bir champion'un sınırının nasıl kaybolduğunu görürsünüz.
    - Kart bölümlerini ve veri kartının model kartından farkını yazarsınız.
    - Cosign imzası ve SBOM'un kayda nasıl işlendiğini komutla doğrularsınız.

## Neden

Champion model çağrı merkezine konur. Kart yoktur. Ürün, skoru işten çıkarma kararına bağlar. Eğitim sahibi bunu hiç denememiştir. Dilim metrikleri çalıştırma sayfasının derinindedir, alias ekranında yoktur. Altı hafta sonra bir inceleme, modelin o kararda kullanılmaması gerektiğini sözlü olarak hatırlar. Sözlü hafıza kayıt değildir.

Aynı hafta imaj yeniden derlenir. İçerik aynı görünür, taban imajın yaması değişmiştir. SBOM (yazılım malzeme listesi) olmadığı için fark görünmez. Cosign imzası da yoktur. Küme, etiketin daha önce gördüğü dize olmasına güvenir. Kart insan sınırını, imza bayt bütünlüğünü, SBOM ise paket içeriğini sabitler. Üçü de sürümün yanındadır.

## Kavram

Model Card kısa bir kayıttır. Bölümleri amaç ve kullanıcı, eğitim verisinin kaynağı, metrik ve dilim, bilinen sınır, sahip ve iletişimdir. Sınır, modelin hangi kararda kullanılmayacağını düz cümleyle yazar. Veri kartı (Data Card) veri kümesinin toplama biçimini, lisansını ve boşluklarını anlatır. Model kartı veri kartına referans verir, veri kartının yerine geçmez. İkisi de registry sürümünün metadata alanına veya o alanın gösterdiği bir URI'ye konur. Depoda sahipsiz duran bir markdown, alias ile birlikte okunmaz.

İmza, Sigstore cosign ile anahtarsız veya kurumsal bir kimlikle atılır. Doğrulama, kümenin çekme anında veya bir kabul denetleyicisinde yapılır. İmza, kalite kapısının geçtiğini söylemez. İmza, baytın imzalandığı andan beri değişmediğini söyler. Kapı ayrıdır. SBOM, syft veya benzeri bir araçla imajdan üretilir ve cosign ile imaja iliştirilebilir. Güvenlik taraması SBOM'un üzerindeki bir iştir. Tarama kırmızıysa alias champion olmaz.

Bu sayfa hukuki bir belge şablonu değildir. Kartın cümleleri ürün sınırıdır. Denetim izi, onaylayan kimliği ve saat ile [registry](registry.md) olayında durur. Araç sürümleri [sürüm tablosu](../ek/surum-tablosu.md) içindedir.

```mermaid
flowchart LR
  A["Model Card"] --> D["Sürüm kaydı"]
  B["Cosign imzası"] --> D
  C["SBOM"] --> D
  D --> E["Champion"]
```

Nasıl okunur? Kart, imza ve SBOM aynı sürüm kaydına girer. Champion okunun tek girdisi o kayıttır. Üçünden biri eksikse ok tamamlanmaz.

![Model Card bölümlerinin yerleşimi](../assets/svg/s08-2-model-card.svg)

*Şekil. Kart, kim için eğitildiğini ve nerede kullanılmayacağını registry kaydının parçası olarak taşır.*

## Uygulama

Sözlük, boş amaç veya boş sınır ile kart üretmez. İmza komutu kart yazıldıktan sonra imaj özeline uygulanır. Komuttaki depo adı örnektir, kendi kuruluşunuzun GHCR yolunu yazarsınız.

```python
def kart_yaz(amac: str, sinir: str, sahip: str) -> dict:
    if not amac or not sinir or not sahip:
        raise ValueError("amac, sinir ve sahip zorunlu")
    return {
        "amac": amac,
        "sinir": sinir,
        "sahip": sahip,
        "veri_karti": "s3://ml-data/kart/churn-veri.json",
    }
```

Boş sınır `ValueError` verir. Dolu çağrı dört alanlı bir sözlük döner ve bu sözlük sürüm metadatasına yazılır.

```bash
cosign sign --yes ghcr.io/ornek/churn:1.4.0
cosign verify ghcr.io/ornek/churn:1.4.0
```

`verify` çıkış kodu 0 ise imza duruyordur. Çıkış kodu sıfırdan farklıysa imaj champion yapılmaz. SBOM üretimi ayrı bir adımdır ve özeti aynı metadata alanına konur. İmza, AUC eşiğinin geçtiği anlamına gelmez.

!!! warning "Sık yapılan hata"

    - Kartı wiki sayfasında bırakıp alias ekranına bağlamamak. İnceleme wiki'yi değil, sürümün metadata URI'sini açar.
    - İmzayı kalite onayı saymak. İmza baytı kilitler. Metrik kapısı ve insan onayı ayrı olaylardır.

!!! tip "Bulutta yapmak"

    Bulutun anahtar yönetimi (KMS) kurumsal cosign anahtarını tutabilir. Anahtarsız Sigstore akışı kısa ömürlü bir sertifika kullanır ve o sertifikanın günlüğü kamuya veya kurumun Rekor kopyasına yazılır. Kabul denetleyicisi imzasız imajı redder. Bölge, imaj registry'sinin bölgesidir.

## Kontrol

- [ ] Champion sürümünün metadatasında amaç, sınır ve sahip alanları doludur.
- [ ] `cosign verify` champion imajında çıkış kodu 0 döner.
- [ ] SBOM özeti aynı sürümün yanında okunur.

## Daha fazlası

- [Sigstore cosign](https://docs.sigstore.dev/cosign/overview/)
- [Model Cards makalesi](https://arxiv.org/abs/1810.03993)
