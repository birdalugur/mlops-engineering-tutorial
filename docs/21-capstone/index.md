---
title: "Modül 21 — Capstone"
description: "Destek Talepleri Zekâ Platformunu klasik öncelik modeli ve RAG asistanıyla uçtan uca kurmak."
tags: [capstone, mlops, rag]
level: ileri
duration: 40 dk
---

# Modül 21 — Capstone

!!! abstract "Bu bölümde"

    - İki ürünü tek platformda yan yana tanımlarsınız.
    - Kilometre taşlarını modüllere bağlarsınız.
    - Rubriği beş eşit eksen ve seksen puan eşiğiyle okursunuz.

## Neden

Destek kuyruğu iki ayrı acı taşıyordu. Öncelik yanlış sıralanınca kritik bilet bekliyordu. Politika cevabı bayatlayınca temsilci yanlış süre söylüyordu. İkisini tek sohbet kutusuna gömmek, hangi hatanın hangi artefakta ait olduğunu sildi. Capstone bu yüzden iki yolu açık tutar.

Destek Talepleri Zekâ Platformu, kursun ortak ürünüdür. Klasik yol, talep önceliğini sınıflandırır. RAG yolu, bilgi tabanı üzerinde kaynaklı cevap verir. İkisi aynı bilete yazabilir, aynı registry ve aynı GitOps düzenini kullanır, ölçüleri ayrıdır. Tamamlanma, rubrikte en az seksen puandır. Beş eksen eşit ağırlıktadır.

## Kavram

Klasik yol tabular ve metin özellikleriyle öncelik sınıfı üretir: düşük, orta, yüksek, kritik. İsterseniz çözüm süresi tahmini ayrı bir model olarak aynı hatta durur, aynı F1 kapısının yerine geçmez. Feature Store, eğitim ve sunumun aynı tanımı okuduğu depodur. Drift, canlı dağılımın kaymasıdır. Canary Deployment, trafiğin küçük dilimine yeni sürümü vermektir.

RAG yolu politika ve runbook parçalarından cevap üretir. Eval kapısı faithfulness ve context recall ister. Gateway token bütçesini tutar. vLLM 0.35.0 kendi barındırılan uç için pinlenen sürümdür. MLflow 3.18.1 prompt ve eval kaydı için pinlenen sürümdür. Ayrıntı sürüm tablosundadır. Agent, ancak ADR gerekçe gösterirse eklenir. Eklenmezse güvenlik ekseni iş akışı ve guardrails ile puanlanır.

Kilometre taşları şekildedir. M1 tasarım ve ADR. M2 veri kalitesi. M3 model ve registry. M4 yayın ve canary. M5 RAG ve eval. Taş atlanmaz. Zayıf taş rubrikte görünür. Referans mimari, bilet verisini DVC ile, özelliği Feast ile, sınıflandırmayı KServe ile, bilgi tabanını pgvector ile, asistanı gateway ile gösterir. İki ürün, tek registry, tek izleme, tek GitOps.

Pano dört kutu ister: klasik yolun p95 değeri, dilim F1, PSI ve token bütçesi. Şekildeki seksen milisaniye klasik skor yolu içindir. RAG ilk token süresi ayrı bir SLO'dur. Tatbikat, bu kutulardan bir alarmı gerçekten üretir. Anlatı, demo ile panonun aynı sayıyı söylemesidir.

```mermaid
flowchart LR
  A["Bilet"] --> B["Oncelik modeli"]
  A --> C["RAG asistan"]
  B --> D["Kayit"]
  C --> D
  D --> E["Pano"]
```

Nasıl okunur? Aynı bilet iki yola ayrılır. Öncelik modeli ve RAG asistanı ortak kayıtta buluşur. Pano iki yolun ölçüsünü yan yana gösterir.

![Modül 21 kapak görseli: Capstone](../assets/svg/s21-banner.svg)

*Şekil. Modül, uçtan uca destek zekâ platformunu kapsar.*

![Modül 21'in kurs haritasındaki yeri](../assets/svg/s21-konum.svg)

*Şekil. Capstone, önceki modüllerin kanıtını tek sistemde toplar.*

![Capstone referans mimarisi](../assets/svg/s21-1-referans-mimari.svg)

*Şekil. Klasik model ve RAG aynı platformdadır. İki ürün, tek registry, tek izleme, tek GitOps.*

## Uygulama

İki yolun kimliği aynı bilette durur, skorları karışmaz.

```python
def bilet_kaydi(bilet: str, oncelik: str, rag_durum: str) -> dict:
    return {"bilet": bilet, "oncelik": oncelik, "rag": rag_durum}
```

`oncelik` dört sınıftan biridir. `rag` değeri `kaynakli` veya `ret` olur. İkisi tek alana sıkıştırılmaz. Kaynak ağaç [capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone) yolundadır. RAG, sunum ve agent laboratuvarları aynı deponun labs/17-rag, labs/18-vllm ve labs/19-agent ağaçlarıdır.

!!! warning "Sık yapılan hata"

    İki yolu tek sohbet skorunda birleştirmek. F1, faithfulness'in yerine geçmez.

    RAG gecikmesini klasik p95 hedefiyle ölçmek. Seksen milisaniye skor yolu içindir.

!!! tip "Bulutta yapmak"

    Parçalar yönetilen hizmetlerde de durabilir. Uçtan uca diyagram, eşikler ve tatbikat sizin capstone kaydınızdadır. Bulut, iki yolun ayrı kaldığını kendiliğinden çizmez.

## Kontrol

- [ ] Platformun iki yolunu birer cümleyle ayırabiliyorum.
- [ ] Beş kilometre taşının adını sırayla söyleyebiliyorum.
- [ ] Tamamlanma eşiğinin seksen puan ve beş eşit eksen olduğunu yazabiliyorum.

## Daha fazlası

Sürüm pinleri [sürüm tablosundadır](../ek/surum-tablosu.md).

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [labs/17-rag](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/17-rag)
