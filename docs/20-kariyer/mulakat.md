---
title: "Modül 20.5 — Mülakat"
description: "Sistem tasarımı, küme ve LLMOps sorularını aynı cevap çerçevesiyle yanıtlamak."
tags: [kariyer, mulakat, tasarim]
level: giris
duration: 30 dk
---

# Modül 20.5 — Mülakat

!!! abstract "Bu bölümde"

    - Cevabı sınır, tasarım, başarısızlık ve ölçü diye kurarsınız.
    - Capstone'dan somut eşik söylersiniz.
    - Bilmediğiniz aracı bildiğiniz diye kapatmazsınız.

## Neden

Aday, 'Kubernetes'te model nasıl yayınlanır' sorusuna araç listesi saydı. Görüşmeci hazır olma yoklaması bozulunca ne olacağını sorunca liste bitti. Çerçeve olsaydı cevap, trafiğin hazır poda gittiği, hazırlığın model ucuna baktığı ve geri almanın etiket değişimi olduğu cümleleriyle sürerdi.

LLM sorusunda da aynı dağılma oldu. Prompt injection duyunca yasak bir örnek anlatmaya çalıştı. Beklenen, etkinin yetkisiz araç çağrısı olduğu ve savunmanın allowlist ile şema olduğu cümlesiydi. Mülakat, exploit sahnesi değildir. Çerçeve, etki ve denetimi söylemenizi sağlar.

## Kavram

Cevap dört hareketten oluşur. Sınır: kullanıcı, gecikme, maliyet, veri bölgesi. Tasarım: iki kutu ve aralarındaki artefakt. Başarısızlık: hangi sinyal kırmızıdır ve geri alma nedir. Ölçü: hangi sayı yayını durdurur. Dört hareket, sistem tasarımında da, 'geçen sefer prod neden bozuldu' sorusunda da aynıdır.

Örnek soru bankası konularıdır, sızdırılmış sınav değildir. Destek talebinde öncelik modeli ve drift. Prompt değişince eval kapısı. RAG indeksinin bayatlaması. GPU belleği dolunca KV cache. Agent'ta yanlış araç. Her konuda capstone'dan bir dosya yolu söyleyebiliyorsanız cevap somuttur. Söyleyemiyorsanız 'bunu kurmadım, kurulsaydı eşik şöyle olurdu' cümlesi, uydurma bir kahramanlıktan iyidir.

Kubernetes ve Docker soruları nesne ve imaj düzeyindedir. İmaj digest'i, hazır olma, kaynak isteği, sırların ortam dosyasında durmaması. MLOps senaryosu, eğitim ve sunum çarpıklığı, canary ve geri almadır. LLMOps senaryosu, faithfulness ile context recall'un farklı kök nedenleridir. Güvenlik sorusunda saldırı metni yazmazsınız. Kanal ayırma, maske ve onay dersiniz.

Tempo, soruyu bitirmeden çözüme atlamamaktır. Bir dakika sınırı netleştirmek, cevabı kısaltmaz. Yazılı prova, iki senaryoyu bu dört hareketle bir sayfaya sığdırır. Sayfa, laboratuvarın çıktısıdır. Ezber paragraf, takip sorusunda dağılır.

```mermaid
sequenceDiagram
  participant Soru as "Soru"
  participant Sinir as "Sinir"
  participant Tasarim as "Tasarim"
  participant Olcu as "Olcu"
  Soru->>Sinir: "Kullanici ve butce"
  Sinir->>Tasarim: "Iki kutu"
  Tasarim->>Olcu: "Esik ve geri alma"
```

Nasıl okunur? Soru önce sınıra gider. Sınır iki kutuluk tasarımı belirler. Ölçü, eşiği ve geri almayı sonda bağlar.

![Araç çubukları, sorunun kelime dağarcığıdır](../assets/svg/s20-3-arac-talebi.svg)

*Şekil. Çubuklar müfredat önceliğidir. Cevapta her çubuğu saymak zorunda değilsiniz.*

## Uygulama

Prova sayfası dört alan ister.

```python
def prova(soru: str, sinir: str, tasarim: str, olcu: str) -> dict:
    return {"soru": soru, "sinir": sinir, "tasarim": tasarim, "olcu": olcu}
```

İki soru yeter. Biri öncelik modeli ve drift, diğeri prompt eval kapısı. `olcu` alanı bir sayı ve bir geri alma cümlesi taşır. Sayı capstone raporundan gelir. Raporda yoksa alan 'henüz ölçülmedi' der.

!!! warning "Sık yapılan hata"

    Araç listesini cevap sanmak. Liste, başarısızlık ve eşiği söylemez.

    Güvenlik sorusunda zararlı prompt ezberi anlatmak. Etki ve savunma deseni yeterlidir.

!!! tip "Bulutta yapmak"

    Prova bir arkadaşla veya ses kaydıyla yapılır. Görüşme platformu bu hazırlığın konusu değildir. Metin, depodaki prova dosyasıdır.

## Kontrol

- [ ] İki soruyu sınır, tasarım, başarısızlık ve ölçü diye yazdım.
- [ ] En az bir sayıda capstone raporu var veya ölçülmedi diye dürüstçe yazıyor.
- [ ] Güvenlik cevabımda saldırı metni yok, allowlist ve şema var.

## Daha fazlası

Soru bankası bu kursun konularıdır. Güncel ilan, hangi konunun öne çıkacağını söyler.

- [Kubernetes Deployment](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
