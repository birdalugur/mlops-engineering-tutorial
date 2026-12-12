---
title: "Modül 17.3 — Prompt yönetimi"
description: "Prompt şablonunu sürümlemek, kayıtta tutmak ve A/B denemesine bağlamak."
tags: [llmops, prompt, mlflow]
level: ileri
duration: 30 dk
---

# Modül 17.3 — Prompt yönetimi

!!! abstract "Bu bölümde"

    - Şablonu değiştirilemez sürümler halinde kaydedersiniz.
    - Üretim takma adı ile deney takma adını ayırırsınız.
    - A/B dilimini eval eşiğine bağlarsınız.

## Neden

Destek asistanının sistem metni bir süre Slack iğnesinde yaşadı. Üretim podu başka bir metni, geliştirici dizüstü makinesi üçüncü bir metni okuyordu. Müşteriye giden cümle ile incelemede okunan cümle aynı değildi. Hata raporu 'model bozuldu' diye açıldı. Bozulan, kayıtsız şablondu.

Kayıt disiplini modele özgü değildir. Şablon bir metin artefaktıdır, ileti mesajı taşır, takma adı vardır ve geri alınabilir. MLflow 3.18.1 Prompt Registry bu kaydı deney izinin yanına koyar. Ayrıntı sürüm tablosundadır. Langfuse ve PromptLayer aynı iş için başka ürünlerdir. Seçim, şablonun değiştirilemez sürüm ve üretim takma adı taşımasına bakarak yapılır.

## Kavram

Şablon, değişkenleri çift kıvrımlı ayraçla işaretlenmiş metindir. Destek asistanında `soru` ve `baglam` ayrı değişkenlerdir. Bağlam, getirilen parçaların birleşimidir ve talimat cümlesiyle aynı kanalda eritilmez. Sürüm bir kez yazılınca o metin değişmez. Düzeltme yeni sürüm açar. Üretim takma adı, örneğin `production`, hangi sürüm numarasını gösterdiğini söyler. Geri alma, takma adın önceki numaraya çevrilmesidir. Bu işlem ağırlık dosyası indirmez.

İnceleme, kod incelemesiyle aynı kapıdan geçer. Fark görünümü şablon satırını gösterir. İnceleyen, yeni yasağın eval kümesinde karşılığı olup olmadığına bakar. Yasak örnek: asistanın politika dışı süre uydurması. Kümede bu soru yoksa şablon tek başına yayınlanmaz. İleti mesajı, neden değiştiğini bir cümleyle yazar. Etiketler ekip, dil ve iş adını taşır.

A/B denemesi iki takma ad arasında trafik böler. Bölme anahtarı kullanıcı kimliği veya bilet kimliğidir ki aynı bilet iki şablon görmesin. Karar metriği faithfulness ve şikayet oranıdır. Yalnızca beğenme sayısı yetmez, çünkü kısa ve yanlış cümle de beğenilebilir. Deneme süresi ve en küçük örnek önceden yazılır. Eşik altı kol otomatik olarak üretim takma adından düşer.

Şablonun içine sır, kişisel veri ve güncellenen fiyat gömülmez. Sır, ortam değişkeni ve gizli depodadır. Fiyat, RAG parçasındadır. Kişisel veri, istek anında maskelenir ve kayda maskeli hali yazılır. Şablon şiştikçe model bağlamı dolar, maliyet artar ve çelişen kurallar birikir. Yeni kural eklemeden önce eski kuralın kümede hâlâ gerekli olduğu kontrol edilir.

```mermaid
stateDiagram-v2
  [*] --> Taslak
  Taslak --> Inceleme: "kume hazir"
  Inceleme --> Kayitli: "surum yazildi"
  Kayitli --> Uretim: "takma ad"
  Uretim --> GeriAlindi: "onceki takma ad"
  GeriAlindi --> Uretim: "yeniden secildi"
  Uretim --> Arsiv: "kullanilmiyor"
```

Nasıl okunur? Taslak, küme hazır olmadan incelemeye geçmez. Kayıtlı sürüm üretim takma adını alınca yayındadır. Geri alma ayrı bir durumdur ve önceki takma ada döner.

![MLOps ve LLMOps artefakt karşılaştırması](../assets/svg/s17-2-mlops-llmops.svg)

*Şekil. Prompt, LLM uygulamasında ağırlığın yanında duran bir artefakttır.*

## Uygulama

Kayıt çağrısı MLflow 3.18.1 ile şöyle kurulur. İzleme sunucusu yerel veya ekip içindir. Şablon değişince yeni sürüm oluşur.

```python
import mlflow

SABLON = (
    "Yalnizca baglamdaki cumlelerle cevapla.\n"
    "Soru: {{soru}}\n"
    "Baglam: {{baglam}}"
)

def kaydet() -> str:
    mlflow.set_tracking_uri("http://127.0.0.1:5000")
    kayit = mlflow.genai.register_prompt(
        name="destek-asistani",
        template=SABLON,
        commit_message="iade suresi baglamdan okunur",
        tags={"ekip": "destek", "dil": "tr"},
    )
    return f"{kayit.name}@{kayit.version}"
```

Üretim kodu sürüm numarasını veya `production` takma adını yükler. Düz metin dosyasını pod imajının içine gömüp unutmak, Slack iğnesiyle aynı dağınıklığı kümede yeniden üretir.

!!! warning "Sık yapılan hata"

    Üretim takma adını eval raporunu okumadan yeni sürüme çevirmek. Takma ad bir yayın işlemidir.

    A/B kolunu bilet kimliği yerine rastgele istek bazında bölmek. Aynı bilet iki politika görür ve temsilci çelişen cümleleri kaydeder.

!!! tip "Bulutta yapmak"

    Yönetilen bir MLflow veya sağlayıcı prompt deposu sürüm ekranını hazır verir. Takma adın kim tarafından çevrildiği ve eval raporunun bağlantısı yine sizin denetim kaydınızdır.

## Kontrol

- [ ] Bir şablon sürümünün neden değiştirilemez olduğunu takma ad üzerinden anlatabiliyorum.
- [ ] A/B bölme anahtarının bilet kimliği olmasının gerekçesini yazabiliyorum.
- [ ] Şablonda sır ve güncel fiyat tutmadığımı kontrol ettim.

## Daha fazlası

MLflow 3.18.1 çağrılarının pinlendiği tablo [sürüm tablosundadır](../ek/surum-tablosu.md).

- [MLflow prompt oluşturma](https://mlflow.org/docs/latest/genai/prompt-registry/create-and-edit-prompts/)
- [MLflow Prompt Registry](https://mlflow.org/docs/latest/genai/prompt-registry/)
