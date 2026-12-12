---
title: "Ek-B — Cheat sheet'ler"
description: "Docker, kubectl, Helm, Git, MLflow, Feast, DVC, Airflow, Terraform ve vLLM kartları."
tags: [ek]
level: giris
duration: 20 dk
---

# Cheat sheet'ler

On kart, nöbet ve lab için kısa komut hafızasıdır. Her kart bir SVG poster ve beş satırlık açıklama taşır. Poster `make visuals` ile yeniden üretilir.

!!! abstract "Bu bölümde"
    - Hangi kartın hangi modüle ait olduğu
    - Yıkıcı komutların neden ayrı durduğu
    - Kartı ders gibi okumama

## Neden

Uzun modül, komutun yerini unutturur. Kart, modülün yerine geçmez. Modül nedeni anlatır. Kart, nedeni bildikten sonra eli hızlandırır. Nedeni bilmeden kart koşturmak, yanlış kümede release siler.

## Kavram

Kartlar iki gruptadır. Yerel geliştirme: Git, Docker, DVC. Küme ve yayın: kubectl, Helm, Terraform, Airflow. Model ve servis: MLflow, Feast, vLLM. Grup, öğrenme yoluyla hizalanır. Hızlı yol ilk ve üçüncü gruptan birer kart seçer. Tam yol onunu da bir kez çalıştırır.

```mermaid
flowchart LR
  A["Yerel"] --> B["Kume"]
  B --> C["Model servisi"]
```

Nasıl okunur? Soldan sağa yetki ve yıkıcılık artar. Terraform destroy, Docker build'den daha pahalı bir hatadır.

![Docker kartı](../../assets/svg/cs-docker.svg)

*Şekil. Kartların yerleşimi aynıdır. Komut solda, iş sağdadır.*

## Kartlar

- [Docker](docker.md) — İmaj katmanı, Compose ve root olmayan kullanıcı.
- [kubectl](kubectl.md) — Pod durumu, olay ve yayın ilerlemesi.
- [Helm](helm.md) — Kur, şablonla bas, geçmişe bak, kaldır.
- [Git](git.md) — Kısa dal, parça parça sahne, sık birleşme.
- [MLflow](mlflow.md) — Sunucu, run, metrik ve model kaydı.
- [Feast](feast.md) — Apply, materialize, historical ve online okuma.
- [DVC](dvc.md) — Veriyi izle, uzağa it, yerine çek.
- [Airflow](airflow.md) — DAG listesi, tek görev testi, TaskFlow.
- [Terraform](terraform.md) — Biçim, plan dosyası, apply, destroy.
- [vLLM](vllm.md) — OpenAI uyumlu sunucu, bağlam uzunluğu, TTFT.

## Uygulama

Bir kart seç ve komutun yardımını aç. Çıktıyı ezberleme. Hangi alt komutun yazma yaptığını işaretle.

```bash
docker --help
```

!!! warning "Sık yapılan hata"
    Kartı üretim runbook'u sanmak. Runbook belirti, etki ve geri alma içerir. Kart içermez. İkinci hata, SVG'yi elle çevirip betiği unutmaktır.

!!! tip "Bulutta yapmak"
    Aynı kartlar bir bastion veya Cloud Shell içinde de geçerlidir. Kimlik dosyasını dizüstüne indirme.

## Kontrol

- [ ] On kartın grubunu söyleyebiliyorum
- [ ] Bir yıkıcı komut adlandırdım
- [ ] Kart ile runbook farkını biliyorum

## Daha fazlası

- [Runbook şablonu](https://github.com/birdalugur/mlops-engineering-tutorial/blob/main/templates/runbook.md)
- [Sürüm tablosu](../surum-tablosu.md)
- [Modül 02](../../02-temeller/index.md)
