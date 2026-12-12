---
title: "Modül 10.2 — FastAPI"
description: "Girdi doğrulamalı, sağlık uçlu ve OpenAPI üreten ince bir model servisi yazar."
tags: ["fastapi", "pydantic", "openapi"]
level: ileri
duration: "25 dk"
---

# Modül 10.2 — FastAPI

!!! abstract "Bu bölümde"

    - Doğrulamasız bir uçta bozuk gövdenin 200 döndüğünü görürsünüz.
    - Sağlık ile hazır olmayı ve senkron skoru olay döngüsünden ayırırsınız.
    - Pydantic modeli OpenAPI şemasına kendiliğinden düşürürsünüz.

## Neden

Servis `POST /skor` alır ve gövdeyi sözlük sanır. İstemci `yas` alanını string gönderir, kod `float` ile toplar ve 500 döner. Başka bir istemci alanı hiç göndermez, kod 0 kabul eder ve 200 ile yanlış skor basar. İkisi de sözleşmesiz bir uçtur. Yük dengeleyici `/health` e bakmadan trafik verir. Model henüz yüklenmeden ilk istekler 500 olur, alarm geç açılır.

FastAPI bu ince katmanda sözleşmeyi Pydantic ile tutar, OpenAPI şemasını üretir, sağlık ile hazır olmayı ayırır. Ağır skor, olay döngüsünü kilitlemez. Bu servis, Triton veya KServe'in yerine geçen bir platform değildir. Sözleşmesi net, modeli tek süreçte olan bir yoldur.

## Kavram

İstek ve cevap ayrı modellerdir. `Field` aralığı, zorunlu alanı ve örneği şemaya yazar. FastAPI geçmeyen gövdeye 422 döner, skor fonksiyonu çalışmaz. Bu, sessiz sıfırın önüne geçer. OpenAPI, bu modellerden üretilir ve istemci ile sözleşme testi aynı şemayı okur. Şema evrimi [sözleşmeler](sozlesmeler.md) sayfasındadır. Yeni zorunlu alan, majör sürümdür.

Sağlık (`/healthz`) sürecin ayakta olduğunu söyler. Hazır ol (`/readyz`) modelin yüklendiğini söyler. Yük dengeleyici hazır ol uçuna bakar. Sağlık ucuna bakarsa model yüklenmeden trafik alır. Senkron `predict` çağrısı olay döngüsünü kilitler. Kısa CPU skoru bir thread havuzuna alınır. Uzun GPU skoru bu süreçte değil, bir model sunucusunda durur. FastAPI o sunucunun önünde ince bir kapı olarak da kalabilir.

Toplu uç, tek isteğin içinde bir liste alır ve sunucunun batch'inden farklıdır. Liste uzunluğu sınırlanır, aksi halde bir istemci bütün işçiyi tutar. Zaman aşımı ve gövde boyutu sınırı uygulama ayarındadır. Günlük, skorun kendisini değil, istek kimliğini ve gecikmeyi yazar. Ham özellik günlüğü ayrı bir karardır ve gizlilik filtresi ister.

```mermaid
sequenceDiagram
  participant Istemci as "İstemci"
  participant Api as "FastAPI"
  participant Model as "Model"
  Istemci->>Api: "gövde"
  Api->>Api: "şema doğrula"
  Api->>Model: "hazırsa skorla"
  Model-->>Istemci: "cevap"
```

Nasıl okunur? İstemci gövdeyi API'ye verir. API şemayı geçmeden modeli çağırmaz. Model hazır değilse hazır ol ucu trafiği zaten kesmiştir. Cevap oku ancak skor kutusundan döner.

![FastAPI'nin kolaylık eksenindeki yeri](../assets/svg/s10-3-serving-harita.svg)

*Şekil. FastAPI ince sözleşme için soldadır. Yüksek eşzamanlı GPU işi haritanın ölçek tarafındaki sunucuya gider.*

## Uygulama

Uç, negatif yaşı reddeder, sağlık ile hazır olmayı ayırır ve skoru fonksiyonun içinde üretir. Gerçek model yüklemesi `ready` bayrağını true yapar.

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()
hazir = {"model": False}


class Istek(BaseModel):
    yas: float = Field(ge=0)
    bakiye: float


class Cevap(BaseModel):
    skor: float


@app.get("/healthz")
def healthz() -> dict:
    return {"durum": "ayakta"}


@app.get("/readyz")
def readyz() -> dict:
    return {"hazir": hazir["model"]}


@app.post("/skor", response_model=Cevap)
def skor(istek: Istek) -> Cevap:
    return Cevap(skor=istek.yas + istek.bakiye)
```

Negatif yaş 422 döner ve toplam çalışmaz. `/healthz` model bayrağı false iken de ayakta der. `/readyz` false döner, yük dengeleyici bu ucu kullanır. Şema `/openapi.json` altındadır. Skor fonksiyonu ağırlaşırsa çağrı bir thread havuzuna alınır, olay döngüsü istek kabul etmeye devam eder.

!!! warning "Sık yapılan hata"

    - Yük dengeleyiciyi `/healthz` ucuna bağlamak. Süreç ayaktadır ama model henüz yüklenmemiştir. Trafik `/readyz` ile açılır.
    - Eksik alanı 0 sayıp 200 dönmek. Zorunlu alan şemadadır. Eksik gövde 422 alır, skor üretmez.

!!! tip "Bulutta yapmak"

    Bu servis bir konteyner olarak yönetilen Kubernetes'te veya bir uygulama platformunda çalışır. Platformun hazır ol sondası `/readyz` yoluna bakacak şekilde yazılır. Otomatik ölçek istek sayısına bakabilir. GPU gerekiyorsa süreç burada kalmaz, model sunucusuna geçer. Platformun dakika ücreti konsoldan okunur.

## Kontrol

- [ ] Eksik veya aralık dışı gövde 422 döner, skor fonksiyonu çalışmaz.
- [ ] Hazır ol ucu model yüklenmeden false döner ve trafik almaz.
- [ ] OpenAPI şeması istek modeliyle aynı alan adlarını gösterir.

## Daha fazlası

- [FastAPI](https://fastapi.tiangolo.com/)
- [Pydantic](https://docs.pydantic.dev/latest/)
