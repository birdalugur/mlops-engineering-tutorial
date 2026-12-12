---
title: "Modül 19 — AgentOps"
description: "Araç kullanan çok adımlı agent'ı bütçe, iz ve onay sınırlarıyla işletmenin çerçevesi."
tags: [agentops, llmops, arac]
level: ileri
duration: 30 dk
---

# Modül 19 — AgentOps

!!! abstract "Bu bölümde"

    - İş akışı ile serbest agent'ın sınırını çizersiniz.
    - Her çalıştırmayı trajectory, maliyet ve onay ile okursunuz.
    - Riskli aracı insan onayına bağlarsınız.

## Neden

Destek platformunda bir deneme agent'ı, 'biletleri temizle' hedefiyle çalıştı. Beklenen adım kayıtları okumaktı. İz olmadığı için kimse ara adımda bir silme aracının çağrıldığını göremedi. Sabah üç bilet kayıttan düşmüştü. Son cümle kibardı: 'temizlik tamam'. Trajectory olsaydı ikinci adımda beklenen 'oku', gözlenen 'sil' diye durur ve koşu dururdu. Şekildeki tablo tam olarak bu gizlenmeyi anlatır.

AgentOps, bu döngüyü üretime alırken bütçe, zaman aşımı ve yetkiyi zorunlu kılar. Her hedef serbest agent istemez. Sabit adımlar iş akışı olarak kalır. Belirsiz adımlar, allowlist ve tavan ile agent olur. Bu modül saldırı metni vermez. Araç çıktısını veri sayan, yan etkiyi onaya bağlayan savunma desenini işletir.

## Kavram

Agent, hedefe göre araç seçen ve birden fazla adım üreten döngüdür. İş akışı, adımları önceden yazılmış süreçtir. İkisi arasında araçlı ama onaylı adımlar durur. Spektrum soldan sağa belirsizlik arttıkça denetimin de arttığını söyler. ReAct, düşünce ile aracı sırayla yazan bir döngü adıdır. Planlama, adımları baştan listeleyip sonra yürüten yoldur. Çoklu agent, işi birden fazla role böler ve koordinasyon maliyeti ekler. Bölme, tek döngünün taşımadığı bir uzmanlık varsa anlamlıdır.

Model Context Protocol, MCP, aracın ve bağlamın istemci ile sunucu arasında standart taşınmasıdır. A2A, agent'lar arası görev devri için anılan bir protokol adıdır. Protokol, yetkiyi kendiliğinden daraltmaz. Sunucu allowlist'te değilse çağrı kurulmaz. Araç şeması, argümanların tiplerini yazar. Şema dışı argüman çalışmaz.

İşletim dört sınır koyar. Adım tavanı sonsuz döngüyü keser. Token bütçesi bir çalıştırmanın faturasını sınırlar. Zaman aşımı takılı aracı bırakır. Onay, silme, ödeme ve dış yazma için insan kapısıdır. Okuma araçları sandbox içinde ve salt okunurdur. Bu sınırlar çerçeveden bağımsızdır. LangGraph, OpenAI Agents SDK, CrewAI veya Pydantic AI değişse de sınırlar kalır.

Destek Talepleri Zekâ Platformunda varsayılan yol hâlâ RAG asistanı ve klasik öncelik modelidir. Agent, runbook adımları bilete göre değişiyorsa ve her araç adlandırılmışsa eklenir. Eklenince eval, son cümleye bakmakla yetinmez. Beklenen araç sırası ile gözlenen sıra karşılaştırılır. Yanlış araç, doğru cümleyle gizlenebilir. Tamamlanma, izlenebilir koşu, bütçe, zaman aşımı ve riskli araçta onaydır.

```mermaid
flowchart LR
  A["Hedef"] --> B{"Adimlar belli mi?"}
  B -->|"evet"| C["Is akisi"]
  B -->|"hayir"| D["Sinirli agent"]
  D --> E["Arac allowlist"]
  E --> F["Trajectory izi"]
```

Nasıl okunur? Hedef, adımları belliyse iş akışına iner. Belli değilse sınırlı agent allowlist'ten geçer ve her koşu trajectory izine yazılır.

![Modül 19 kapak görseli: AgentOps](../assets/svg/s19-banner.svg)

*Şekil. Modül, araç, iz, bütçe ve onay işletimini kapsar.*

![Modül 19'un kurs haritasındaki yeri](../assets/svg/s19-konum.svg)

*Şekil. Agent işletimi, LLM sunumundan sonra ve kariyer modülünden önce durur.*

![İş akışından agent'a spektrum](../assets/svg/s19-1-workflow-agent.svg)

*Şekil. Sabit adımlar iş akışı olarak kalır. Belirsizlik arttıkça denetim de artar.*

## Uygulama

Koşu, tavanları baştan alır. Tavan dolunca araç çağrısı yapılmaz.

```python
def kosu_ac(butce_token: int, adim_tavan: int, zaman_asimi_s: int) -> dict:
    if min(butce_token, adim_tavan, zaman_asimi_s) < 1:
        raise ValueError("tavan")
    return {"harcanan": 0, "adim": 0, "butce": butce_token, "adim_tavan": adim_tavan, "zaman_asimi_s": zaman_asimi_s}
```

Destek denemesinde silme aracı bu sözlüğe hiç eklenmez. Okuma aracı sandbox kimliğiyle eklenir. Her adım `adim` sayacını artırır ve trajectory satırına beklenen ile gözlenen araç adını yazar.

!!! warning "Sık yapılan hata"

    Son cümle kibarsa koşuyu başarılı saymak. Araç sırası yanlışsa görev başarısızdır.

    Her runbook'u serbest agent yapmak. Üç sabit adım, iş akışı olarak daha izlenebilir kalır.

!!! tip "Bulutta yapmak"

    Yönetilen bir agent çerçevesi döngüyü hazır verebilir. Allowlist, bütçe ve onay kapısı sizin işletim kaydınızdadır. Çerçeve bu üçünü destek biletinizin riskine göre doldurmaz.

## Kontrol

- [ ] Bir hedefi iş akışı veya sınırlı agent diye ayıran cümlem var.
- [ ] Örnek koşuda adım tavanı ve token bütçesi yazıyor.
- [ ] Silme gibi yan etkili araç listede yok veya onaya bağlı.

## Daha fazlası

Spektrumun eval karşılığı trajectory sayfasındadır.

- [Model Context Protocol](https://modelcontextprotocol.io/introduction)
- [Temporal](https://docs.temporal.io/)
