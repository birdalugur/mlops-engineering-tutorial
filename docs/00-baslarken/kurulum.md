---
title: "Modül 00.3 — Lab ortamı kurulumu"
description: "Linux, macOS veya WSL üzerinde Docker, uv, kind ve kubectl kurulumu."
tags: [kurulum, docker, kind]
level: giris
duration: 40 dk
---

# Lab ortamı kurulumu

Lab, "benim makinemde çalışıyor" cümlesini başkasının makinesine taşımak için vardır. Bu sayfa araçları kurar ve doktorla doğrular. Her aracın son sürümünü ezberlemezsin. Sürüm tablosu değişir, doktorun baktığı komut değişmez.

!!! abstract "Bu bölümde"
    - Python 3.11+, uv, Git, Docker
    - kubectl, Helm, kind
    - Doktorun yeşil ve sarı satırları

## Neden

Ortak bir atölyede beş kişi aynı depoyu klonladı. Üçünde Docker Desktop kapalıydı, birinde `python` hâlâ 3.9'du, birinde kind kümesi başka bir kursun adıyla çakıştı. Eğitim başlamadan ortam dağıldı. Doktor, bu dağılmayı tek ekranda toplar. Eksik aracı suçlamaz, satırına yazar.

## Kavram

Zorunlu katman dardır: Python 3.11 veya üzeri, Git, ve bu deponun bağımlılığı için uv. Docker, imaj labları için gerekir. kubectl ve Helm, küme labları için gerekir. kind, yerel küme içindir. minikube de olur. Kurs komutları kind üzerinden yazılmıştır.

Windows kullanıyorsan WSL2 içinde Linux araçlarını kur. Docker Desktop WSL entegrasyonu açıksa `docker` komutu aynı çekirdeği görür. macOS'ta Docker Desktop veya Colima yeter. Linux'ta dağıtımın paket yöneticisi veya Docker'ın resmi deposu kullanılır. Kök kullanıcıyla uzun süre çalışma. İmajlar [Modül 02](../02-temeller/docker.md) içinde root olmayan kullanıcıyla biter.

```mermaid
flowchart TB
  subgraph host ["Gelistirici makinesi"]
    P["Python ve uv"]
    D["Docker"]
  end
  D --> K["kind kontrol duzlemi"]
  K --> H["Helm release"]
  P --> L["pytest lab"]
```

Nasıl okunur? Python labı Docker beklemez. Küme labı Docker olmadan açılmaz. İki kol bağımsız ilerler, capstone'da birleşir.

![Lab bileşenleri](../assets/svg/s00-2-kapak.svg)

*Şekil. Host, Docker, kind, Helm ve servisler aynı zincirdedir.*

## Uygulama

```bash
python3 --version
uv --version
docker info
kind version
kubectl version --client
helm version --short
make doctor
```

uv yoksa Astral'ın kurulum belgesindeki tek satırlık kurulum yeter. Kurulum betiğini okumadan `curl | sh` alışkanlığı şirket makinesinde yanlış olur. Betiği indir, gözden geçir, çalıştır.

kind kümesi bu modülde boş açılabilir:

```bash
kind create cluster --name mlops --config labs/11-k8s/kind/cluster.yaml
kubectl get nodes
kind delete cluster --name mlops
```

Küme açılmazsa eğitim metni durmaz. 11. modüle not düş.

!!! warning "Sık yapılan hata"
    Şirket VPN'i imaj çekimini keserken hatayı Kubernetes'e yazmak. İkinci hata, sistem Python'una `sudo pip install` yapmaktır. uv sanal ortamı bunun için vardır.

!!! tip "Bulutta yapmak"
    Kurumsal makinede Docker yasaksa labı Codespaces benzeri bir ortama taşı. Metin ve design doc yerel kalabilir. Gizli anahtarı devcontainer'a yapıştırma.

## Kontrol

- [ ] `make doctor` zorunlu satırları tamam
- [ ] `docker info` ya çalışıyor ya da neden ertelediğimi yazdım
- [ ] kind kümesini açıp silebiliyorum veya ertelemeyi not ettim

## Daha fazlası

- [uv kurulumu](https://docs.astral.sh/uv/getting-started/installation/)
- [Docker Engine](https://docs.docker.com/engine/install/)
- [Sürüm tablosu](../ek/surum-tablosu.md)
