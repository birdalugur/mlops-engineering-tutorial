---
title: "Modül 17.2 — Uygulama mimarileri"
description: "Prompt, RAG, araç kullanımı, ince ayar ve agent arasından işe göre mimari seçmek."
tags: [llmops, rag, mimari]
level: ileri
duration: 30 dk
---

# Modül 17.2 — Uygulama mimarileri

!!! abstract "Bu bölümde"

    - Beş uygulama biçiminin hangi işi taşıdığını ayırırsınız.
    - Destek asistanı için varsayılan yolu RAG olarak kurarsınız.
    - Agent'ı ancak adımlar önceden sayılamıyorsa açarsınız.

## Neden

Ekip, iade politikasını modele öğretmek için ince ayar veri seti toplamaya başladı. Üç hafta sonra politika yine değişti. Yeni cümleler eğitim kümesine girmeden asistan eski süreyi söylemeye devam etti. Bilgi, model ağırlığının içinde donmuştu. Halbuki kaynak, sürümü belli bir markdown sayfasıydı. O sayfa arama indeksine aynı gün girebilirdi.

Bir başka öneri her bileti serbest bir agent'a vermekti. Agent, hedefe göre araç seçen çok adımlı döngüdür. Öncelik sınıflandırması ise etiket kümesi belli, tek adımlı bir karardır. Onu agent yapmak gecikmeyi, maliyeti ve denetim yüzeyini büyüttü. Mimari seçimi, belirsizliğin nerede durduğuna bakarak yapılır. Sabit metin promptta kalır. Değişen belge RAG ile gelir. Yan etki doğuran işlem araç olur ve çoğu zaman insan onayı ister. Davranışın kendisi şirket diline kilitlenecekse ince ayar gündeme gelir. Adımlar önceden çizilemiyorsa agent konuşulur.

## Kavram

Düz prompt, modelin genel bilgisi ve şablondaki kuralla cevap üretir. Karşılama metni, üslup ve çıktı şeması bu yola uyar. Şirkete özel sayı, tarih ve istisna prompta gömüldükçe şablon şişer ve bayatlar. RAG, soruyu ve bilgi tabanını aynı anda taşır: belge parçalanır, gömme vektörüne çevrilir, indeks sorgulanır, gelen parça bağlama yazılır, model yalnızca o bağlama dayanarak cevaplar. Kaynak kimliği cevapla birlikte döner. Politika değişince yeniden indekslemek, modeli yeniden eğitmekten hızlıdır.

Araç kullanımı, modelin metin üretmek yerine adlandırılmış bir işlevi çağırmasıdır. Destek asistanında arama bir araç olabilir; iade başlatmak da bir araç olabilir. İkisi aynı yetkiyi taşımaz. Arama salt okunurdur. İade, para hareketidir ve onay kuyruğuna gider. İnce ayar, taban modelin ağırlıklarına veya küçük bir adaptöre şirket örnekleri yazmaktır. Üslup, etiket taksonomisi ve alan adı gibi sık değişmeyen davranışlar için düşünülür. Günlük politika metni ince ayarın içine konmaz. Agent, bir hedef cümlesinden araç sırasını kendisi kurar. Sıra önceden biliniyorsa bu bir iş akışıdır ve iş akışı olarak yazılır. Modül 19 bu ayrımı işletim tarafında derinleştirir.

Seçim soruları pratiktir. Cevap şirket belgesine mi bağlı? RAG. Cevap tek bir şema alanını mı dolduruyor? Prompt ve şema, gerekirse küçük bir sınıflandırıcı. İşlem yan etki doğuruyor mu? Araç artı onay. Kullanıcı niyeti her seferinde başka araca mı sapıyor? Sınırlı bir agent, bütçe ve adım tavanıyla. Birden fazla yolu üst üste bindirmek mümkündür: asistan RAG ile cevaplar, öncelik modeli ayrı bir servis olarak skor yazar, ikisi aynı bilet kaydında buluşur. Üst üste bindirme, hangi katmanın hangi hatadan sorumlu olduğunu belirsiz bırakırsa mimari şişmiş demektir.

Destek Talepleri Zekâ Platformunda varsayılan asistan mimarisi RAG'dir. Öncelik dört sınıfa ayrılır ve klasik modelde kalır. İnce ayar, temsilci üslubu için ayrı bir deney olarak kalır; politika cümlesinin sahibi olmaz. Agent ancak runbook adımları bilete göre değişiyorsa ve her araç allowlist içindeyse açılır. Bu karar tasarım belgesine bir ADR olarak yazılır. ADR, Architecture Decision Record, yani mimari karar kaydıdır.

```mermaid
flowchart TD
  A["Soru"] --> B{"Kaynak belgede mi?"}
  B -->|"evet"| C["RAG"]
  B -->|"hayır"| D{"Yan etki var mı?"}
  D -->|"evet"| E["Araç ve onay"]
  D -->|"hayır"| F{"Adımlar belli mi?"}
  F -->|"evet"| G["İş akışı"]
  F -->|"hayır"| H["Sınırlı agent"]
```

Nasıl okunur? İlk ayrım, cevabın şirket belgesine bağlı olup olmadığıdır. Belgeye bağlı yol RAG kutusuna iner. Diğer kollar yan etki ve adım belirsizliğine göre araç, iş akışı veya sınırlı agent olur.

![RAG hattının beş adımı](../assets/svg/s17-1-rag.svg)

*Şekil. Belgeye bağlı cevap, parça ve indeksten geçerek üretilir.*

## Uygulama

Mimari seçimi kodda da açık durur. Aşağıdaki işlev, iş tanımından yolu seçer ve gerekçeyi döndürür.

```python
def mimari_sec(belgeye_bagli: bool, yan_etki: bool, adimlar_belli: bool) -> str:
    if belgeye_bagli:
        return "rag"
    if yan_etki:
        return "arac_onay"
    if adimlar_belli:
        return "is_akisi"
    return "sinirli_agent"
```

Destek politikası sorusu `belgeye_bagli=True` ile `rag` döner. İade başlatma `yan_etki=True` ile onaylı araca gider. Seçim, bilet şablonunun `mimari` alanına yazılır ve eval kümesi bu alana göre bölünür.

!!! warning "Sık yapılan hata"

    Politika metnini ince ayar kümesine kopyalayıp indekslemeyi ertelemek. Metin değişince model eski süreyi söylemeye devam eder.

    Her yeni isteği agent çerçevesine taşımak. Sabit üç adımlık akış, ajan döngüsünün bütçe ve iz yükünü hak etmez.

!!! tip "Bulutta yapmak"

    Yönetilen bir model API'si beş yolu da sunar. Seçim yine sizin tasarım kaydınızdadır. Bulut konsolundaki varsayılan sohbet, RAG indeksinizi veya onay kuyruğunuzu kendiliğinden kurmaz.

## Kontrol

- [ ] Politika sorusunun neden RAG yoluna düştüğünü tek cümleyle yazabiliyorum.
- [ ] İade başlatmanın salt okunur aramadan ayrı yetki istediğini örnekliyorum.
- [ ] ADR taslağında seçilmeyen yolların gerekçesi duruyor.

## Daha fazlası

Seçilen yoldaki şablonun kendisi bir sonraki sayfada sürümlenir.

- [MLflow Prompt Registry](https://mlflow.org/docs/latest/genai/prompt-registry/)
- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
