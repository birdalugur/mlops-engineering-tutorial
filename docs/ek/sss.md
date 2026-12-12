---
title: "Ek-F — Sık sorulan sorular"
description: "Kurulum, dil, sürüm ve capstone hakkında kısa cevaplar."
tags: [ek]
level: giris
duration: 20 dk
---

# Sık sorulan sorular

## Neden

Aynı soru her atölyede gelir. Cevabı sayfaya yazmak, sorun kaydını gerçek hataya ayırır. Burada olmayan soru, GitHub issue'dur.

## Kavram

Kısa cevap, modülün yerine geçmez. Her cevap bir sayfaya yollar.

```mermaid
flowchart TD
  Q["Soru"] --> A["Kisa cevap"]
  A --> L["Modül"]
```

Nasıl okunur? Kutuda kalma. Link, gerekçenin olduğu yerdir.

![Lab bileşenleri](../assets/svg/s00-2-kapak.svg)

*Şekil. Kurulum sorularının çoğu bu zincirin bir halkasıdır.*

## Sorular

**Site Türkçe aramıyor gibi.** Arama kutusu Material'ın Türkçe kök bulucusunu kullanır. `dağılım` ve `eğitim` dene. Tarayıcı eklentisi sayfayı önbelleğe almış olabilir.

**GPU'm yok.** 16. modüldeki dağıtık örnek CPU ve gloo düşüncesiyle yürür. vLLM labı küçük model veya ertelenmiş GPU notu kabul eder. Capstone baseline GPU istemez.

**Windows kullanıyorum.** WSL2 içinde aynı komutlar geçerlidir. Docker Desktop WSL entegrasyonu açık olsun.

**Hukuki sayfa tavsiye mi?** Hayır. EU AI Act, KVKK ve PIPEDA sayfaları çerçeve öğretir. Karar için hukukçuya danışılır.

**Zensical neden değil?** Türkçe `I`/`İ` arama katlaması 0.1.6'da kopuk. Ayrıntı sürüm tablosunda.

**Capstone'u değiştirebilir miyim?** Evet. Sahtekârlık veya talep tahmini aynı döngüye oturur. Rubrik değişmez.

**Lab CI'da neden küme açmıyor?** Her pull request'te kind ve GPU pahalıdır ve gereksizdir. CI sözdizimi ve birim testi çalıştırır. Küme, gece veya elle açılır.

## Uygulama

```bash
make doctor
make serve
```

!!! warning "Sık yapılan hata"
    SSS'deki komutu üretimde çalıştırmak. Buradaki komutlar yereldir. İkinci hata, cevabı okuyup linkteki modülü atlamaktır.

!!! tip "Bulutta yapmak"
    Şirket SSS'i bu sayfayı iç proxy ve imaj aynasıyla genişletir. Çekirdek cevaplar aynı kalır.

## Kontrol

- [ ] Arama, GPU ve hukuk sorularının cevabını biliyorum
- [ ] CI'nın neden kind açmadığını söyleyebiliyorum
- [ ] Yeni soruyu nereye yazacağımı biliyorum

## Daha fazlası

- [Sürüm tablosu](surum-tablosu.md)
- [Katki](../00-baslarken/katki.md)
- [Sorun kaydı](https://github.com/birdalugur/mlops-engineering-tutorial/issues)
