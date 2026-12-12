---
title: "Modül 17 — LLMOps Uygulama"
description: "Prompt, RAG, değerlendirme ve guardrails katmanını üretim disipliniyle işletmenin çerçevesi."
tags: [llmops, rag, eval, guardrails]
level: ileri
duration: 35 dk
---

# Modül 17 — LLMOps Uygulama

!!! abstract "Bu bölümde"

    - Uygulama katmanında değişen artefaktı prompt, indeks ve eval olarak ayırırsınız.
    - Destek Talepleri Zekâ Platformu asistanını bu modülün ortak sahnesi olarak kurarsınız.
    - Kalite kapısını tek bir demo cümlesine bırakmadan ölçülebilir hale getirirsiniz.

## Neden

Salı gecesi destek kuyruğu büyüdü. Asistan, iade penceresini on dört gün diye yazdı. Politika sayfası bir hafta önce otuz güne çekilmişti, arama indeksi ise eski parçayı döndürüyordu. Temsilci ekrandaki cümleyi müşteriye iletti. Sabah finans ekibi hatalı iade kayıtlarıyla uyandı. Model ağırlığı o gece değişmemişti. Değişen, bilgi tabanındaki bir sayfa ve onu izlemeyen getirme katmanıydı.

Nöbetçi ilk bakışta modeli suçladı, çünkü cevap akıcıydı. Kayıtlar açılınca üç ayrı sürüm göründü: sistem promptunun özeti, indeksin belge damgası ve çağrılan modelin adı. Bu üçü aynı izde yan yana durmadığı için kimse hangi değişikliğin cümleyi bozduğunu ayıramadı. Uygulama katmanının işi tam olarak bu ayrımı günlük operasyona bağlamaktır. Ağırlık dosyası başka bir ekibin veya bir API sağlayıcısının elinde olsa bile, sizin yayınladığınız davranış prompt, getirilen bağlam ve ölçüm kapısından oluşur.

## Kavram

LLMOps uygulama katmanı, büyük dil modelini çağıran ürünün işletim yüzeyidir. Prompt, şablonun ve politika metninin sürümlü hali demektir. RAG, Retrieval-Augmented Generation ifadesinin kısaltmasıdır: cevap üretmeden önce bilgi tabanından parça getirmek. Eval, sabit bir soru kümesi üzerinde otomatik kalite ölçümüdür. Guardrails, girdi ve çıktıyı şema, yetki ve gizlilik kurallarıyla sınırlayan denetimlerdir. Bu dördü birlikte, modelin tek başına bırakıldığında verdiği akıcı ama sahip çıkılamayan cümleyi işletilebilir bir hizmete çevirir.

Geliştirme ritmi eval odaklıdır. Önce altın küme durur: gerçek biletlerden seçilmiş sorular, beklenen kaynaklar ve kabul edilen cevap özellikleri. Prompt, parçalama veya gömme modeli değişince aynı küme yeniden çalışır. Eşik altına düşen bir ölçüm birleştirme isteğini durdurur. İnsan incelemesi kaybolmaz; örneklemeyi ve itirazları taşır. Otomatik ölçüm ise her değişiklikte aynı soruları aynı dürüstlükle sorar. Destek asistanında faithfulness, cevabın getirilen parçaya dayanma derecesini anlatır. Tek başına yayın kararı olmaz; context precision, context recall, answer relevancy, gecikme ve token maliyeti ile birlikte okunur.

Klasik MLOps döngüsü burada da geçerlidir. Model Registry model sürümünün kaydıdır. CI/CD/CT sürekli entegrasyon, sürekli teslim ve sürekli eğitim kısaltmasıdır. Drift, canlı verinin eğitim dağılımından kaymasıdır. Bu modülde drift çoğu zaman etiket dağılımından önce indeksin bayatlaması olarak görünür. İz, OpenTelemetry GenAI anlam uzlaşısına uygun span ağacıdır: getirme, yeniden sıralama ve üretim ayrı span olur. Maliyet, istek başına token olarak yazılır. MLflow 3.18.1 bu izi ve prompt kaydını aynı deney izine bağlayabilir. Ayrıntılı sürümler sürüm tablosundadır.

Bu kursun ortak ürünü Destek Talepleri Zekâ Platformudur. Klasik model talep önceliğini sınıflandırır. Bu modül, politika ve runbook üzerinde cevap veren asistanı işletir. İki ürün aynı müşteri cümlesini görür, aynı bilete yazabilir, fakat artefaktları ayrıdır. Sınıflandırıcının F1 skoru asistanın kaynak doğruluğunu ölçmez. Asistanın eval skoru da öncelik kuyruğunun kalitesini ölçmez. Platform ekibi ikisini aynı gösterge panelinde yan yana tutar, eşikleri ayrı tanımlar.

