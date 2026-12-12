---
title: "Modül 11.5 — Altyapı olarak kod"
description: "Terraform veya OpenTofu ile küme ve kovayı kurar, state'i uzakta kilitler."
tags: ["terraform", "opentofu", "crossplane"]
level: ileri
duration: "25 dk"
---

# Modül 11.5 — Altyapı olarak kod

!!! abstract "Bu bölümde"

    - Laptop'taki state yüzünden tekrar kurulamayan bir kümeyi görürsünüz.
    - Plan, apply ve destroy akışını ortam bazında yazarsınız.
    - Pulumi ve Crossplane'in nerede devreye girdiğini kısaca koyarsınız.

## Neden

Küme konsoldan tıklanarak açılmıştır. Node pool, kova ve rol ekran görüntüsündedir. Altı ay sonra aynı kümeyi stage için açmak gerekir. Tıklama sırası hatırlanmaz, rol eksik kalır, eğitim kovaya yazamaz. Başka bir ekip Terraform kullanır ama `terraform.tfstate` git'e girmiştir. State'in içinde bir bağlantı dizesi vardır. Depoyu okuyan herkes dizeyi görür. İki kaza da kodun ve state'in yerini karıştırmaktır.

Altyapı olarak kod, kümeyi ve kovayı tekrar üretilebilir kılar. State, o üretimin hafızasıdır ve sır gibi uzakta durur. Plan, değişikliği gösterir. Apply, planı uygular. Destroy, labın temizliğidir ve prod'da korumasız çalışmaz.

## Kavram

Terraform ve OpenTofu aynı dili konuşur. Modül, tekrar kullanılan bir birimdir: ağ, küme, kova, rol. Ortam, ayrı bir state anahtarıdır. Dev state ile prod state aynı dosyada durmaz. Uzak state bir kova ve bir kilittir. Kilit, iki apply'ın aynı anda yazmasını keser. State git'e konmaz.

Akış sabittir. `fmt` ve `validate` yerelde biter. `plan` çıktısı pull request'e yapışır. `apply` ancak ana dalda ve ortam kimliğiyle çalışır. Prod apply, CD dersindeki environment onayına benzer bir kapı ister. `destroy` lab ve dev için serbesttir, prod için ayrı bir yetki ve yazılı bir penceredir. Kaynak silinince model baytı da silinebilir. Destroy öncesi yedek notu [güvenilirlik](guvenilirlik.md) maddesindedir.

Pulumi, aynı kaynakları genel bir programlama diliyle yazar. Crossplane, kaynakları Kubernetes özel nesnesi yapar ve GitOps ile birleşir. Üçü birden aynı kovayı yönetirse son yazan kazanır. Bu modülün labı Terraform veya OpenTofu seçer. Bulut hesabı yoksa yerel bir sözdizimi denetimi ve kind yeter, apply isteğe bağlıdır. Sürüm pin'i [sürüm tablosundadır](../ek/surum-tablosu.md).

```mermaid
flowchart LR
  A["Modül"] --> B["Plan"]
  B --> C["İnceleme"]
  C --> D["Apply"]
  D --> E["Uzak state"]
```

Nasıl okunur? Modül plan üretir, inceleme planı görür, apply state'i günceller. State kutusu git deposu değildir. İnceleme atlanırsa apply oku prod'da çizilmez.

![Açık kaynak ve bulut kaynaklarının eşlemesi](../assets/svg/s11-2-bulut-matris.svg)

*Şekil. Aynı modül, sağlayıcı değişince kova ve küme adını değiştirir, akış aynı kalır.*

## Uygulama

Örnek, bir namespace kaynağını Kubernetes sağlayıcısıyla tanımlar. Gerçek küme modülü daha büyüktür. Örnek, state'in kodun yanında durmadığını hatırlatır.

=== "Yerel"

    ```hcl
    resource "kubernetes_namespace_v1" "ml" {
      metadata {
        name = "ml"
      }
    }
    ```

`terraform fmt` ve `terraform validate` sözdizimini kontrol eder. `plan` bu namespace'i yaratacağını söyler. Apply, labda kind kubeconfig ile çalışır. Prod state uzak kilitte durur. Aynı kaynak Crossplane `Object` veya Pulumi programında da yazılırsa Terraform ile birlikte yönetilmez.

!!! warning "Sık yapılan hata"

    - State dosyasını depoya eklemek. State kimlik ve bağlantı dizesi taşır. Uzak state ve kilit kullanılır.
    - Dev ve prod'u tek state'te birleştirmek. Bir destroy iki ortamı da siler. State anahtarı ortam başınadır.

!!! tip "Bulutta yapmak"

    Uzak state, bulutun nesne deposu ve kilit tablosunda durur. Apply kimliği OIDC ile kısa ömürlüdür, state kovasına yazan uzun ömürlü anahtar CI'da tutulmaz. Sağlayıcı ücreti konsoldan okunur. Bu sayfa bir lisans bedeli yazmaz.

## Kontrol

- [ ] Küme, kova ve rol kodda tanımlıdır, `plan` pull request'te görünür.
- [ ] State git'te yoktur ve prod apply kilitlidir.
- [ ] Labın destroy komutu prod state anahtarına işaret etmez.

## Daha fazlası

- [Terraform state](https://developer.hashicorp.com/terraform/language/state)
- [OpenTofu](https://opentofu.org/docs/intro/)
