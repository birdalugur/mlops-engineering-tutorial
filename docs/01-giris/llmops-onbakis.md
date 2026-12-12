---
title: "Modül 01.8 — LLMOps ön bakış"
description: "LLM sisteminde değişen ölçü, artefakt ve maliyet. Döngü aynı kalır."
tags: [llmops, onbakis]
level: giris
duration: 25 dk
---

# LLMOps ön bakış

LLMOps, MLOps'un iptali değildir. Aynı döngüye yeni artefaktlar ekler: prompt, indeks, eval seti, token bütçesi ve guardrail. Model ağırlığı her zaman senin eğittiğin dosya olmayabilir. Yine de sürüm, test, yayın ve izleme durur.

!!! abstract "Bu bölümde"
    - Ne değişti: ölçü belirsizliği, maliyet, prompt
    - Ne değişmedi: kapı, iz, geri alma
    - Bu kursun 17-19. modüllerine köprü

## Neden

Bir ekip, klasik modeli registry'ye koyup LLM özelliğini bir ortam değişkenindeki prompt ile çıkardı. Prompt değişince CI yeşil kaldı. Müşteri, uydurma iade politikası gördü. Eksik olan eval kapısıydı. F1 yoktu. Faithfulness vardı ve ölçülmüyordu.

## Kavram

Klasik modelde artefakt ağırlıktır. LLM uygulamasında artefakt prompt, geri getirici ayarı ve bazen adaptördür. Ölçü tek sayıda uzlaşmaz. Eval seti, insan notu ve LLM-as-a-judge birlikte okunur. Maliyet, istek başına token ve gecikmedir. Önceden GPU saatiydi. Belirsizlik yüksektir. Aynı prompt iki kez aynı cümleyi vermeyebilir. Bu yüzden regresyon seti, tek örneğin değil, bir dilimin üstündedir.

Guardrails, girdi ve çıktı kapısıdır. Prompt injection kavramı, aracın yetkisini modelin niyetinden ayırmanı söyler. Ayrıntı ve savunma deseni 17 ve 19. modüllerde, exploit tarif olmadan anlatılır.

```mermaid
flowchart LR
  A["Prompt surumu"] --> B["Eval kapisi"]
  B --> C["Gateway"]
  C --> D["Iz ve maliyet"]
  D --> A
```

Nasıl okunur? Prompt, eval'den geçmeden gateway'e çıkmaz. İz, bir sonraki prompt değişikliğinin girdisidir.

![MLOps ve LLMOps](../assets/svg/s17-2-mlops-llmops.svg)

*Şekil. Döngü aynı, artefakt ve ölçü değişir.*

## Uygulama

Köprü cümlelerini yaz:

```text
Klasik artefakt: oncelik modeli, alias champion
LLM artefakt: yardim maddesi indeksi ve sistem prompt surumu
Klasik kapi: F1 dilimi
LLM kapi: faithfulness esigi
Ortak: geri alma, butce, runbook
```

Capstone bu iki satırı aynı olay kaydında birleştirir. Önce klasik kapıyı kur. LLM kapısı onun yanına gelir.

!!! warning "Sık yapılan hata"
    Prompt'u kod sanmayıp incelemesiz değiştirmek. İkinci hata, judge modelin skorunu tek başına yayın kararı yapmaktır. Judge da bir modeldir ve sapar.

!!! tip "Bulutta yapmak"
    Üçüncü parti API, ağırlığı senden saklar. Sürüm yine vardır: model adı, tarih ve prompt karması. Veri yerleşimi, API seçimini Avrupa ve Kanada'da kısıtlar. Ayrıntı [Modül 18](../18-llmops-altyapi/veri-egemenligi.md) içindedir.

## Kontrol

- [ ] Değişen ve değişmeyen üç şeyi sayabiliyorum
- [ ] Prompt'un neden sürümlendiğini bir olayla anlatıyorum
- [ ] Eval kapısının F1'in yerine geçtiği yeri biliyorum

## Daha fazlası

- [LLMOps uygulama](../17-llmops-uygulama/index.md)
- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Sözlük](../ek/sozluk.md)
