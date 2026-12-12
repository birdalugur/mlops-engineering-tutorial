---
title: "Modül 19.2 — Çerçeveler ve işletim"
description: "Çerçeveyi değiştirirken durum, onay ve dayanıklı çalıştırmayı yerinde tutmak."
tags: [agentops, langgraph, temporal]
level: ileri
duration: 30 dk
---

# Modül 19.2 — Çerçeveler ve işletim

!!! abstract "Bu bölümde"

    - Çerçeveyi durum ve yan etki sözleşmesiyle seçersiniz.
    - Uzun işi dayanıklı çalıştırmaya alırsınız.
    - Onay beklerken token yakmamayı kayda yazarsınız.

## Neden

İlk çerçeve bellekte durum tutuyordu. Pod yeniden başlayınca yarıdaki runbook başa sardı ve aynı okuma aracını ikinci kez çağırdı. Sonuç doğru göründü, maliyet ikiye katlandı, bilet notu iki kez yazıldı. Dayanıklı çalıştırma olsaydı adım kimliği kaldığı yerden sürerdi.

Çerçeve değiştirme haftasında ekip durumu yeni kütüphanenin özel nesnesine gömdü. Dışa aktarım kalkınca eval trajectory'si okunamaz oldu. İşletim sözleşmesi çerçeveden önce yazılır: adım kaydı, araç şeması, onay sinyali, bütçe. LangGraph, OpenAI Agents SDK, CrewAI veya Pydantic AI bu sözleşmeyi taşıyorsa adaydır.

## Kavram

Çerçeve, döngüyü ve durum makinesini kuran kütüphanedir. Seçim ölçütü üçtır. Birincisi, her adımın dışa aktarılabilir bir kaydı vardır. İkincisi, araç çağrısı sizin allowlist işlevinizden geçer, çerçevenin kısayolundan değil. Üçüncüsü, süreç ölünce durum kaybolmaz veya iş baştan ve yan etkisiz şekilde yeniden kurulur. Üçünü vermeyen çerçeve demo olarak kalır.

Temporal, uzun ve onaylı işler için anılan dayanıklı çalıştırma sistemidir. Onay beklerken çalışan süreç token üretmez. Sinyal gelince kaldığı adımdan sürer. Destek iadesi bu desene uyar: agent araştırma yapar, insan onaylar, araç bir kez çalışır. Aynı sinyal iki kez gelse de araç ikinci kez para hareketi yapmaz. Bu, idempotent anahtardır.

Kuyruk, Temporal yoksa da aynı sözleşmeyi küçük ölçekte taşır. Her görev bir kimlik, bir adım numarası ve bir durum dosyasıdır. Çalışan, dosyayı okur, bir adım ilerletir, dosyayı yazar. Çökme, dosyadaki adımdan devam eder. Dosya, çerçevenin özel bellek formatı değildir. JSON yeterlidir.

Sürüm, çerçeve sürümü ile araç şeması sürümünü birlikte pinler. Çerçeve yükseltmesi eval trajectory'sini yeniden koşar. Geçmeyen yükseltme üretim takma adını almaz. Destek platformunda agent işi ayrı bir servistir. RAG asistanı bu servise zorunlu bağımlı değildir. Agent kapalıyken politika cevabı ayakta kalır.

```mermaid
sequenceDiagram
  participant Kuyruk as "Gorev kaydi"
  participant Agent as "Agent adimi"
  participant Insan as "Onay"
  participant Arac as "Idempotent arac"
  Kuyruk->>Agent: "Adim n"
  Agent->>Insan: "Yan etki talebi"
  Insan-->>Arac: "Onay sinyali"
  Arac-->>Kuyruk: "Adim n bitti"
```

Nasıl okunur? Görev kaydı agent adımını başlatır. Yan etki, insan sinyalinden önce araca gitmez. Araç bitince kayıt bir sonraki adıma geçer.

![Spektrumun sağındaki agent, dayanıklı kayda ihtiyaç duyar](../assets/svg/s19-1-workflow-agent.svg)

*Şekil. Serbest agent kutusu, bütçe ve iz olmadan işletilmez.*

## Uygulama

Adım dosyası, çerçevenin özel nesnesi yerine açık durumdur.

```python
import json
from pathlib import Path


def adim_yaz(yol: Path, gorev: str, adim: int, durum: str) -> None:
    yol.write_text(json.dumps({"gorev": gorev, "adim": adim, "durum": durum}), encoding="utf-8")
```

Yeniden başlayan çalışan bu dosyayı okur. `durum` değeri `onay_bekliyor` ise model çağrılmaz. Onay sinyali gelince `adim` artar ve araç bir kez çalışır. Araç anahtarı `gorev` ile `adim` çiftidir. Aynı çift ikinci kez yan etki üretmez.

!!! warning "Sık yapılan hata"

    Onay beklerken modeli döngüde tutmak. Bekleme, token yakmaz. Sinyal gelince sürer.

    Durumu yalnızca çerçevenin bellek nesnesinde tutmak. Pod düşünce trajectory ve yan etki sınırı kaybolur.

!!! tip "Bulutta yapmak"

    Yönetilen bir dayanıklı çalıştırma hizmeti sinyal ve yeniden denemeyi üstlenir. Hangi adımın onay istediği ve hangi anahtarın idempotent olduğu sizin görev kaydınızdadır.

## Kontrol

- [ ] Görev dosyasında adım numarası ve durum var.
- [ ] Onay beklerken yeni model çağrısı olmuyor.
- [ ] Aynı görev ve adım çifti ikinci kez yan etki üretmiyor.

## Daha fazlası

Dayanıklı çalıştırma belgesi Temporal üzerindedir. Çerçeve belgesi LangGraph üzerindedir.

- [Temporal](https://docs.temporal.io/)
- [LangGraph](https://langchain-ai.github.io/langgraph/)
