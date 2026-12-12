---
title: "Modül 17.1 — MLOps ve LLMOps"
description: "Klasik MLOps döngüsünde LLM uygulamasına geçince değişen artefakt, ölçü ve maliyeti ayırır."
tags: [llmops, mlops, eval]
level: ileri
duration: 30 dk
---

# Modül 17.1 — MLOps ve LLMOps

!!! abstract "Bu bölümde"

    - Aynı yaşam döngüsünde hangi artefaktın yer değiştirdiğini adlandırırsınız.
    - Belirsizliği ve token maliyetini operasyon ölçüsüne bağlarsınız.
    - Promptu kodla aynı inceleme disiplinine alırsınız.

## Neden

Öncelik sınıflandırıcısı altı aydır aynı Feature Store tanımıyla çalışıyordu. Feature Store, eğitim ve sunumun aynı özellik tanımını okuduğu depodur. F1 eşiği CI'da duruyordu. Ekip asistanı da aynı kapıdan geçireceğini sandı. İlk hafta prompt iki kez değişti, gömme modeli bir kez değişti, F1 işi ise hiç çalışmadı çünkü asistanın etiket dosyası yoktu. Gösterge paneli yeşil kaldı, destek yöneticisi örnekleri tek tek okuyunca iade süresi uydurulmuştu.

Karışıklık isim benzerliğinden geldi. İki sistem de model çağırıyor, ikisi de kayıt tutuyor, ikisi de yayından önce bir sayı istiyor. Sayıların anlamı ayrıdır. Sınıflandırıcıda sayı, etiketle tahminin örtüşmesidir. Asistanda sayı, cevabın getirilen parçayla ilişkisidir ve aynı soru iki çalıştırmada birebir aynı cümleyi vermeyebilir. LLMOps, bu belirsizliği yok sayan bir disiplin değildir; onu sürüm, örneklem ve eşik ile yöneten işletimdir. Döngünün adları durur: geliştir, ölç, kaydet, yayınla, izle.

## Kavram

Artefakt klasik yolda ağırlık dosyası, özellik tanımı ve veri sürümüdür. LLM uygulamasında bunlara prompt şablonu, parçalama ayarı, gömme modeli, indeks damgası ve araç şeması eklenir. Ağırlık sizin eğittiğiniz bir dosya olmayabilir. Sağlayıcı modeli bir kimlik ve bir tarih olarak kayda geçer. Sizin değiştirdiğiniz ve geri alabildiğiniz şey çoğu zaman şablon ile indekstir. Bu yüzden kod incelemesi prompt farkını da gösterir. Şablon satırı, Python satırı kadar yayının parçasıdır.

Ölçü tarafında tek eşik yerini bir profile bırakır. Faithfulness cevabın bağlama dayanmasını, context precision getirilenlerin soruyla ilişkisini, context recall gerekli parçanın gelip gelmediğini, answer relevancy cevabın soruya yapışmasını anlatır. Gecikme ilk tokene kadar geçen süreyi ve toplam süreyi ayırır. Maliyet girdi ve çıktı tokeninin toplamıdır. Aynı profilde insan puanı küçük bir örneklemde kalibrasyon görevi görür. Otomatik yargıç model, rubriği sabit tuttuğu sürece faydalıdır; rubrik değişince yargıç da yeni bir sürüm olur.

Belirsizlik operasyonel bir parametredir. Sıcaklık ve örnekleme aynı girdide farklı cümle üretebilir. Eval kümesi bu yüzden tek cümle eşitliği beklemez; kaynak kimliği, zorunlu alan ve yasak iddia gibi denetlenebilir özellikler bekler. Üretimde aynı bileti iki kez sormak bir test olabilir. Farklılık, hata bandının içinde mi, yoksa politika cümlesi mi kaymış, iz bunu ayırır. Non-determinism bahanesi kayıtsız yayını taşımaz.

Maliyet klasik tahmin isteğinde çoğunlukla sabittir. Token maliyetinde bağlam büyüdükçe fatura büyür. Uzun geçmiş, geniş getirme ve şişkin sistem promptu aynı kullanıcı sorusunu pahalılaştırır. Bütçe, ekip ve iş anahtarı bazında limit ister. Küçük model karşılama, önbellek ve bağlam kısaltma bu modülün sonraki sayfalarında açılır. Şekildeki tablo bu yer değiştirmeyi dört satırda özetler: artefakt, ölçü, belirsizlik, maliyet.

```mermaid
flowchart TB
  A["Kod ve prompt"] --> B["Altın küme"]
  B --> C["Kayıt"]
  C --> D["Sınırlı yayın"]
  D --> E["İz ve maliyet"]
  E --> A
```

Nasıl okunur? Döngü, kod ve prompt değişiminin altın kümeden geçerek kayda yazıldığını gösterir. İzden çıkan ok, bir sonraki değişikliğin yine aynı kapıya döndüğünü söyler.

![MLOps ve LLMOps karşılaştırma tablosu](../assets/svg/s17-2-mlops-llmops.svg)

*Şekil. Döngü aynı kalır; artefakt, ölçü, belirsizlik ve maliyet satırları yer değiştirir.*

## Uygulama

Aynı değişiklik kaydı iki dünya için iki eşik taşır. Asistan eşiği faithfulness, sınıflandırıcı eşiği F1 olur.

```python
def yayin_karari(tur: str, skor: float) -> str:
    esikler = {"asistan": 0.80, "siniflandirici": 0.85}
    esik = esikler[tur]
    if skor >= esik:
        return f"{tur} gecer: {skor:.2f}"
    return f"{tur} durur: {skor:.2f} < {esik:.2f}"
```

Destek platformunda iki karar aynı CI işinde yan yana durabilir. Biri diğerinin yerine geçmez. Sonuç satırı Model Registry'deki açıklamaya ve sohbet kaydına aynı metinle yazılır.

!!! warning "Sık yapılan hata"

    Asistan değişikliğini sınıflandırıcının F1 kapısından muaf tutmak. Muafiyet, kayıtsız prompt yayınına dönüşür.

    Sağlayıcı modeli değiştirmeyince hiçbir şeyin değişmediğini varsaymak. Şablon ve indeks o gün de üretim davranışıdır.

!!! tip "Bulutta yapmak"

    Yönetilen bir model API'si ağırlık dosyasını sizden saklar. Yine de prompt sürümünü, eval raporunu ve token faturasını kendi kaydınıza yazarsınız. Bulut sağlayıcı bu üç kaydı sizin rubriğinizle doldurmaz.

## Kontrol

- [ ] Dört satırlık karşılaştırmayı artefakt, ölçü, belirsizlik ve maliyet olarak ezberden söyleyebiliyorum.
- [ ] Asistan ve sınıflandırıcı için ayrı eşiklerin neden aynı sayıda birleşemeyeceğini örnekliyorum.
- [ ] Prompt farkının kod incelemesinde nerede görüneceğini gösterebiliyorum.

## Daha fazlası

Karar, hangi mimarinin bu farkı taşıyacağını seçmekle devam eder. Resmi çerçeve için aşağıdaki iki kaynak yeterlidir.

- [MLflow GenAI değerlendirme](https://mlflow.org/docs/latest/genai/)
- [OpenTelemetry GenAI anlam uzlaşısı](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
