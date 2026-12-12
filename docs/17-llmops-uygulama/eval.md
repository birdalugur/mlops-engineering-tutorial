---
title: "Modül 17.5 — Değerlendirme"
description: "Altın küme, RAG metrikleri, yargıç model ve insan puanını yayın kapısına bağlamak."
tags: [llmops, eval, ragas]
level: ileri
duration: 40 dk
---

# Modül 17.5 — Değerlendirme

!!! abstract "Bu bölümde"

    - Altın kümeyi kaynak kimliğiyle birlikte tanımlarsınız.
    - Dört RAG metriğini tek skor sanmadan okursunuz.
    - Eşiği CI işine ve insan örneklemine bağlarsınız.

## Neden

Demo günü asistan üç soruya güzel cevap verdi. Yayın ertesi gün açıldı. Haftalık örneklemde on sorunun dördünde kaynak yoktu, ikisinde yanlış politika vardı. Üç soruluk demo, iade ve iptal başlıklarını hiç sormamıştı. Eval kümesi olsaydı bu başlıklar kapıda dururdu.

İkinci denemede ekip tek bir ortalama sayı üretti ve eşiği geçti. Ayrıntıya inince context recall düşüktü: doğru parça gelmiyor, model genel bilgisiyle boşluğu dolduruyordu. Ortalama, getirme deliğini kapatmıştı. Profil halinde okuma bu deliği görünür kılar. Şekildeki radar iki retriever sürümünü aynı eksenlerde koyar.

## Kavram

Altın küme, soru, beklenen kaynak kimlikleri ve kabul koşullarından oluşur. Kabul koşulu tam cümle eşitliği olmak zorunda değildir. Zorunlu sayı, zorunlu kaynak ve yasak iddia yeterince sıkıdır. Küme destek kuyruğundan örneklenir: iade, iptal, fatura, erişim. Her başlık temsil edilir. Küme de sürümlüdür. Soru eklemek bir değişikliktir ve eski raporlarla yeni rapor karşılaştırılırken küme sürümü yazılır.

Faithfulness, cevaptaki iddiaların getirilen parçalarda karşılığı olup olmadığına bakar. Context precision, getirilenlerin ne kadarının işe yaradığını söyler. Context recall, gerekli parçanın gelip gelmediğini söyler. Answer relevancy, cevabın soruya yapışmasını ölçer. Dördü birden yüksekse yayın adayı güçlenir. Biri düşükse kök neden farklıdır: recall düşükse parçalama veya sorgu, faithfulness düşükse model bağlama uymuyor, relevancy düşükse şablon soruyu kaybediyor olabilir. Gecikme ve maliyet eksenleri kalite ekseninin yanına konur. Çok pahalı bir doğru cevap da kapıda tartışılır.

Yargıç model, rubriği başka bir modele uygulatır. Rubrik metni sürümlü bir prompttur. Yargıç, üretici modelle aynı sürüm olmak zorunda değildir ve aynı hatayı paylaşmaması için ayrı tutulur. İnsan puanı, yargıcı kalibre eder. Küçük bir çift puanlama yeter: aynı örnekte insan ve yargıç ayrılıyorsa rubrik veya örnek netleştirilir. Ragas, DeepEval, promptfoo ve MLflow GenAI evaluate bu ölçümü koşturan araçlardır. MLflow 3.18.1 raporu deney izine yazar. Araç seçimi, raporun CI'da çıkış koduna dönüşmesine bakarak yapılır.

Regresyon kümesi, bir kez kırılmış gerçek biletlerden oluşur. Yeni sürüm bu kümede gerilemez. Eşik, başlık bazında da konabilir: iade başlığında faithfulness daha yüksek, üslup başlığında daha esnek olabilir. Tek eşik her başlığı aynı sayarsa riskli başlık ortalamada kaybolur. Yayın kararı profil, eşik ve insan notunun birlikte yazıldığı bir kayıttır.

```mermaid
flowchart LR
  A["Altin kume"] --> B["Kosu"]
  B --> C["Profil"]
  C --> D{"Esik"}
  D -->|"gecer"| E["Rapor kaydi"]
  D -->|"kalir"| F["Birlesme durur"]
```

Nasıl okunur? Altın küme bir koşu üretir, koşu profili eşikle karşılaştırılır. Eşik altı dal birleşmeyi durdurur. Eşik üstü dal raporu kayda yazar.

![RAG değerlendirme radar grafiği](../assets/svg/s17-3-eval-radar.svg)

*Şekil. İki retriever sürümü altı eksende durur. Tek skor yayın kararı olmaz.*

## Uygulama

Kapı, rapor dosyasındaki profili okur. Faithfulness eşik altındaysa süreç başarısız çıkar. Diğer eksenler raporda durur ve insan notuna malzeme olur.

```python
import json
import sys


def kapi(yol: str, esik: float = 0.80) -> int:
    rapor = json.loads(open(yol, encoding="utf-8").read())
    skor = float(rapor["faithfulness"])
    recall = float(rapor["context_recall"])
    print(f"faithfulness={skor:.3f} context_recall={recall:.3f}")
    if skor < esik or recall < esik:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(kapi(sys.argv[1]))
```

Raporu MLflow koşusuna bağlamak, aynı commit için sayının kaybolmamasını sağlar. Yargıç promptu da Prompt Registry sürümüdür. Küme dosyası veri sürümüyle birlikte durur.

!!! warning "Sık yapılan hata"

    Yalnızca mutlu yol sorularından küme kurmak. İptal ve istisna başlıkları ortalamayı şişirmeden geçer.

    Yargıç modeli üreticiyle aynı bırakıp puanı bağımsız sanmak. Ortak hata iki yerde birden gizlenir.

!!! tip "Bulutta yapmak"

    Yönetilen bir eval hizmeti koşuyu ve grafiği hazır verebilir. Altın kümenin temsil ettiği başlıklar, eşik ve regresyon biletleri sizin ürün bilginizdir. Bulut bu kümenin iade başlığını içerdiğini bilmez.

## Kontrol

- [ ] Kümede iade, iptal ve fatura başlıklarından en az birer soru var.
- [ ] Faithfulness düşünce ve context recall düşünce farklı kök neden arayacağımı söyleyebiliyorum.
- [ ] CI komutu eşik altında sıfırdan farklı çıkış kodu veriyor.

## Daha fazlası

Ölçümün üretimdeki izi bir sonraki sayfadadır. Araç belgeleri ölçüm tanımlarını sabitler.

- [Ragas](https://docs.ragas.io/)
- [promptfoo](https://www.promptfoo.dev/docs/intro/)
