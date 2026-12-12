---
title: "Modül 18 — LLM Serving"
description: "Açık ağırlıklı modelleri ölçülmüş gecikme, nicemleme ve gateway ile servis etmenin çerçevesi."
tags: [llmops, vllm, serving]
level: ileri
duration: 35 dk
---

# Modül 18 — LLM Serving

!!! abstract "Bu bölümde"

    - İstek yaşamını prefill ve decode olarak ayırırsınız.
    - vLLM 0.35.0 ile OpenAI uyumlu ucu işletme yüzeyine koyarsınız.
    - Birim maliyeti token ve GPU saati cinsinden okursunuz.

## Neden

Destek asistanının uygulama katmanı hazırdı. Prompt sürümü, indeks damgası ve eval kapısı duruyordu. İlk yoğun günde ilk token süresi saniyeleri buldu. GPU doluydu ama çekirdek kullanımı inişli çıkışlıydı. Statik batch, en uzun isteği bekliyordu. Kısa politika soruları o bekleyişin arkasında sıraya girdi. Kullanıcı yavaşlığı modelin 'zekâsı' sandı. Darboğaz, sunumun istekleri adım sınırında alıp vermemesiydi.

Aynı hafta fatura tartışması çıktı. Bir grup her şeyi dış API'ye vermek istedi, bir grup her şeyi kendi GPU'sunda tutmak istedi. İkisi de trafik varsayımını yazmadı. Düşük trafikte API sade kalabilir. Trafik ve doluluk artınca kendi barındırma başabaş noktasına yaklaşır. Şekildeki çubuklar görelidir. Bu modül, o hesabı uydurma fiyatla değil, ölçülmüş TTFT, TPOT ve dolulukla kurar.

## Kavram

LLM serving, modeli bir HTTP hizmeti olarak ayakta tutmaktır. TTFT, time to first token, ilk tokene kadar geçen süredir ve prefill aşamasına yakındır. TPOT, time per output token, çıktı tokeni başına süredir ve decode aşamasına yakındır. Throughput, birim zamanda tamamlanan token sayısıdır. Üçü birlikte okunur. Yalnızca throughput bakılırsa kuyruk şişerken grafik hâlâ iyi görünebilir.

vLLM 0.35.0 bu kursun sabitlediği sunucudur. Ayrıntı sürüm tablosundadır. `vllm serve` OpenAI uyumlu bir uç açar. Continuous batching, isteklerin token adımı sınırında katılıp ayrılmasıdır. PagedAttention, KV cache bellek sayfalarını parçalı yönetir. Prefix caching, ortak sistem promptunun anahtar ve değerlerini yeniden hesaplamaz. Bu mekanizmalar Modül 17'deki cevap önbelleğinden ayrıdır. Biri token belleğidir, diğeri tam cevap belleğidir.

Nicemleme, ağırlıkların daha dar sayıda temsil edilmesidir. Göreli boyuttaki düşüş bellek ve maliyet için fırsattır. Kalite kaybı modele ve göreve göre ölçülür. INT4 her iş için güvenli bir varsayılan değildir. İnce ayar operasyonu, tabanı dondurup küçük adaptör öğrenen LoRA ile yürür. Gateway, ekiplerin anahtarını, bütçesini ve yedek rotasını tek kapıda toplar. Veri egemenliği, hangi isteğin hangi bölgede işlendiğinin işletim kuralıdır ve hukuki tavsiye değildir.

Destek Talepleri Zekâ Platformunda asistanın üretim span'i bu modülde somutlaşır. Gömme, yeniden sıralama ve üretme ayrı süreçler olabilir. Hepsi aynı GPU'da birbirini boğmasın diye topoloji ayrılır. Klasik öncelik modeli GPU istemez. Onu LLM replikasına yapıştırmak kapasiteyi kirletir. Modülün laboratuvarı küçük bir modelle ucu ve gecikme ölçümünü doğrular. Bulut şart değildir.

```mermaid
flowchart LR
  A["Istemci"] --> B["Gateway"]
  B --> C["vLLM"]
  C --> D["Prefill"]
  D --> E["Decode"]
  E --> F["Token olcusu"]
```

Nasıl okunur? İstemci gateway'den geçer, vLLM prefill ve decode aşamalarını ayırır. Token ölçüsü, cevabın kullanıcıya dönmesinden önce kayda yazılır.

![Modül 18 kapak görseli: LLM serving](../assets/svg/s18-banner.svg)

*Şekil. Modül, vLLM, nicemleme ve gateway işletimini kapsar.*

![Modül 18'in kurs haritasındaki yeri](../assets/svg/s18-konum.svg)

*Şekil. Sunum katmanı, uygulama katmanından sonra ve agent işletiminden önce durur.*

![Continuous batching zaman çizelgesi](../assets/svg/s18-1-batching.svg)

*Şekil. İstekler adım sınırında katılır ve ayrılır. Statik batch en yavaş isteği bekler.*

## Uygulama

Sunucu, kursun pinlediği sürümle ve yalnızca yerel arayüzde açılır. Model kimliği ekibin seçtiği küçük bir instruct modelidir.

```bash
vllm serve Qwen/Qwen2.5-1.5B-Instruct --host 127.0.0.1 --port 8000
curl -s http://127.0.0.1:8000/v1/models
```

vLLM 0.35.0 bu komutun hedeflediği belgelenmiş sürümdür. Üretimde süreç bir gateway arkasındadır. Resmi belge, API anahtarının her HTTP yolunu kapsamadığını söyler. Bu yüzden anahtar tek başına kenar güvenliği sayılmaz. Ayrıntılı pin [sürüm tablosundadır](../ek/surum-tablosu.md).

!!! warning "Sık yapılan hata"

    Statik batch grafiğini doluluk sanıp replikayı çoğaltmak. Bekleyen kısa istek, batch sınırı yüzünden de yavaşlar.

    API anahtarını servisin kendisinde yeterli sınır sanmak. Uç, gateway ve ağ politikasının arkasında durur.

!!! tip "Bulutta yapmak"

    Yönetilen bir GPU uç noktası aynı OpenAI uyumlu şemayı verebilir. TTFT, TPOT, doluluk ve bölge seçimi yine sizin kapasite kaydınızdadır. Konsol bu dört sayıyı destek SLO'nuzla doldurmaz.

## Kontrol

- [ ] TTFT ile TPOT'u birer cümleyle ayırabiliyorum.
- [ ] vLLM 0.35.0 ucu yerel olarak model listesi döndürüyor veya laboratuvar notunda komut duruyor.
- [ ] Gateway'siz API anahtarını neden yeterli saymadığımı söyleyebiliyorum.

## Daha fazlası

Sürüm pinleri [sürüm tablosundadır](../ek/surum-tablosu.md). Mekanizmanın ayrıntısı bir sonraki sayfada açılır.

- [vLLM 0.35.0 belgeleri](https://docs.vllm.ai/en/v0.35.0/)
- [vLLM hızlı başlangıç](https://docs.vllm.ai/en/v0.35.0/getting_started/quickstart/)
