---
title: "Modül 17.8 — Hallucination"
description: "Kaynağa bağlama, ret, yedek model ve devre kesici ile uydurma cevabı sınırlamak."
tags: [llmops, hallucination, guvenilirlik]
level: ileri
duration: 30 dk
---

# Modül 17.8 — Hallucination

!!! abstract "Bu bölümde"

    - Cevabı getirilen parçanın kimliğine bağlarsınız.
    - Bağlam yoksa modelin susmasını işletirsiniz.
    - Yedek model ve devre kesiciyi kalite sinyaline bağlarsınız.

## Neden

Asistan, olmayan bir kampanya kodu uydurdu ve üç temsilci aynı kodu müşteriye iletti. Bağlamda kampanya diye bir parça yoktu. Model, akıcı cümle kurma eğilimiyle boşluğu doldurdu. Hallucination, kaynağı olmayan iddianın kendinden emin yazılmasıdır. Destek işinde etkisi hatalı taahhüt ve geri alınan işlem maliyetidir.

Ekip ilk tepki olarak aynı isteği üç kez yeniden denedi. Üç deneme de farklı kodlar üretti. Yeniden deneme, kaynak yokken uydurmayı çoğaltır. Doğru davranış, parçanın kimliği yoksa kısa bir ret ve temsilciye 'bilgi tabanında yok' notudur. Güvenilirlik deseni ancak bu retten sonra yedek modeli veya insan kuyruğunu konuşur.

## Kavram

Grounding, cevaptaki iddiayı belirli bir parça kimliğine bağlamaktır. Kullanıcıya görünen cevap kaynak yolunu veya belge sürümünü taşır. Kimlik yoksa cevap yayınlanmaz. Bu kural evaldeki faithfulness ile aynı kapıya çıkar. Üretimde kural senkron çalışır, eval ise sürüm değişince kümenin tamamına bakar. İkisi birbirinin yerine geçmez.

Ret, bir hata mesajı değil, doğru bir ürün davranışıdır. Ret metni sabittir ve yeni bir sayı uydurmaz. Ret oranı izlenir. Ani yükseliş, indeks damgasının yanlış olduğunu veya sorgu filtresinin her şeyi elediğini gösterir. Ani düşüş, ret kuralının kapatıldığını gösterebilir. Destek yöneticisi ret oranını kalite toplantısında okur.

Yeniden deneme yalnızca geçici bir altyapı hatasında anlamlıdır. Zaman aşımı ve 429 yanıtı yeniden denenebilir. Düşük faithfulness yeniden denenmez. Yedek model, birincil model hata verirse veya gecikme bütçesini aşarsa devreye girer. Yedek daha küçük veya başka bir sağlayıcı olabilir. Yedek de aynı şema ve aynı kaynak zorunluluğuna tabidir. Küçük model, kaynağı olmayan iddiayı daha kısa yazabilir. Bu, iddiayı doğru yapmaz.

Circuit breaker, devre kesici, art arda başarısızlıkta çağrıyı kesen desendir. Başarısızlık burada beş yüz hataları ve şema retlerinin ani artışı olabilir. Kesici açıkken asistan yeni uydurma üretmez, bileti insan kuyruğuna bırakır. Kesici kapanınca trafik kademeli döner. Canary Deployment, trafiğin küçük bir dilimine yeni sürümü vermektir ve kesici ile birlikte düşünülür. Yeni prompt önce küçük dilimde grounding oranına bakar.

```mermaid
stateDiagram-v2
  [*] --> BaglamVar
  BaglamVar --> Kaynakli: "kimlik tamam"
  BaglamVar --> Ret: "kimlik yok"
  Kaynakli --> Yedek: "gecikme asildi"
  Yedek --> Kesik: "ust uste ret"
  Kesik --> InsanKuyrugu: "bilet devri"
  Kaynakli --> [*]
```

Nasıl okunur? Bağlam kimliği tamamsa cevap kaynaklı duruma geçer. Kimlik yoksa ret durumu çalışır. Gecikme aşımı yedek modele, üst üste ret ise insan kuyruğuna gider.

![Eval radarında faithfulness ekseni](../assets/svg/s17-3-eval-radar.svg)

*Şekil. Faithfulness düşünce uydurma iddia artmış olabilir. Tek eksen yine de yayın kararı değildir.*

## Uygulama

Kaynak kimliği boşsa sabit ret döner. Bu işlev yeni bir kampanya kodu üretmez.

```python
RET = "Bilgi tabaninda bu soru icin kaynak yok. Temsilci inceleyecek."


def cevapla(parcalar: list[dict], metin: str) -> dict:
    kimlikler = [p["id"] for p in parcalar if p.get("id")]
    if not kimlikler:
        return {"durum": "ret", "metin": RET, "kaynaklar": []}
    return {"durum": "kaynakli", "metin": metin, "kaynaklar": kimlikler}
```

Çağıran katman, `durum` alanı `ret` ise modeli ikinci kez çağırmaz. Yedek model yolu yalnızca birincil çağrı zaman aşımına düşerse açılır ve aynı `cevapla` işlevinden geçer. Devre kesici sayacı şema retlerini ve boş kaynakları ayrı ayrı tutar.

!!! warning "Sık yapılan hata"

    Kaynak yokken sıcaklığı düşürüp yeniden denemek. Daha kararlı bir uydurma hâlâ uydurmadır.

    Yedek modeli şema kontrolünden muaf tutmak. Kısa cevap da yanlış taahhüt taşıyabilir.

!!! tip "Bulutta yapmak"

    Yönetilen bir model yönlendiricisi yedek sağlayıcıyı hazır tutabilir. Ret metni, hangi hatanın yeniden deneneceği ve kesicinin eşiği sizin güvenilirlik kaydınızdadır.

## Kontrol

- [ ] Kaynaksız bir soruda sabit ret metni dönüyor ve ikinci model çağrısı yok.
- [ ] Kaynaklı cevapta en az bir parça kimliği görünüyor.
- [ ] Devre kesici eşiği şema retleri için ayrı tanımlı.

## Daha fazlası

Güvenilirlik desenleri, maliyet sayfasındaki yönlendirme ile birlikte okunur.

- [MLflow GenAI](https://mlflow.org/docs/latest/genai/)
- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
