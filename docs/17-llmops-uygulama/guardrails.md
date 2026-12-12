---
title: "Modül 17.7 — Guardrails"
description: "Prompt injection, jailbreak ve OWASP LLM risklerini etki düzeyinde savunma desenine bağlamak."
tags: [llmops, guardrails, guvenlik]
level: ileri
duration: 40 dk
---

# Modül 17.7 — Guardrails

!!! abstract "Bu bölümde"

    - Risk sınıflarını etki olarak okur, saldırı metni yazmazsınız.
    - Belge kanalını talimat kanalından ayırırsınız.
    - Çıktıyı şema, yetki ve maske ile durdurursunuz.

## Neden

Destek asistanı bir runbook parçasını bağlama aldıktan sonra bilet notuna müşteri numarasını açık yazdı. Parça, operasyon notuydu ve model onu talimat gibi okumuştu. Araç listesinde 'not yaz' vardı ve en dar yetki tanımlanmamıştı. Olayın etkisi veri sızıntısı ve izinsiz kayıt değişikliğiydi. Kök neden, güvenilmeyen metin ile yetkili araçların aynı güven sınırında durmasıydı.

Başka bir gün kullanıcı serbest metinle politikanın dışına çıkılmasını istedi. Model, sistem metnindeki yasağı yok sayan bir üslup denedi. Bu sınıf jailbreak diye anılır: güvenlik politikasını devre dışı bırakma girişimi. Etkisi, politika dışı taahhüt ve marka riskidir. Savunma, sistem cümlesini daha uzun yazmakla bitmez. Ayrı bir denetim katmanı, şema ve insan onayı gerekir. Bu sayfa saldırı örneği vermez. Şekildeki kartlar risk sınıfı adıdır.

## Kavram

Guardrails, modelden önce ve sonra çalışan denetimlerdir. Önce maske ve konu sınırı, sonra şema ve politika kontrolü gelir. Prompt injection, güvenilmeyen metnin talimat gibi uygulanmasıdır. Metin kullanıcıdan veya belgeden gelebilir. Etki, politika bypass, yetkisiz araç çağrısı veya gizli metnin cevaba sızmasıdır. Savunma deseni kanal ayırmadır: sistem talimatı sabit kanaldadır, belge ve kullanıcı metni veri kanalındadır. Veri kanalındaki cümle araç çağırmaz. Araç çağrısı yalnızca şeması tanımlı ve allowlist içinde olan işlevlere gider.

Jailbreak, modelin güvenlik politikasını aşmaya yönelik etkileşim sınıfıdır. Etki, zararlı veya yasak çıktı ve politika dışı taahhüttür. Savunma, üretici modelin kendi yasağına ek olarak ayrı bir denetim modelidir. Llama Guard sınıfı sınıflandırıcılar, NeMo Guardrails ve Guardrails AI bu denetimi ürünleştirir. Denetim reddederse kullanıcıya kısa bir ret gider, araç çalışmaz, olay iz kimliğiyle sayılır. Ret oranı bir metriktir. Sıfır ret, denetimin hiç bakmadığı anlamına da gelebilir.

OWASP LLM risk sınıfları isim ve etki olarak okunur. Güncel tam liste resmi OWASP sayfasındadır, çünkü sıralama yenilenir. Şekilde kursun özetlediği sınıflar şunlardır. Prompt injection: talimat sınırının aşılması. Hassas veri sızıntısı: kişisel verinin veya sırrın cevapta belirmesi. Tedarik zinciri: model, eklenti veya belgenin güvenilmeyen kaynaktan gelmesi. Veri zehirleme: eğitim veya indeks verisinin kasıtlı bozulması. Aşırı yetki: modelin gerekenden geniş araçlara sahip olması. Aşırı güven: model çıktısının denetlenmeden işleme konması. Sistem prompt sızıntısı: iç politika metninin kullanıcıya dönmesi. Vektör zayıflığı: gömme ve indeks üzerinden yanlış veya zehirli parçanın gelmesi. Her sınıfın savunması aynı kapıya çıkar: en dar yetki, kaynak sabitleme, şema, maske ve iz.

