---
title: MLOps Engineering — Türkçe Tutorial
description: Üretimde makine öğrenmesi ve LLM sistemlerini güvenilir işleten mühendisler için Türkçe eğitim.
tags: [mlops, llmops, platform]
level: giris
duration: 15 dk
---

# MLOps Engineering

Bu site, modeli deftere sığdıran kişiyle modeli gece üçte ayakta tutan kişi arasındaki mesleği öğretir. İyi bir MLOps mühendisinin çıktısı tek başına yüksek bir AUC değildir. Çıktı, verisi değişince yeniden eğitilebilen, sürümü bilinen, ölçülen ve geri alınabilen bir sistemdir.

Hedef okur, Python ve Git ile çalışan, Avrupa veya Kanada'da MLOps, ML Platform ya da AI Platform rollerine hazırlanan yazılım mühendisidir. Algoritmanın türevi burada anlatılmaz. Anlatılan şey, o algoritmanın üretime çıkınca kırıldığı yerlerdir: sızıntılı özellik, imzasız artefakt, etiketi geç gelen metrik, boşta yanan GPU.

!!! abstract "Bu eğitimde"
    - Yaşam döngüsünü Level 0'dan platforma kadar aynı capstone üzerinde kurarsın.
    - Her modülde kavram, diyagram, kod ve yerelde çalışan bir lab vardır.
    - LLMOps ve AgentOps, klasik hattın yanına eklenir; yerine geçmez.

## Üç döngü

Sürekli entegrasyon (CI) kodu, veriyi ve küçük bir eğitimi test eder. Sürekli dağıtım (CD) kabul edilen modeli servise alır. Sürekli eğitim (CT, Continuous Training) veri veya performans bozulunca modeli yeniden üretir. Bunların yanına sürekli izleme (CM, Continuous Monitoring) gelir. Dördü birlikte yoksa sistem bir notebook'un uzatılmış halidir.

```mermaid
flowchart LR
  A["00-03 Temeller"] --> B["04-06 Veri ve deney"]
  B --> C["07-09 Hat ve registry"]
  C --> D["10-11 Sunum ve altyapı"]
  D --> E["12-14 İzleme, test, güvenlik"]
  E --> F["15-16 Platform ve GPU"]
  F --> G["17-19 LLMOps ve AgentOps"]
  E --> H["21 Capstone"]
  G --> H
  H --> I["20 Kariyer"]
```

Nasıl okunur? Soldan sağa olgunluk artar. İzleme modülleri capstone'a platformu beklemeden bağlanır. Kariyer, çalışan bir sistemin üstüne konur.

![Kurs haritası: hızlı, standart ve tam yol hatlarında modül istasyonları](assets/svg/s00-1-kurs-haritasi.svg)

*Şekil. Üç öğrenme hattı. Sayılar modül numarasıdır.*

## Öğrenme yolları

| Yol | Süre | Modüller | Kim için |
| --- | --- | --- | --- |
| Hızlı | yaklaşık 60 saat | 00-03, 06, 07, 09, 10, 12 ve capstone'un çekirdeği | Hattı bir kez uçtan uca görmek |
| Standart | yaklaşık 120 saat | 00-14 ve capstone | Üretim ML sistemi kurmak |
| Tam | yaklaşık 170 saat | 00-21 | Platform ve LLM işletimi |

Süreler tek başına ekran karşısında geçen saat değildir. Lab'in kırılıp düzeldiği süre dahildir. Haftalık tempo [Nasıl Kullanılır](nasil-kullanilir.md) sayfasındadır.

## Capstone

Ortak proje **Destek Talepleri Zekâ Platformu**dur. Klasik model, talebin önceliğini ve çözüm süresini tahmin eder. RAG (Retrieval-Augmented Generation, getirerek cevap üretme) bileşeni bilgi tabanından cevap taslağı çıkarır. İkisi aynı registry, aynı GitOps yayını ve aynı izleme panosunu paylaşır. Ayrıntı [Modül 21](21-capstone/index.md) içindedir.

![Capstone referans mimarisi: veri, özellik, model, vektör indeks ve gateway](assets/svg/s21-1-referans-mimari.svg)

*Şekil. Capstone'un iki ürünü tek platformda birleşir.*

## Nasıl okunur

Her sayfa bir üretim kazasıyla açılır, kavramı araçtan bağımsız anlatır, sonra bir birincil araçla kod gösterir. Mermaid diyagramları temayla birlikte çizilir. SVG şekiller `tools/visuals/build_all.py` ile yeniden üretilir. Koyu ve açık tema, şekil gömülünce aynı kontrastı korur.

Yerleşik endüstri terimleri İngilizce bırakıldı: Feature Store, Model Registry, Drift, Canary Deployment, Guardrails. İlk geçtikleri cümlede Türkçe karşılıkları vardır. Sözlük [Ek-A](ek/sozluk.md) dosyasındadır.

## Lab ve site

Yerel önizleme:

```bash
uv sync
make serve
```

Ortam kontrolü `make doctor` ile yapılır. Zorunlu olan Python'dur. Docker, kind, kubectl ve Helm, ilgili modüle gelince gerekir.

Canlı site: [https://birdalugur.github.io/mlops-engineering-tutorial/](https://birdalugur.github.io/mlops-engineering-tutorial/)

Kaynak: [github.com/birdalugur/mlops-engineering-tutorial](https://github.com/birdalugur/mlops-engineering-tutorial)

## Lisans ve sınır

Kod MIT, eğitim metni CC BY-SA 4.0 ile sunulur. EU AI Act, KVKK ve PIPEDA sayfaları çerçeve öğretir; hukuki tavsiye değildir. Araç sürümleri [Ek-G](ek/surum-tablosu.md) tarihine bağlıdır. Aralık 2026'da doğrulanan çekirdek sürümler MLflow 3.18.1, Feast 0.69.0, Airflow 3.4.1 ve vLLM 0.35.0'dır.

!!! warning "Sık yapılan hata"
    Eğitimi araç listesi gibi okumak. Önce hangi döngünün eksik olduğuna karar ver, sonra aracı seç. İkinci hata, capstone'u son haftaya bırakmaktır. Her modül ona bir artefakt ekler.

## Kontrol

- [ ] Üç öğrenme yolundan birini seçtim
- [ ] `make doctor` çıktısını okudum
- [ ] Capstone'un iki bileşenini bir cümleyle anlatabiliyorum

## Daha fazlası

- [Modül 00 — Başlarken](00-baslarken/index.md)
- [Sürüm tablosu](ek/surum-tablosu.md)
- [Chip Huyen, Designing Machine Learning Systems](https://www.oreilly.com/library/view/designing-machine-learning/9781098107956/)
