---
title: "Modül 11.4 — Ağ, depolama, kimlik"
description: "CSI, nesne deposu, workload identity ve NetworkPolicy ile pod'un yetkisini daraltır."
tags: ["irsa", "networkpolicy", "csi", "kimlik"]
level: ileri
duration: "25 dk"
---

# Modül 11.4 — Ağ, depolama, kimlik

!!! abstract "Bu bölümde"

    - Düğüme yapışan bir anahtarın bütün pod'lara yettiğini görürsünüz.
    - Kısa ömürlü kimliğin kova rolüne nasıl bağlandığını yazarsınız.
    - Ağ politikasının eğitim pod'unu çıkışta daralttığını kurarsınız.

## Neden

GPU düğümünün diskine bir bulut anahtarı konmuştur. Düğümdeki her pod, eğitim kovasına da prod skor kovasına da yazabilir. Biri hata ayıklamak için pod'a girer ve anahtarı çevre değişkeninde görür. Anahtar aylıktır, iptal edilince bütün düğümün işi durur. Kimlik, düğümün değil, iş yükünün olmalıdır.

Depolama tarafında model PVC'ye kopyalanır, nesne deposundaki sürüm unutulur. Pod başka düğüme düşünce disk boştur. Modelin kaynağı nesne deposudur. CSI sürücüsü, gerçekten diske ihtiyaç duyan önbellek için kullanılır, champion dosyanın tek kopyası olarak değil.

## Kavram

Workload identity, pod'un hizmet hesabını bulutta kısa ömürlü bir role bağlar. AWS'de bu bağın yaygın adı IRSA'dır. GCP ve Azure kendi iş yükü kimliğini sunar. Akış aynıdır: pod bir token alır, bulut token'ı role çevirir, rol yalnızca bir kova önekini okur. Eğitim rolü yazabilir, servis rolü okur, ikisi aynı rol değildir. Uzun ömürlü anahtar Secret olarak da kalıcı çözüm değildir. Labdaki MinIO anahtarı yerel istisnadır ve prod şablonuna kopyalanmaz.

CSI, depolama eklentisinin arayüzüdür. Block disk, dosya paylaşımı veya nesne bağlama CSI ile poda gelir. Model artefaktı için varsayılan, `storageUri` veya SDK ile nesne deposundan okumaktır. PVC, düğüm yerel önbelleği veya sıralı bir işin scratch alanıdır. İkisinin yedeği de farklıdır. Nesne deposu sürüm ve yaşam kuralı taşır. PVC anlık görüntü ister.

NetworkPolicy, pod'un kiminle konuşacağını seçer. Eğitim pod'u kova uç noktasına ve MLflow'a çıkar, bütün internete çıkmaz. Servis pod'u yalnızca Gateway'den içeri alır. Politika yoksa küme düz ağdır ve ele geçirilen bir pod her yere gider. Politika, namespace etiketine yazılır, tek tek IP listesine değil. Kimlik ve politika birlikte durur: kimlik neyi açabileceğini, politika nereye gidebileceğini söyler.

```mermaid
sequenceDiagram
  participant Pod as "Pod"
  participant Kimlik as "Bulut kimliği"
  participant Kova as "Nesne deposu"
  Pod->>Kimlik: "hizmet hesabı tokenı"
  Kimlik-->>Pod: "kısa ömürlü rol"
  Pod->>Kova: "yalnızca kendi öneki"
```

Nasıl okunur? Pod token'ı kimliğe verir, kimlik kısa ömürlü rol döner, pod kovada yalnızca kendi önekini açar. Düğüme yapışmış anahtar bu sırada yoktur.

![Kimliğin bağlandığı iş yükü nesnesi](../assets/svg/s11-1-k8s-nesneleri.svg)

*Şekil. Rol, Deployment veya Job'un hizmet hesabına yazılır, düğümün kendisine değil.*

## Uygulama

Fonksiyon, eğitim ve servis rollerinin aynı olmamasını ve düğüm anahtarının kapalı olmasını ister.

```python
def kimlik_uygun(egitim_rolu: str, servis_rolu: str, dugum_anahtari: bool) -> bool:
    if dugum_anahtari or not egitim_rolu or not servis_rolu:
        return False
    return egitim_rolu != servis_rolu
```

Düğümde anahtar varsa `False` döner. İki rol aynı dizeyse `False` döner. Ayrı roller ve anahtarsız düğüm `True` döner. NetworkPolicy bu fonksiyondan ayrıdır ve eğitim namespace'inden yalnızca kova ve MLflow çıkışına izin verir.

!!! warning "Sık yapılan hata"

    - Bulut anahtarını düğüm imajına veya her pod'un ortamına koymak. Kimlik, hizmet hesabının kısa ömürlü rolüdür.
    - Champion modeli yalnızca PVC'de tutmak. Pod düğüm değişince disk kaybolur. Kaynak nesne deposudur.

!!! tip "Bulutta yapmak"

    Üç büyük bulutun iş yükü kimliği bu akışı kendi adıyla sunar. Koşul, namespace ve hizmet hesabı ile sınırlanır, bütün kümeye açılmaz. Özel bulutta aynı akış bir OIDC sağlayıcısı ile kurulur. Anahtarın aylık ücreti değil, sızmasının maliyeti bu tasarımın gerekçesidir.

## Kontrol

- [ ] Eğitim ve servis farklı rollere sahiptir, düğümde uzun ömürlü anahtar yoktur.
- [ ] Champion artefaktı nesne deposundadır ve URI registry ile aynıdır.
- [ ] Eğitim namespace'inden çıkan trafik NetworkPolicy ile sınırlıdır.

## Daha fazlası

- [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [CSI](https://kubernetes-csi.github.io/docs/)