Kişisel veri maskesi, modele gitmeden ve ize yazılmadan uygulanır. Çıktı şeması Pydantic modeli ile doğrulanır. Alan yoksa veya yasak bir iddia kalıbı varsa cevap kullanıcıya gitmez. Destek asistanında iade gün sayısı ancak bağlamdaki parçada varsa doldurulur. Araçların yan etkisi varsa çağrı onay kuyruğuna düşer. Sırlar sistem promptunda durmaz. Belge kaynakları pinlenir ve gözden geçirilir. Bu desenler exploit tarifi içermez. Amaç, sınırın nerede çizileceğini işletilebilir kılmaktır.

```mermaid
sequenceDiagram
  participant Kullanici as "Kullanici"
  participant Maske as "Maske"
  participant Model as "Model"
  participant Sema as "Sema"
  participant Arac as "Allowlist"
  Kullanici->>Maske: "Bilet metni"
  Maske->>Model: "Veri kanali"
  Model->>Sema: "Aday cevap"
  Sema->>Arac: "Yalnizca izinli islem"
  Arac-->>Kullanici: "Kayitli cevap"
```

Nasıl okunur? Bilet metni önce maskeden geçer, modele veri kanalı olarak gider. Aday cevap şemadan geçmeden allowlist aracına ulaşmaz. Kullanıcıya dönen ok, kaydedilmiş cevaptır.

![OWASP LLM risk sınıfları özet kartı](../assets/svg/s17-4-owasp.svg)

*Şekil. Kartlardaki isimler risk sınıfıdır. Exploit tarifi içermez.*

## Uygulama

Çıktı, şema tutmuyorsa yayınlanmaz. Aşağıdaki model dört öncelik ve bir gerekçe ister. Gerekçe boşsa kayıt düşer.

```python
from pydantic import BaseModel, Field


class AsistanCevap(BaseModel):
    kaynak_id: str = Field(min_length=3)
    metin: str = Field(min_length=1, max_length=1200)
    yan_etki: bool = False


def yayinla(ham: dict) -> AsistanCevap | None:
    try:
        cevap = AsistanCevap.model_validate(ham)
    except Exception:
        return None
    if cevap.yan_etki:
        return None
    return cevap
```

`yan_etki` doğruysa bu işlev cevap döndürmez. Onay kuyruğu ayrı bir iştir. Maske adımı bu işlevden önce e-posta ve telefonu değiştirir. Araç adı allowlist dışındaysa çağrı hiç kurulmaz. Denetim modeli reddederse `yayinla` çağrılmaz.

!!! warning "Sık yapılan hata"

    Sistem promptunu uzatıp başka denetim koymamak. Politika metni sızabilir ve tek başına yetki sınırı olmaz.

    Araç listesine hem aramayı hem iade başlatmayı aynı rolle vermek. Aşırı yetki, hatalı bir araç çağrısını para hareketine çevirir.

!!! tip "Bulutta yapmak"

    Yönetilen bir guardrail hizmeti sınıflandırıcıyı barındırabilir. Allowlist, şema ve hangi alanın maskeleneceği sizin tehdit modelinizdedir. Bulut sağlayıcının varsayılan filtresi destek biletinizin yan etki tanımını bilmez.

## Kontrol

- [ ] Belge kanalı ile talimat kanalını bir cümleyle ayırabiliyorum.
- [ ] Şema dışı bir cevap örneği kullanıcıya gitmeden reddediliyor.
- [ ] Yan etki doğuran araç, allowlist dışında veya onay kuyruğunda.

## Daha fazlası

Güncel risk listesi resmi sayfadadır. Şekildeki özet kart onun yerine geçmez.

- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Pydantic modelleri](https://docs.pydantic.dev/latest/concepts/models/)
