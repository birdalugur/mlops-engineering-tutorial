---
title: "Modül 11.2 — Helm ve Kustomize"
description: "Aynı chart'ı değer dosyasıyla, Kustomize ile ortam bazında çoğaltır."
tags: ["helm", "kustomize", "deger"]
level: ileri
duration: "25 dk"
---

# Modül 11.2 — Helm ve Kustomize

!!! abstract "Bu bölümde"

    - Stage değerinin prod'a kopyalandığı bir yayın kazasını görürsünüz.
    - Helm chart ile Kustomize overlay'in iş bölümünü yazarsınız.
    - İmaj özünü değer dosyasında sabitlersiniz.

## Neden

Prod release'i stage `values.yaml` dosyasıyla kurulur. Replika iki yerine birdir, kova adı `dev` içerir, imaj `latest` tir. Helm başarı der çünkü şablon geçerlidir. Geçerli şablon, doğru ortam demek değildir. Değer dosyası yanlış bağlanmıştır. GitOps de o yanlış dosyayı sadakatle uygular.

Chart, şablondur. Değer, ortamın farkıdır. İkisini tek dosyada eritmek, her ortam için chart'ı kopyalatır. Kopya, yama günlerinde ayrılır. Kustomize, şablonu değiştirmeden yama yapar. İkisi birlikte kullanılabilir: Helm chart'ı üretir, Kustomize özü yamar. İkisi de aynı alanı iki yerden yönetirse son uygulanan kazanır ve kaynak kaybolur.

## Kavram

Helm chart'ı `Chart.yaml`, `values.yaml` ve `templates/` ile durur. `helm install` veya GitOps `HelmRelease`, değer dosyasını şablona basar. Stage ve prod `values-stage.yaml` ve `values-prod.yaml` olarak ayrılır. İmaj özü, replika, kova adı ve kaynak isteği bu dosyalardadır. Sır, değer dosyasında düz metin durmaz. Şablon bir Secret adını referans verir.

Kustomize `kustomization.yaml` ile tabanı ve yamayı birleştirir. Overlay, ortam klasörüdür. Yeni bir alan için chart'ın tamamını fork etmek yerine bir JSON patch yeter. Chart'ı fork etmek, upstream güncellemesini sizin kopyanızda bırakır. Mümkünse upstream chart kullanılır, fark overlay'dedir.

Seçim pratiktir. Üçüncü parti uygulamanın resmi chart'ı varsa Helm ile kurulur. Kendi servisinizin az sayıda YAML'i varsa Kustomize yeter. ML yığınındaki MLflow ve MinIO resmi veya bilinen chart'larla kalkar, imaj özü değer dosyasında pinlenir. Sürüm pin'i [sürüm tablosundadır](../ek/surum-tablosu.md). `helm upgrade` öncesi `helm template` çıktısı incelenir, sürpriz kaynak üretime çıkmaz.

```mermaid
flowchart LR
  A["Chart şablonu"] --> C["Manifest"]
  B["Ortam değerleri"] --> C
  C --> D["GitOps"]
```

Nasıl okunur? Şablon ve ortam değerleri manifestte birleşir. GitOps o manifesti uygular. Değer dosyası yanlış ortama bağlanırsa GitOps de yanlış hali çeker.

![Chart'ın ürettiği nesnelerin iş eşlemesi](../assets/svg/s11-1-k8s-nesneleri.svg)

*Şekil. Şablon Deployment veya Job üretir. Değer dosyası türü değiştirmez, sayıyı ve özü değiştirir.*

## Uygulama

Küçük bir değer dosyası imajı ve replikayı ayırır. Şablon bu iki alanı `required` kılar, boş değerle release başlamaz.

```python
def deger_denetle(imaj: str, replika: int, ortam: str) -> None:
    if "latest" in imaj or "@" not in imaj and ":" not in imaj:
        raise ValueError("imaj pinli degil")
    if ortam == "prod" and replika < 2:
        raise ValueError("prod replika yetersiz")
    if ortam == "prod" and "dev" in imaj:
        raise ValueError("prod imajinda dev izi")
```

`latest` içeren imaj `ValueError` verir. Prod'da replika 1 ise release durur. Bu denetim `helm template` çıktısının üzerine de koşabilir. Asıl değer dosyası git'tedir ve GitOps doğru `-f values-prod.yaml` yolunu bağlar. Stage dosyası prod release'ine verilmez.

!!! warning "Sık yapılan hata"

    - Prod release'ine stage değer dosyasını vermek. Kova ve replika stage'den gelir. Release adı ile değer dosyasının ortamı aynı dizedir.
    - Upstream chart'ı kopyalayıp içine yama gömmek. Yama overlay'dedir, chart güncellemesi kopyayı çatallamaz.

!!! tip "Bulutta yapmak"

    Bulutun market chart'ı aynı Helm sürümüyle kurulabilir. Market chart'ının varsayılanı LoadBalancer ve açık Service olabilir. Değer dosyası bunları kapatır, kümenin ağ politikasına uyar. Chart'ın ücretli bağımlılığı varsa konsoldan okunur, bu sayfa yazmaz.

## Kontrol

- [ ] Prod release'i `values-prod.yaml` ile kurulur ve imaj `latest` içermez.
- [ ] Sır, values dosyasında düz metin değildir.
- [ ] `helm template` çıktısı, apply öncesi gözden geçirilir.

## Daha fazlası

- [Helm değerleri](https://helm.sh/docs/chart_template_guide/values_files/)
- [Kustomize](https://kubectl.docs.kubernetes.io/references/kustomize/)
