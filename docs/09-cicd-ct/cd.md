---
title: "Modül 09.4 — Sürekli dağıtım"
description: "Stage'i otomatik, prod'u onaylı dağıtır ve buluta OIDC ile kısa ömürlü kimlikle çıkar."
tags: ["cd", "oidc", "environment"]
level: orta
duration: "25 dk"
---

# Modül 09.4 — Sürekli dağıtım

!!! abstract "Bu bölümde"

    - Ana dala her birleşmenin prod'a gittiği bir kazayı görürsünüz.
    - Stage ve prod kapısını environment korumasıyla ayırırsınız.
    - Statik anahtar yerine OIDC rolünü workflow'a yazarsınız.

## Neden

Ana dala birleşen her imaj, aynı işin sonunda prod kümesine apply edilir. Cuma akşamı bir duman testi yeşildir, imaj prod'a gider, önişleme sütunu eksiktir. Geri almak için kimse manifest commit'i aramaz, çalışan pod'un etiketini elle değiştirir. Ertesi sabah Argo veya başka bir kontrolcü eski manifesti yeniden uygular ve bozuk imaj geri gelir. CD'nin kapısı yoktur, kaydı da yoktur.

İkinci yara statik anahtardır. `AWS_SECRET_ACCESS_KEY` depo sırrında aylardır durur ve CI günlüğüne bir `set -x` ile düşmüştür. Anahtar prod kovasına yazabiliyordu. CD kimliği, iş bitince ölen kısa ömürlü bir belirteç olmalıdır. OIDC (OpenID Connect, işin kimliğini buluta kısa süre için tanıtan protokol) bunu sağlar.

## Kavram

CD iki ortam görür. Stage, ana dal birleşince kendiliğinden güncellenir. Prod, GitHub Environment koruması ister: zorunlu inceleyen, bekleme süresi veya her ikisi. Environment, sırrı da ayırır. Stage rolü stage kovasına, prod rolü prod kovasına bakar. Aynı rol iki kovaya yazmaz. İş, `environment: production` satırı olmadan prod sırrını okuyamaz.

OIDC'de workflow `id-token: write` izni ister. Bulut, token'ın deposunu, dalını ve environment'ını koşul olarak kontrol eder ve bir role büründürür. Uzun ömürlü anahtar üretilmez. Örnek ARN'deki hesap numarası `123456789012` bir örnektir, kuruluş kendi rolünün ARN'sini yazar. Bölge örneği `eu-central-1` dir, verinin durduğu bölge ile aynı seçilir.

CD'nin ürettiği asıl artefakt bir manifest commit'idir. İmaj özü commit'in içine yazılır. Küme bu commit'i [GitOps](gitops.md) ile çeker. CD, `kubectl apply` ile doğrudan prod'a gitmez. Stage'de bile tercih git commit'idir. Böylece stage ile prod aynı mekanizmayı kullanır, fark environment kapısıdır. Onaylayan insan, champion model için registry onayından ayrıdır. İkisi de durur. Biri modelin kalitesi, diğeri trafiğin açılmasıdır.

```mermaid
sequenceDiagram
  participant Ana as "Ana dal"
  participant CD as "CD işi"
  participant Stage as "Stage ortamı"
  participant Prod as "Prod onayı"
  Ana->>CD: "öz hazır"
  CD->>Stage: "manifest commit"
  CD->>Prod: "onay iste"
  Prod-->>CD: "kimlik ve saat"
```

Nasıl okunur? Ana dal CD'yi uyandırır. CD stage manifestini kendiliğinden yazar. Prod oku ancak onay dönüşünden sonra tamamlanır. Onay yoksa prod kutusu açık kalır.

![İtmeli CD ile GitOps çekmesinin farkı](../assets/svg/s09-3-gitops-vs-push.svg)

*Şekil. CD imajı registry'ye iter. Kümenin hali git'ten çekilir. Doğrudan apply oku prod'da durmaz.*

## Uygulama

Stage işi environment korumasızdır. Prod işi `production` environment'ına bağlıdır ve stage bitmeden başlamaz. Rol ARN'si örnektir.

=== "Bulut"

    ```yaml
    name: cd
    on:
      push:
        branches: ["main"]
    permissions:
      id-token: write
      contents: read
    jobs:
      stage:
        runs-on: ubuntu-latest
        environment: stage
        steps:
          - uses: actions/checkout@v4
          - uses: aws-actions/configure-aws-credentials@v4
            with:
              role-to-assume: arn:aws:iam::123456789012:role/github-ml-stage
              aws-region: eu-central-1
      prod:
        needs: stage
        runs-on: ubuntu-latest
        environment: production
        steps:
          - run: echo "prod manifest commit onaydan sonra"
    ```

Stage job'u birleşir birleşmez çalışır. Prod job'u GitHub'ın environment inceleyicisi onaylamadan başlamaz. Onay kaydı saat ve kullanıcı tutar. İşin içinde statik erişim anahtarı yoktur. `echo` satırı gerçek manifest commit'inin yerini tutar, lab o commit'i üretir.

!!! warning "Sık yapılan hata"

    - Prod ve stage'i aynı environment ve aynı rolle itmek. Bozuk bir ana dal commit'i prod rolünü de kullanır. Environment adları ayrıdır.
    - CD işinden `kubectl apply` ile prod'u güncellemek. Bir sonraki GitOps turu o değişikliği ezer. Değişiklik git commit'idir.

!!! tip "Bulutta yapmak"

    AWS, GCP ve Azure OIDC ile GitHub token'ını kısa ömürlü role çevirir. Koşul, depo ve environment ile sınırlanır, bütün organizasyona açılmaz. Statik anahtar varsa CD işi onu kullanmadan önce silinir. Ücret, bulutun kısa ömürlü kimlik çağrısında değil, çalışan kaynakta oluşur.

## Kontrol

- [ ] Prod job'u `environment: production` olmadan başlamaz.
- [ ] Workflow dosyasında uzun ömürlü bulut anahtarı yoktur.
- [ ] Stage güncellemesi bir git commit'idir ve imaj özünü içerir.

## Daha fazlası

- [GitHub Environments](https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment)
- [GitHub OIDC](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc)
