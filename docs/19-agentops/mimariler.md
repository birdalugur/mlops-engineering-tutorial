---
title: "Modül 19.1 — Agent mimarileri"
description: "ReAct, planlama, çoklu agent, MCP ve A2A kavramlarını denetim ihtiyacıyla seçmek."
tags: [agentops, mcp, mimari]
level: ileri
duration: 30 dk
---

# Modül 19.1 — Agent mimarileri

!!! abstract "Bu bölümde"

    - Döngü türünü belirsizliğe göre seçersiniz.
    - MCP sunucusunu allowlist ile sınırlarsınız.
    - Çoklu agent'ı koordinasyon maliyetiyle birlikte yazarsınız.

## Neden

Ekip, tek bir destek agent'ının hem öncelik yazmasını hem politikayı cevaplamasını hem de iade başlatmasını istedi. Üç işin hata modeli ayrıydı. Öncelik klasik modelde daha ölçülebilirdi. Politika RAG ile kaynak ister. İade yan etki doğurur. Hepsini tek döngüye koyunca trajectory okunmaz oldu ve bir hata diğerinin başarısını örttü.

Ayrıştırınca mimari sadeleşti. Öncelik model olarak kaldı. Politika RAG olarak kaldı. İade, onaylı tek adımlık bir araç oldu. Serbest döngü yalnızca runbook'un sırası bilete göre değişen vakalara kaldı. Mimari, her yeni protokol çıktığında değil, belirsizlik ve yan etki değişince güncellenir.

## Kavram

ReAct döngüsü her adımda kısa bir gerekçe ve bir araç çağrısı üretir. Gerekçe izde kalır, kullanıcıya ham düşünce olarak dökülmek zorunda değildir. Planlama döngüsü önce araç listesini yazar, sonra listeyi uygular. Liste, çalıştırmadan önce incelenebilir. Destek runbook'u çoğu zaman planlamaya yakındır çünkü adımlar belgededir. ReAct, belge dışı bir arama gerektiğinde devreye girer.

Çoklu agent, araştırmacı, yazıcı, denetçi gibi roller tanımlar. Her rolün aracı ayrıdır. Denetçi rolü yazma aracı taşımaz. Rol şişmesi, aynı işi iki kez token yakar. İki rol, tek rolün eval'de taşımadığı bir ayrım varsa açılır. A2A, bir agent'ın işi diğerine devretmesidir. Devir, görev kimliği ve bütçe kalanını taşır. Devir sonsuz döngüye girebilir. Adım tavanı devirleri de sayar.

MCP, araç sunucusunun keşfini ve çağrısını standartlaştırır. İstemci, sunucunun reklam ettiği her aracı otomatik açmaz. Açılanlar allowlist'tedir. Sunucu kimliği pinlenir. Sürümü değişen sunucu yeniden incelenir. Araç açıklaması da güvensiz metindir. Açıklama, sistem talimatının yerine geçmez. Argümanlar şema ile doğrulanır.

Seçim kaydı bir ADR'dir. Seçilmeyen döngü ve gerekçesi durur. Destek platformunda ADR'nin varsayılanı şudur: sabit runbook iş akışı, değişken araştırma sınırlı ReAct, para hareketi onaylı tek araç. Çoklu agent bu ADR'de yoktur, ta ki tek döngünün eval'i rol ayrımını gerektirene kadar.

```mermaid
flowchart TD
  A["Is"] --> B{"Sira belgede mi?"}
  B -->|"evet"| C["Planli akis"]
  B -->|"hayir"| D["ReAct"]
  D --> E{"Rol ayrimi sart mi?"}
  E -->|"evet"| F["Coklu agent"]
  E -->|"hayir"| G["Tek dongu"]
  C --> H["MCP allowlist"]
  G --> H
  F --> H
```

Nasıl okunur? Sırası belgede olan iş planlı akışa gider. Belirsiz iş ReAct'tir. Rol ayrımı şartsa çoklu agent açılır. Üç yol da MCP allowlist'te biter.

![İş akışı, araçlı adım, serbest agent ve iz](../assets/svg/s19-1-workflow-agent.svg)

*Şekil. Sağa gittikçe belirsizlik ve denetim birlikte artar.*

## Uygulama

Allowlist dışı araç adı reddedilir.

```python
ALLOW = {"ara", "oku", "ozetle"}


def cagri_izinli(ad: str) -> bool:
    return ad in ALLOW
```

`sil` ve `iade_baslat` bu kümede yoktur. İade ayrı bir onay işlevine gider ve bu işlevin dönüşü bir çağrı değil, kuyruk kaydıdır. MCP sunucu kimliği konfigurasyonda pinli bir dizidir. Pin dışı sunucudan gelen araç listesi yok sayılır.

!!! warning "Sık yapılan hata"

    MCP sunucusunun reklam ettiği her aracı açmak. Reklam, yetki kararı değildir.

    Çoklu agent'ı tek eval'i iyileştirmeden kurmak. Rol sayısı tokenı ve iz derinliğini büyütür.

!!! tip "Bulutta yapmak"

    Yönetilen bir protokol ağ geçidi sunucu pinini barındırabilir. Hangi aracın allowlist'te olduğu sizin ADR'nizdedir.

## Kontrol

- [ ] ReAct ile planlı akışın hangi işe uyduğunu örnekliyorum.
- [ ] Allowlist dışında bir araç adı reddediliyor.
- [ ] ADR'de seçilmeyen çoklu agent gerekçesi duruyor.

## Daha fazlası

Çerçevenin kendisi bir sonraki sayfada işletim sözleşmesine bağlanır.

- [Model Context Protocol](https://modelcontextprotocol.io/introduction)
- [LangGraph](https://langchain-ai.github.io/langgraph/)
