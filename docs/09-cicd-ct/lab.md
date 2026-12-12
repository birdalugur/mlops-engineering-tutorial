---
title: "Modül 09 — Lab"
description: "Lint, test ve imaj derlemesini CI'ya, kind üzerindeki dağıtımı GitOps manifestine bağlar."
tags: ["lab", "github-actions", "argocd", "kind"]
level: orta
duration: "50 dk"
---

# Modül 09 — Lab

!!! abstract "Bu bölümde"

    - PR'da test ve dumanın, birleşmede stage manifestinin koştuğunu adlandırırsınız.
    - Repo kökünden lab işlerini derler ve kapıyı çalıştırırsınız.
    - Kind yoksa labın çekirdeğinin yine kapandığını görürsünüz.

## Neden

Lab, üç gözlemi aynı depoda ister. Bir pull request lint, birim testi ve duman metriği üretir. Yorumda AUC görünür ve eşik altı iş kırmızı biter. Ana dala birleşme, imaj özünü stage manifestine yazan bir commit üretir. Kind üzerinde Argo CD kuruluysa uygulama `Synced` olur. Kind yoksa manifest dosyasındaki öz, işin yazdığı öz ile aynıdır ve bu eşitlik labı kapatır. Bulut hesabı, GHCR itmesi ve prod environment'ı isteğe bağlıdır.

CML raporu labın ikinci gözlemidir. Rapor dosyası `auc` satırı taşır. İş, eşiğin altındaysa sıfırdan farklı çıkar. Raporun varlığı tek başına yeşil sayılmaz. Üçüncü gözlem GitOps'tur: manifest `latest` içermez, bir öz veya sabit sürüm içerir.

## Kavram

Komutlar repo kökünden çalışır. Dizin `labs/09-cicd` altındadır. İçinde workflow iskeleti, kapı betiği ve bir manifest örneği vardır. Önce derleme, sonra kapı betiği, sonra manifestte `latest` araması yapılır. Kind ve Argo CD, dördüncü adımdır. Küme yoksa ilk üç adım bitiş ölçütünü karşılar. Küme varsa `kubectl` ile uygulamanın sağlıklı olduğu görülür. Prod onayı bu labda simüle edilir: betik, `environment` adı `production` değilse prod manifest yoluna yazmaz.

Beklenen gözlem satır satırdır. `compileall` sessiz ve sıfırdır. Kapı betiği `red` ve `ok` basar. `rg` veya eşdeğer arama, manifest dizininde `latest` bulamaz. Kind adımında pod imajı, manifestteki dizeyle aynıdır. Biri saparsa GitOps turu henüz bitmemiştir ya da elle apply yapılmıştır. Elle apply labın reddettiği yoldur.

İmajı gerçekten registry'ye itmek kimlik ister. Kimlik yoksa derleme yerel kalır ve manifest örneği `ghcr.io/ornek/churn@sha256:ornek` gibi sabit bir dize taşır. Önemli olan dizenin `latest` olmaması ve kapı kırmızıysa manifest commit'inin üretilmemesidir.

```mermaid
flowchart LR
  A["CI testi"] --> B["CML raporu"]
  B --> C["Manifest özü"]
  C --> D["Kind senkron"]
```

Nasıl okunur? Test raporundan önce biter. Rapor yeşilse manifest özü yazılır. Kind senkronu en sondadır ve küme yoksa ok isteğe bağlı kalır.

![Labın pull request yorumunda aradığı rapor](../assets/svg/s09-2-cml-rapor.svg)

*Şekil. AUC satırı yorumda okunur. Eşik altı sayı, yeşil tik ile birlikte durmaz.*

## Uygulama

Gözlem: eşik altı çıkış kodu 1, eşik üstü 0, manifest `latest` taşımaz. Ağaç: [labs/09-cicd](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/09-cicd).

```python
def cikis_kodu(auc: float) -> int:
    if auc < 0.80:
        return 1
    return 0


def _demo() -> None:
    assert cikis_kodu(0.79) == 1
    assert cikis_kodu(0.86) == 0
    print("red")
    print("ok")


if __name__ == "__main__":
    _demo()
```

Repo kökünden:

```bash
python3 -m compileall -q labs/09-cicd
python3 labs/09-cicd/kapi.py
```

Beklenen gözlem: derleme sıfırla biter, betik `red` ve `ok` basar. Manifest örneğinde imaj satırı `latest` içermez. Kind kuruluysa Argo CD uygulaması `Synced` görünür ve pod imajı manifest ile aynıdır. Kurulmuyorsa ilk iki komut ve manifest incelemesi labı kapatır.

!!! warning "Sık yapılan hata"

    - Kind olmadığı için CI kapısını da başarısız saymak. Kapı ve derleme çekirdektir. Küme pekiştirmedir.
    - Manifest örneğine `latest` yazıp işi yeşil bırakmak. Arama bu etiketi bulursa lab kapanmaz.

!!! tip "Bulutta yapmak"

    Lab bulut hesabı açmadan biter. İmajı GHCR'a itmek isterseniz OIDC veya `docker login` kullanın, anahtarı workflow dosyasına yapıştırmayın. Prod environment onayı GitHub'da isteğe bağlı bir pekiştirmedir.

## Kontrol

- [ ] `compileall` ve kapı betiği sıfırla biter, 0,79 AUC çıkış kodu 1 üretir.
- [ ] Stage manifestinde imaj `latest` değildir.
- [ ] Kind varsa pod imajı manifestteki öz ile aynıdır.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/09-cicd)
- [Argo CD](https://argo-cd.readthedocs.io/en/stable/)