Güvenlik bu katmanda kavram ve etki olarak durur. Prompt injection, güvenilmeyen metnin talimat gibi okunmasıdır; etkisi yetkisiz araç çağrısı veya veri sızıntısı olabilir. Jailbreak, güvenlik politikasını devre dışı bırakma girişimidir; etkisi politika dışı çıktıdır. Bu sayfalar saldırı metni vermez. Savunma deseni şudur: belge kanalı talimat kanalından ayrı durur, araçlar en dar yetkiyle açılır, çıktı şema ile doğrulanır, izlerde kişisel veri maskelenir. Ayrıntı guardrails sayfasındadır.

```mermaid
flowchart LR
  A["Bilet"] --> B["Prompt kaydı"]
  B --> C["Getirme"]
  C --> D["Eval kapısı"]
  D --> E["Guardrails"]
  E --> F["Cevap ve iz"]
```

Nasıl okunur? Ok, bilet metninin prompt kaydından ve getirmeden geçmeden eval kapısına varmadığını gösterir. Kapı ve guardrails, cevap kullanıcıya yazılmadan önceki son iki duraktır.

![Modül 17 kapak görseli: LLMOps uygulama katmanı](../assets/svg/s17-banner.svg)

*Şekil. Modül, prompt, RAG, eval ve guardrails işletimini kapsar.*

![Modül 17'nin kurs haritasındaki yeri](../assets/svg/s17-konum.svg)

*Şekil. Uygulama katmanı, sunum ve platform modüllerinden sonra gelir.*

![RAG hattı: parça, gömme, indeks, getirme ve üretim](../assets/svg/s17-1-rag.svg)

*Şekil. İndeks bayatsa cevap da bayatlar; üretim adımı bunu kendi kendine onarmaz.*

## Uygulama

Her istek üç kimlik taşır. Aşağıdaki kayıt, prompt özeti, indeks damgası ve model adını aynı satırda birleştirir. Bu satır yoksa geceki iade hatası yeniden yaşanır.

```python
from hashlib import sha256


def istek_kaydi(prompt: str, indeks_damgasi: str, model: str) -> dict:
    ozet = sha256(prompt.encode("utf-8")).hexdigest()[:12]
    return {
        "prompt_ozet": ozet,
        "indeks": indeks_damgasi,
        "model": model,
    }


if __name__ == "__main__":
    print(istek_kaydi("Politika metnini kaynakla cevapla.", "kb-2026-12-01", "destek-llm"))
```

Prompt metninin kendisi MLflow Prompt Registry üzerinde sürümlenir. Kursun sabitlediği MLflow sürümü 3.18.1 sürümüdür. Çağrı şekli `mlflow.genai.register_prompt` olur; şablon değişkenleri çift kıvrımlı ayraç kullanır. Model sunucusu bu modülün sınırının ötesindedir ve Modül 18'de vLLM 0.35.0 ile ele alınır.

!!! warning "Sık yapılan hata"

    Promptu sohbet penceresinde düzeltip üretimdeki şablonu aynı sanmak. Üretim, kayıtlı sürümü okur. Pencere kaydı bir sürüm değildir.

    Tek bir zor soruda güzel duran cevabı yayın kanıtı saymak. Altın küme aynı değişiklikte onarım politikasını da, iade süresini de sorar.

!!! tip "Bulutta yapmak"

    Yönetilen bir deney izi ve yönetilen bir vektör deposu sunucuyu sizin kurmanızı gerektirmez. Eval eşiği, prompt sürümü ve indeks damgası yine sizin iş tanımınızdadır. Bulut bu üç kimliği kendiliğinden birbirine dikmez.

## Kontrol

- [ ] Örnek bir istek kaydında prompt özeti, indeks damgası ve model adı birlikte görünüyor.
- [ ] Altın kümedeki en az on soru, beklenen kaynak kimliğiyle birlikte duruyor.
- [ ] Modül haritasında RAG, eval ve guardrails sayfalarının sırasını bir cümleyle anlatabiliyorum.

## Daha fazlası

Sürüm pinleri [sürüm tablosunda](../ek/surum-tablosu.md) durur. Uygulama ile klasik döngünün farkı bir sonraki sayfada açılır.

- [MLflow Prompt Registry](https://mlflow.org/docs/latest/genai/prompt-registry/)
- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
