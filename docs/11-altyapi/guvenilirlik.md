---
title: "Modül 11.10 — Güvenilirlik"
description: "PDB, topology spread, yedek ve felaket kurtarmayı ML kümesinde görünür kılar."
tags: ["pdb", "yedek", "felaket-kurtarma"]
level: ileri
duration: "25 dk"
---

# Modül 11.10 — Güvenilirlik

!!! abstract "Bu bölümde"

    - Düğüm boşaltmanın tek replikalı servisi kestiğini görürsünüz.
    - PDB ve topology spread'in neyi koruduğunu yazarsınız.
    - Yedeğin aynı yerleşimde durmasını ve dönüşün denendiğini şart koşarsınız.

## Neden

Küme yükseltmesi düğümü boşaltır. Servisin tek pod'u o düğümdedir. Pod kesilir, istek 503 döner, yükseltme yeşil biter çünkü düğüm Ready'dir. PodDisruptionBudget yoktur. İkinci pod başka bir bölgede değil, aynı düğümde açılmıştır çünkü spread kuralı yoktur. Bir düğüm arızası iki kopyayı da götürür.

Yedek de benzer bir yeşil tiktir. Anlık görüntü her gece alınır, hiç geri yüklenmemiştir. State kovası silinince küme kodu durur ama hangi kaynakların ayakta olduğu unutulur. Felaket kurtarma, yedeğin varlığı değil, bir dönüşün takvimde denenmesidir.

## Kavram

PodDisruptionBudget, gönüllü kesintide ayakta kalması gereken en az pod sayısını söyler. Tek replikalı Deployment'ın PDB'si yükseltmeyi kilitleyebilir. Bu yüzden prod servis en az iki replikadır ve PDB birini ayakta tutar. Eğitim Job'u PDB ile korunmaz. Job bölünebilir olmalı ya da kesinti penceresinin dışında koşmalıdır.

Topology spread, pod'ları düğüm ve alanlara yayar. Aynı modelin iki kopyası aynı düğümde durmaz. Alan, bulutun availability zone'udur. Tek alanlı bir kümede spread düğümle sınırlıdır ve bu sınır not edilir. Spread, isteği karşılanamayan pod'u pending bırakabilir. O pending, [sorun giderme](troubleshooting.md) ağacına girer, kural sessizce silinmez.

Yedek üç parçadır: etcd veya yönetilen kontrol düzleminin yedeği, Terraform state, nesne deposundaki model baytı. Üçü de [yerleşim](avrupa-kanada.md) dersindeki bölgeyle uyumludur. Dönüş denemesi, yedeği boş bir namespace'e veya lab kümesine geri açar ve bir duman skorunun üretildiğini görür. Denenmemiş yedek, yedek sayılmaz. Hedef süreler ekip kararıdır, bu sayfa dakika uydurmaz.

```mermaid
stateDiagram-v2
  state "Sağlıklı" as saglikli
  state "Kesinti" as kesinti
  state "Geri yükleme" as geri_yukleme
  [*] --> saglikli
  saglikli --> kesinti: "düğüm boşaltma"
  kesinti --> saglikli: "PDB replika ayakta"
  saglikli --> geri_yukleme: "dönüş denemesi"
  geri_yukleme --> saglikli: "duman skor üretti"
```

Nasıl okunur? Sağlıklı hal kesintide PDB sayesinde replikayı ayakta tutar. Dönüş denemesi ayrı bir okla geri yüklemeye gider ve duman skor üretirse sağlıklıya döner. Denenmemiş yedek bu döngüye girmez.

![Kesinti sonrası ilk bakılacak yer](../assets/svg/s11-3-troubleshooting.svg)

*Şekil. PDB ihlali veya pending spread, describe ağacının pending dalına düşer.*

## Uygulama

Fonksiyon prod servis için en az iki replika ve bir PDB ister. Replika bir ise gönüllü kesinti servisi sıfırlar.

```python
def kesinti_guvenli(replika: int, pdb: bool) -> bool:
    if replika < 2:
        return False
    return pdb
```

Replika 1 ise `False` döner, PDB olsa bile tek pod kesilir. Replika 2 ve PDB varsa `True` döner. Spread kuralı bu fonksiyona ek olarak iki pod'u iki düğüme koyar. Yedek dönüşü ayrı bir takvim maddesidir ve son denemenin tarihi değer dosyasında değil, işletme kaydındadır.

!!! warning "Sık yapılan hata"

    - Tek replikalı prod serviste yükseltmeyi kesintisiz sanmak. Boşaltma o tek pod'u keser. Replika iki ve PDB vardır.
    - Anlık görüntüyü hiç geri yüklemeden yedek saymak. Dönüş denemesi duman skor üretir, aksi halde yedek kanıtı yoktur.

!!! tip "Bulutta yapmak"

    Yönetilen kontrol düzlemi etcd yedeğini kısmen devralır. State kovası ve model kovası sizin yedeğinizdir. Bölgeler arası kopya, yerleşim kararıyla aynı satırda yazılır. Depolama ücreti konsoldan okunur, hedef süre bu sayfaya rakam olarak girmez.

## Kontrol

- [ ] Prod servis en az iki replikadır ve PodDisruptionBudget vardır.
- [ ] İki kopya aynı düğümde durmaz.
- [ ] Son yedek dönüşünün tarihi ve duman skorunun geçtiği kayıtlıdır.

## Daha fazlası

- [PodDisruptionBudget](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/)
- [Pod topology spread](https://kubernetes.io/docs/concepts/scheduling-eviction/topology-spread-constraints/)
