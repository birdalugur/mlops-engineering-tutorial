---
title: "Modül 17.6 — LLM observability"
description: "İz, token maliyeti, gecikme ve kullanıcı geri bildirimini tek istekte birleştirmek."
tags: [llmops, izleme, otel]
level: ileri
duration: 30 dk
---

# Modül 17.6 — LLM observability

!!! abstract "Bu bölümde"

    - Bir istek için getirme ve üretim spanlerini ayırırsınız.
    - Token ve gecikmeyi bilet kimliğiyle kaydedersiniz.
    - Kullanıcı geri bildirimini aynı ize bağlarsınız.

## Neden

Aylık fatura beklenenin iki katı geldi. Kimse hangi promptun, hangi indeksin ve hangi ekibin yaktığını gösteremedi. Günlükler serbest metin halindeydi, kişisel veri ile token sayısı aynı satırda duruyordu. Maliyet sorusu bir hafta süren elle okumaya döndü.

Aynı hafta gecikme şikayeti geldi. Toplam süre yüksek görünüyordu, ilk token süresi ise normaldi. Darboğaz üretimde değil, geniş getirmenin bağlamı şişirmesindeydi. Span ayrımı olmasaydı ekip modeli büyütmeye çalışacaktı. Gözlemlenebilirlik, doğru katmana bakmayı sağlar. Observability, metriğin, izin ve günlüğün birlikte okunmasıdır.

## Kavram

Bir LLM isteği tek bir log satırı değildir. Kök span bilet kimliğini, istemci ekibini ve prompt sürümünü taşır. Çocuk spanler sorguyu, yeniden sıralamayı ve üretimi ayırır. Her span süre, durum ve token sayısını yazar. OpenTelemetry GenAI anlam uzlaşısı alan adlarını ortaklaştırır. MLflow Tracing, Langfuse, LangSmith ve Arize Phoenix bu ağacı gösteren ürünlerdir. MLflow 3.18.1 izi deney kaydıyla aynı arayüzde tutabilir. Ürün seçimi, spanlerin dışa aktarılabilir olmasına bakarak yapılır.

Maliyet alanları girdi tokeni, çıktı tokeni ve önbellekten gelen token diye ayrılır. Şekildeki örnek bir RAG isteğinde sistem payı küçük, getirilen bağlam payı büyüktür. Paylar örnektir. Sizin iziniz gerçek payı yazar. Bütçe alarmı ekip ve iş anahtarı bazında kurulur. Tek bir global eşik, bir ekibin deneyi diğer ekibin üretimini susturabilir.

Gecikme ikiye ayrılır. İlk tokene kadar geçen süre kullanıcıya ilk cevabın ne zaman göründüğünü söyler. Toplam süre, uzun cevabın kuyruğu ne kadar tuttuğunu söyler. İkisi farklı spanlerde şişer. Getirme span'i yavaşsa indeks ve aday sayısı sorgulanır. Üretim span'i yavaşsa model ve çıktı uzunluğu sorgulanır.

Geri bildirim, temsilcinin 'kaynak işe yaradı' veya 'kaynak yanlış' işaretidir. İşaret, iz kimliğine yazılır. Böylece düşük puanlı izler eval kümesine aday olur. Günlüğe ham müşteri cümlesi olduğu gibi düşmez. Kişisel veri maskesi iz yazılmadan önce uygulanır. Destek platformunda maske, e-posta, telefon ve müşteri numarasını değiştirir. Maskesiz iz, gözlemi ikinci bir veri ihlaline çevirir.

```mermaid
sequenceDiagram
  participant Api as "Asistan API"
  participant Iz as "Iz toplayici"
  participant Get as "Getirme"
  participant Model as "Uretim"
  Api->>Iz: "Kök span"
  Iz->>Get: "Arama span"
  Get-->>Iz: "Parca sayisi"
  Iz->>Model: "Uretim span"
  Model-->>Iz: "Token ve sure"
```

Nasıl okunur? API kök span'i açar, getirme ve üretim ayrı çocuk span olarak döner. Token ve süre, kök satırda birleşmeden önce kendi spanlerinde yazılır.

![Örnek RAG isteğinde token payları](../assets/svg/s17-5-maliyet-token.svg)

*Şekil. Paylar örnektir. Getirilen bağlam bu örnekte en büyük dilimdir.*

## Uygulama

Kök kaydın alanları sabittir. Aşağıdaki sözlük, iz toplayıcıya gitmeden önceki sözleşmedir.

```python
def kok_span(bilet: str, prompt_surum: str, indeks: str) -> dict:
    return {
        "bilet": bilet,
        "prompt_surum": prompt_surum,
        "indeks": indeks,
        "girdi_token": 0,
        "cikti_token": 0,
        "maskeli": True,
    }
```

Üretimde bu alanlar MLflow Tracing veya OpenTelemetry span özniteliklerine yazılır. `maskeli` alanı yanlışsa kayıt reddedilir. Red, kişisel verinin iz deposuna düşmesini keser. Gösterge paneli ekip ve prompt sürümü kırılımında token ve ilk token süresini çizer.

!!! warning "Sık yapılan hata"

    Ham promptu kişisel veriyle birlikte iz deposuna yazmak. Gözlem kopyası, asıl veri tabanıyla aynı gizlilik yükünü taşır.

    Yalnızca toplam gecikmeye bakıp modeli büyütmek. Yavaş span getirme ise darboğaz indekstir.

!!! tip "Bulutta yapmak"

    Yönetilen bir iz ürünü arayüzü ve saklamayı üstlenir. Hangi alanın maskeleneceği, hangi ekip anahtarının bütçe taşıdığı ve saklama süresi sizin politikanızdadır. Bulut bunu bilet şemanızdan çıkaramaz.

## Kontrol

- [ ] Örnek bir istekte getirme span'i ile üretim span'i ayrı süre taşıyor.
- [ ] Token sayıları ekip kırılımında görülebiliyor.
- [ ] İz örneğinde e-posta ve telefon maskeli.

## Daha fazlası

MLflow 3.18.1 iz API'sinin pinlendiği yer [sürüm tablosudur](../ek/surum-tablosu.md).

- [OpenTelemetry GenAI spanleri](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
- [Langfuse belgeleri](https://langfuse.com/docs)
