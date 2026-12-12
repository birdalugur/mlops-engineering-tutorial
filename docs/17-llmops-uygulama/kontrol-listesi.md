---
title: "Modül 17 — Kontrol listesi"
description: "Modülün tamam sayılması için gözlemlenebilir eval kapısı ve iz kanıtları."
tags: [llmops, kontrol, eval]
level: ileri
duration: 20 dk
---

# Modül 17 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Tamamlanma ölçütünü gözlemlenebilir maddelere bölersiniz.
    - Prompt değişiminin CI'da skor ürettiğini doğrularsınız.
    - İz ve maliyetin aynı sürüm kimliğini taşıdığını kontrol edersiniz.

## Neden

Modül, sayfalar bitti diye tamamlanmaz. Tamamlanma, bir prompt veya retriever değişikliğinin CI'da otomatik değerlendirilmesi ve bir isteğin iz ile maliyet panosunda görünmesidir. Bu iki kanıt yoksa bilgi okunmuş, işletim kurulmamıştır.

Destek Talepleri Zekâ Platformunda bu kanıt asistan içindir. Öncelik sınıflandırıcısının F1 kapısı ayrıdır ve burada yerine yazılmaz. Liste, capstone rubriğinin otomasyon ve güvenlik eksenlerine malzeme olur. Her madde, ekranda veya çıkış kodunda görülebilir.

## Kavram

Gözlemlenebilir madde, niyet cümlesi değildir. 'Eval düşünülür' bir madde olmaz. 'Şablon dosyası değişince şu iş çalışır ve eşik altında birleştirme durur' bir maddedir. Kanıt, işin bağlantısı veya çıkış kodudur. Aynı titizlik iz için de geçerlidir. 'Log bakılır' yetmez. Belirli bir bilet kimliği için getirme span'i, üretim span'i ve token alanları gösterilir.

Küme temsilidir. İade, iptal ve fatura başlıklarından soru vardır. Regresyon biletlerinden en az bir kayıt kümededir. Yargıç promptunun sürümü raporda yazar. İnsan puanı ile yargıç puanının ayrıldığı bir örnek not edilmiştir. Not yoksa kalibrasyon yapılmamış sayılır.

Güvenlik maddeleri etki ve denetim içindir. Şema dışı cevap reddedilir. Yan etki doğuran araç onay kuyruğundadır. İz örneğinde e-posta maskelidir. Sistem promptunda sır yoktur. Bu maddeler saldırı deneyi istemez. Kanıt, red kaydı ve maskeli satırdır.

Maliyet maddesi, örnek bir RAG isteğinin girdi ve çıktı tokenini ekip kırılımında gösterir. Önbellek anahtarı indeks damgasını içerir. Damga değişince eski cevabın dönmediği bir denemeyle kanıtlanır. Eksik madde, capstone sunumunda açık risk olarak söylenir. Gizlenen eksik, rubrikte güvenilirlik eksenini düşürür.

```mermaid
stateDiagram-v2
  [*] --> TaslakKanit
  TaslakKanit --> EvalGecti: "cikis kodu"
  EvalGecti --> IzGecti: "span ve token"
  IzGecti --> GuvenlikGecti: "maske ve sema"
  GuvenlikGecti --> Tamam: "uc kanit bir arada"
```

Nasıl okunur? Tamam durumu, eval çıkış kodu, iz span'i ve güvenlik kanıtı sırayla geçildikten sonra gelir. Üçünden biri yoksa durum tamam olmaz.

![OWASP LLM özet kartı](../assets/svg/s17-4-owasp.svg)

*Şekil. Kontrol listesindeki güvenlik maddeleri bu risk sınıflarının denetim karşılığıdır.*

## Uygulama

Kanıt dosyası küçük bir JSON olabilir. Eksik anahtar varsa modül tamam sayılmaz.

```python
GEREKLI = ("eval_cikis", "span_getirme", "span_uretim", "token", "maskeli", "sema_ret")


def tamam_mi(kanit: dict) -> bool:
    for anahtar in GEREKLI:
        if not kanit.get(anahtar):
            print(f"eksik {anahtar}")
            return False
    return kanit["eval_cikis"] == 0 and kanit["maskeli"] is True
```

`eval_cikis` sıfır, eşik üstü bir koşunun kodudur. Eşik altını da ayrıca görmüş olmanız laboratuvar maddesidir. İkisi aynı anahtarda birleşmez. Notlarınızda her iki koşunun bağlantısı durur.

!!! warning "Sık yapılan hata"

    Maddeyi 'biliyorum' diye işaretlemek. İşaret, çıkış kodu veya ekran görüntüsü olmayan maddede erken sayılır.

    Sınıflandırıcı F1 raporunu asistan eval'i yerine koymak. İki kapı iki artefakt içindir.

!!! tip "Bulutta yapmak"

    Kanıtları yönetilen CI ve iz ürününün bağlantıları olarak da saklayabilirsiniz. Yerel JSON, bulut hesabı olmadan aynı sözleşmeyi taşır.

## Kontrol

- [ ] Prompt değişikliği CI'da eval skoru üretiyor ve eşik altı birleşmeyi durduruyor.
- [ ] Örnek bir istekte getirme span'i, üretim span'i ve token sayısı aynı bilet kimliğinde görünüyor.
- [ ] İz örneği maskeli, şema dışı cevap reddediliyor ve önbellek anahtarı indeks damgasını içeriyor.

## Daha fazlası

Modül 18, bu izdeki üretim span'inin sunucu tarafını açar. Sürüm pinleri tablodadır.

- [MLflow GenAI](https://mlflow.org/docs/latest/genai/)
- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
