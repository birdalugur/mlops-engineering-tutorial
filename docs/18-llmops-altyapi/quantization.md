---
title: "Modül 18.4 — Nicemleme"
description: "FP8, INT8 ve INT4 seçeneklerini ölçülmüş kalite ile bellek kazancına bağlamak."
tags: [llmops, quantization, awq]
level: ileri
duration: 30 dk
---

# Modül 18.4 — Nicemleme

!!! abstract "Bu bölümde"

    - Göreli boyutu kalite varsayımı sanmazsınız.
    - AWQ, GPTQ ve GGUF'u görev kümesinde karşılaştırırsınız.
    - Tensor parallel kararı bellek sığmayan model için yazarsınız.

## Neden

Ekip, GPU belleğine sığdırmak için her modeli dört bite indirdi. Öncelik sınıflandırması etkilenmedi, çünkü o model GPU'da değildi. Asistanın faithfulness değeri iade başlığında düştü. Sayılar hâlâ akıcıydı. Radar, tek bir demo cümlesinde görünmeyen düşüşü gösterdi. Nicemleme bir yayın kararıdır ve eval kapısından geçer.

Şekildeki göreli boyutlar örnektir: FP16 100, INT8 50, AWQ 4 bit 28, GGUF Q4 26. Bu çubuklar sizin modelinizin kalite kaybını söylemez. Dipnot açıktır: INT4 her iş için güvenli değildir. Güvenli olan, aynı altın kümede ölçülmüş olandır.

## Kavram

Nicemleme, ağırlık ve bazen aktivasyonu daha az bitle temsil eder. FP8 ve INT8, bellek ve bant genişliğinde kazanç ararken görevin tolere ettiği hataya yakındır. INT4, AWQ veya GPTQ gibi yöntemlerle daha agresiftir. GGUF Q4, llama.cpp ailesinde yerel çalıştırma için sık görülür. Yöntem adı, kalite sertifikası değildir. Kalibrasyon kümesi, destek politika parçalarından seçilir. Genel web metniyle kalibre edilmiş bir dört bit, sizin ürün kodlarınızda daha çok şaşırabilir.

Karar tablosu üç sütundur: göreli bellek, altın küme profili, TPOT. Bellek yarıya inip faithfulness eşiğin altına iniyorsa yayın durur. Bellek yarıya inip profil eşiğin üstünde kalıyorsa aday güçlenir. TPOT iyileşmesi, eşzamanlılık tavanını da değiştirebilir çünkü KV cache hâlâ yer kaplar. Yalnızca ağırlık küçüldü diye eşzamanlılığı iki katına çıkarmak, sayfa bütçesini unutmaktır.

Tensor parallel, modeli birden fazla GPU'ya böler. İletişim maliyeti ekler. Model tek GPU belleğine nicemlemeyle sığıyorsa paralelilk eklenmeden önce o yol ölçülür. Sığmıyorsa paralelilk, dört bite zorlamadan önceki seçenektir. Destek platformunda küçük instruct model tek GPU'da kalabilir. Büyük yedek model ayrı bir havuzda, daha seyrek trafikle durur.

Nicelenmiş artefakt da sürümlenir. Yöntem, bit genişliği, kalibrasyon veri sürümü ve eval raporu Model Registry kaydındadır. Geri alma, önceki bit genişliğinin takma adıdır. Sessizce dört bite inmek, prompt değişikliği kadar izlenir. CI, nicemleme dosyası değişince aynı eval işini koşar.

```mermaid
flowchart TD
  A["Aday bit genisligi"] --> B["Altin kume"]
  B --> C{"Esik"}
  C -->|"gecer"| D["Bellek ve TPOT"]
  C -->|"kalir"| E["Onceki genislik"]
  D --> F["Kayit"]
```

Nasıl okunur? Aday bit genişliği önce altın kümeye girer. Eşik altı önceki genişliğe döner. Eşik üstü bellek ve TPOT ile birlikte kayda yazılır.

![Nicemleme göreli boyut çubukları](../assets/svg/s18-3-quantization.svg)

*Şekil. Çubuklar göreli boyuttır. Kalite kaybı modele göre ölçülür, varsayılmaz.*

## Uygulama

Kayıt, yöntemi ve eşiği aynı satırda tutar. Skor yoksa aday yayınlanmaz.

```python
def nicem_kaydi(yontem: str, bit: int, faithfulness: float, esik: float = 0.80) -> dict:
    return {
        "yontem": yontem,
        "bit": bit,
        "faithfulness": faithfulness,
        "yayin": faithfulness >= esik,
    }
```

AWQ dört bit satırı `yayin` yanlışsa registry'de aday kalır, üretim takma adı almaz. Kalibrasyon kümesinin sürümü aynı kaydın etiketi olur. Tensor parallel gerekiyorsa GPU adedi bu sözlüğe eklenir ve kapasite sayfasındaki maliyet hesabına girer.

!!! warning "Sık yapılan hata"

    Göreli boyut grafiğini kalite grafiği sanmak. Çubuk kısalması, faithfulness'in durduğu anlamına gelmez.

    Kalibrasyon kümesini destek metninden seçmemek. Genel metin, ürün kodu ve madde numarasını temsil etmeyebilir.

!!! tip "Bulutta yapmak"

    Bulut GPU kataloğu FP8 donanımı hazır sunabilir. Hangi bit genişliğinin sizin kümenizde eşiği geçtiği yine sizin raporunuzdadır.

## Kontrol

- [ ] Aynı altın kümede iki bit genişliğinin faithfulness satırı duruyor.
- [ ] Eşik altı adayın üretim takma adı yok.
- [ ] Kaydın içinde yöntem adı ve kalibrasyon veri sürümü var.

## Daha fazlası

Ölçüm araçları Modül 17 eval sayfasıyla aynı kapıyı kullanır.

- [vLLM 0.35.0](https://docs.vllm.ai/en/v0.35.0/)
- [MLflow model kaydı](https://mlflow.org/docs/latest/ml/model-registry/)
