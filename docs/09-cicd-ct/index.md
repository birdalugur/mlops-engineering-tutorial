---
title: "Modül 09 — CI/CD/CT ve GitOps"
description: "Kod, veri ve model değişikliklerini test edip Git üzerinden ortama dağıtan hatları kurar."
tags: ["cicd", "gitops", "ct", "github-actions"]
level: orta
duration: "20 dk"
---

# Modül 09 — CI/CD/CT ve GitOps

!!! abstract "Bu bölümde"

    - CI, CD ve CT hatlarının neden ayrı durduğunu görürsünüz.
    - Kod, veri ve model tetikleyicisini aynı şemada okursunuz.
    - Derslerin hangi kapıyı kapattığını seçersiniz.

## Neden

Bir pull request yalnızca birim testini çalıştırır. Veri şeması aynı gün kırılır, test yeşildir çünkü teste giren dosya depodaki küçük örnektir. Gece modeli champion olur. Sabah servis yanlış sütunu sıfırlar. İkinci bir hat, imajı kümede `kubectl apply` ile iter. Kim ittiği, hangi özün gittiği ve onayın olup olmadığı git geçmişinde yoktur. Üçüncü bir cron eğitir ve registry'yi CI'dan habersiz günceller.

CI, CD ve CT aynı işin üç kapısıdır. CI (sürekli entegrasyon) değişikliği birleştirmeden önce dener. CD (sürekli dağıtım) birleşen özü ortama taşır. CT (sürekli eğitim) yeni veriyle modeli yeniden üretir. Üçü tek workflow dosyasında eritilirse her veri gelişi imaj derler, her satır değişikliği GPU yakar. Bu modül üç hattı ayırır ve GitOps ile kümenin istediği hali git'te tutar.

## Kavram

Üç tetikleyici vardır. Kod tetikleyicisi pull request ve ana daldır. Veri tetikleyicisi yeni bölüm veya şema olayıdır. Model tetikleyicisi registry'de alias hareketidir. Her tetik kendi işini açar. Kod işi lint, birim testi, veri testi, küçük örneklemle duman eğitim ve imaj derlemesi yapar. Veri işi CT grafını uyandırır. Model işi, alias challenger olunca stage'e, onaylı champion olunca prod manifestine bir commit atar.

GitOps, kümenin çekmesidir. Argo CD veya Flux, git'teki Helm veya Kustomize halini kümedeki hale yaklaştırır. İnsan veya CI, kümeye doğrudan apply etmez. Manifest git'tedir, imaj özü o manifestin içindedir. Böylece geri alma bir git revert'tür. Ayrıntı [GitOps](gitops.md) sayfasındadır. İtme modeli (push CD) hâlâ derleme işinde kullanılır: imaj registry'ye itilir. Küme ise o itilen özü git commit'i ile ister.

Dersler sırayı böler. [Farklar](farklar.md) üç hattı tanımlar. [GitHub Actions](github-actions.md) CI işini yazar. [CML](cml.md) metriği pull request yorumuna koyar. [Sürekli dağıtım](cd.md) stage ve prod kapısını, OIDC kimliğini kurar. [GitOps](gitops.md) çekme modelini çizer. [Continuous Training](ct.md) veri tetikleyicisini eğitime bağlar. [Sürümleme](release.md) kod, model ve veri numarasını ayırır. [Pipeline güvenliği](pipeline-guvenlik.md) sır, tarama ve provenance tutar. [Maliyet ve hız](maliyet-hiz.md) GPU runner'ı seyrek tutar. [Lab](lab.md) kind üzerinde döngüyü kapatır. [Kontrol listesi](kontrol-listesi.md) kanıt ister. Araç pin'i [sürüm tablosu](../ek/surum-tablosu.md) içindedir. Registry alias'ı [önceki modülden](../08-registry-paketleme/index.md) gelir.

```mermaid
flowchart LR
  A["Kod"] --> C["CI"]
  B["Veri"] --> D["CT"]
  E["Model alias"] --> F["CD"]
  C --> G["İmaj özü"]
  D --> E
  G --> F
  F --> H["Git manifesti"]
```

Nasıl okunur? Kod CI'ya, veri CT'ye, alias CD'ye gider. CI imaj özü üretir, CT yeni alias üretebilir, CD ikisini git manifestinde birleştirir. Tek kutuya üç tetik birden girmez.

![Modül 09 CI/CD/CT kapak şeridi](../assets/svg/s09-banner.svg)

*Şekil. Modül, üç tetikleyiciyi ve GitOps çekmesini aynı şeritte toplar.*

![Modül 09'un kurs haritasındaki yeri](../assets/svg/s09-konum.svg)

*Şekil. Vurgu hat bandındadır. Registry solda, serving sağda durur.*

![Kod, veri ve model tetikleyicileri](../assets/svg/s09-1-uc-tetikleyici.svg)

*Şekil. Üç tetik ayrı iş açar. Tek workflow her değişikliği taşıyamaz.*

## Uygulama

Fonksiyon, değişikliğin türüne göre hangi hattın açılacağını söyler. Tür tanımsızsa iş açılmaz.

```python
def hat_sec(tur: str) -> str:
    tablo = {"kod": "ci", "veri": "ct", "model": "cd"}
    if tur not in tablo:
        raise ValueError("tetik tanimsiz")
    return tablo[tur]
```

`hat_sec("veri")` `ct` döner. Bilinmeyen tür istisna fırlatır, böylece her olay varsayılan olarak GPU işi açmaz. Lab bu ayrımı GitHub Actions dosyalarında da tutar: https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/09-cicd

!!! warning "Sık yapılan hata"

    - Veri gelişini imaj derleyen işe bağlamak. Veri CT'yi, kod CI'yı açar. İkisi aynı runner'da GPU yakmaz.
    - Kümeye elle `kubectl apply` etmek. İstenen hâl git manifestindedir. Küme onu çeker.

!!! tip "Bulutta yapmak"

    Bulutun kendi CI ürünü de üç işi ayırabilir. OIDC ile kısa ömürlü kimlik alınır, uzun ömürlü anahtar depolanmaz. Yönetilen küme GitOps ajanını sizin adınıza kurmaz. Ajanı kind'da labda, bulutta aynı manifestle kurarsınız. Fiyat, runner dakikasından okunur, bu sayfa yazmaz.

## Kontrol

- [ ] Bir kod pull request'i duman eğitim ve imaj derlemesi çalıştırır, champion alias'ını değiştirmez.
- [ ] Yeni veri olayı CT grafını açar, imaj etiketi `latest` üretmez.
- [ ] Kümedeki imaj özü, git'teki manifest ile aynı dizgedir.

## Daha fazlası

- [GitHub Actions](https://docs.github.com/en/actions)
- [Argo CD](https://argo-cd.readthedocs.io/en/stable/)
