---
title: "Cheat sheet — Feast"
description: "Apply, materialize, historical ve online okuma."
tags: [ek]
level: giris
duration: 20 dk
---

# Feast kısa kart

Bu sayfa ezber kartıdır. Komutun ne işe yaradığını söyler. Bayrakların tamamını dökmez. Bayrak, sürüm tablosundaki sürüme göre değişir.

!!! abstract "Bu bölümde"
    - Beş komutun işi
    - Komutu çalıştırmadan önce bakılacak yer
    - Kartın dersin yerine geçmediği

## Neden

Nöbette sekme aramak, olayı uzatır. Kart, doğru alt komutu hatırlatır. Yanlış kümede `apply` yapmak kartın hatası değildir. Bağlamı sen seçersin. `kubectl config current-context` bu yüzden kubectl kartının öncesidir.

## Kavram

Apply, materialize, historical ve online okuma. Karttaki her satır bir yan etki taşır. `uninstall`, `destroy` ve `push` geri alınması zor olanlardır. Onları üretimde alışkanlıkla çalıştırma. Önce kuru çalıştırma veya plan vardır.

```mermaid
flowchart LR
  A["Baglam"] --> B["Plan veya test"]
  B --> C["Komut"]
  C --> D["Gozlem"]
```

Nasıl okunur? Komut, bağlam ve gözlem arasında durur. Gözlemsiz komut, kartı uygulamış sayılmaz.

![Feast komut kartı](../../assets/svg/cs-feast.svg)

*Şekil. Feast için beş komut ve Türkçe karşılığı.*

## Uygulama

Kartı kendi ortamında, üretim kimliği olmadan dene. Örnek isimler `mlops` ve `dev` olsun.

```bash
# once baglam
pwd
```

Beklenen gözlem, komutun yardım satırının açılması veya yerel bir kaynağın listelenmesidir. Yetki hatası alırsan kartı değil, kimliği düzelt.

!!! warning "Sık yapılan hata"
    Karttaki komutu üretim bağlamında kopyalamak. İkinci hata, sürüm değişince bayrağın durduğunu varsaymaktır. ` --help ` bir kez okunur.

!!! tip "Bulutta yapmak"
    Yönetilen denetim düzleminde aynı alt komutlar geçerlidir. Kimlik, kubeconfig dosyası değil, kısa ömürlü belirteçtir.

## Kontrol

- [ ] Beş komutun hangisinin yıkıcı olduğunu işaretledim
- [ ] Bağlamı komuttan önce kontrol ediyorum
- [ ] Sürüm farkını sürüm tablosuna bakarak kapatırım

## Daha fazlası

- [Sürüm tablosu](../surum-tablosu.md)
- [Cheat sheet dizini](index.md)
- [Sözlük](../sozluk.md)
