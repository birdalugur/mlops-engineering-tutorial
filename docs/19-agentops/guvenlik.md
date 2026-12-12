---
title: "Modül 19.5 — Güvenlik"
description: "Araç yetkisi, sandbox, insan onayı ve dolaylı enjeksiyonun etkisini savunma deseniyle sınırlamak."
tags: [agentops, guvenlik, onay]
level: ileri
duration: 35 dk
---

# Modül 19.5 — Güvenlik

!!! abstract "Bu bölümde"

    - Araç çıktısını talimat değil veri sayarsınız.
    - Yan etkiyi sandbox ve insan onayına bağlarsınız.
    - MCP sunucusunu pin ve allowlist ile sınırlarsınız.

## Neden

Agent, bilgi tabanından bir parça okuduktan sonra bilet silme aracını çağırdı. Parçanın içinde operasyon notu vardı ve model onu yapılacak iş gibi uyguladı. Bu sınıf dolaylı prompt injection diye anılır: güvenilmeyen içerik, kullanıcı cümlesinden değil araç veya belge çıktısından gelir. Etkisi, yetkisiz yan etki ve veri kaybıdır. Olayın kaydı, saldırı metnini çoğaltmadan şunu gösterdi: okuma aracı ile silme aracı aynı yetkideydi.

İkinci olayda MCP sunucusu üçüncü taraf bir katalogdan eklenmişti. Katalogdaki araç açıklaması geniş bir dosya okuma istiyordu. Açıklama incelenmeden allowlist'e girdi. Etki, başka bir kiracının notlarına erişim riskiydi. Savunma, sunucuyu pinlemek, aracı tek tek açmak ve dosya kökünü sandbox ile daraltmaktır. Bu sayfa zararlı örnek metin vermez.

## Kavram

Güven sınırları şekildedir: kullanıcı girdisi, model planı, araç yan etkisi, dış veri ve insan onayı ayrı kutulardır. Hiçbiri diğerinin yerine geçmez. Model planı niyettir, yetki değildir. Araç, niyeti ancak allowlist ve şema uygunsa uygular. Dış veri zehirli veya güncel olmayan olabilir. İnsan, yan etki kutusunun önündedir. Dolaylı enjeksiyon, dış veri kutusundan plan kutusuna talimat sızmasıdır. Savunma deseni, araç çıktısını veri kanalına yazmak ve o kanaldan yeni yetki türetmemektir.

Sandbox, aracın görebileceği dosya, ağ ve süreyi kısıtlar. Okuma aracı yalnızca bilgi tabanı kökünü görür. Ağ çıkışı yoktur. Süre dolunca süreç kesilir. Yan etki doğuran araç sandbox'ta bile onay ister. Onay ekranı, araç adını ve argüman özetini gösterir, ham müşteri verisini göstermez. Onaylayan kişi ile isteği başlatan kişi aynı kayıtta durur. Onaysız üretim çağrısı yoktur.

MCP sunucu güvenliği pin, sürüm ve araç bazlı allowlist'tir. Sunucu kimliği değişince liste yeniden incelenir. Araç açıklaması sistem promptuna eklenmez. Açıklama, kullanıcının görebileceği bir belgedir ve talimat önceliği taşımaz. Kimlik bilgisi sunucuya görev başına ve en dar kapsamla verilir. Uzun ömürlü yönetici anahtarı agent sürecinin ortamında durmaz.

İz, red ve onay kararını yazar. Kişisel veri maskelidir. Güvenlik testi, yasak aracın simülasyonda reddedildiğini kanıtlar. Test, gerçek bir istismar cümlesi taşımaz. Kanıt, allowlist işlevinin dönüşü ve onay kuyruğunun kaydıdır. OWASP LLM risk sınıflarından aşırı yetki ve prompt injection bu sayfanın etki çerçevesidir. Güncel liste resmi sayfadadır.

```mermaid
sequenceDiagram
  participant Veri as "Arac ciktisi"
  participant Model as "Plan"
  participant Izin as "Allowlist"
  participant Insan as "Onay"
  participant Arac as "Yan etki"
  Veri->>Model: "Veri kanali"
  Model->>Izin: "Arac adi"
  Izin->>Insan: "Yalnizca riskli is"
  Insan->>Arac: "Kayitli onay"
```

Nasıl okunur? Araç çıktısı modele veri kanalından gider. Plan, allowlist'ten geçmeden onaya ulaşmaz. Yan etki yalnızca kayıtlı onaydan sonra çalışır.

![Agent güven sınırları](../assets/svg/s19-2-tehdit.svg)

*Şekil. Model, araç ve dış veri ayrı ayrı güvenilmez. Dolaylı enjeksiyon araç çıktısından gelebilir.*

## Uygulama

Riskli araç, allowlist'te olsa bile onay kaydı olmadan çalışmaz.

```python
OKUMA = {"ara", "oku"}
RISKLI = {"iade_baslat"}


def calistir(ad: str, onayli: bool) -> str:
    if ad in OKUMA:
        return "sandbox"
    if ad in RISKLI and onayli:
        return "onayli"
    return "ret"
```

`calistir("iade_baslat", False)` ret döner. Ret, izde araç adı ve görev kimliğiyle durur. Argüman gövdesi yazılmaz. Sandbox yolu dosya kökünü bilgi tabanına kilitler. MCP pin listesinde olmayan sunucu bu işleve hiç gelmez.

!!! warning "Sık yapılan hata"

    Araç açıklamasını sistem talimatına yapıştırmak. Açıklama, güvenilmeyen metindir ve yetki genişletmez.

    Okuma ve silme araçlarını aynı role vermek. Dolaylı bir metin, geniş rolde yan etki üretir.

!!! tip "Bulutta yapmak"

    Yönetilen bir sır deposu ve onay hizmeti ekranı hazır verebilir. Hangi aracın sandbox, hangisinin onay istediği sizin tehdit modelinizdedir.

## Kontrol

- [ ] Onaysız iade çağrısı ret dönüyor ve izde argüman gövdesi yok.
- [ ] Okuma aracı bilgi tabanı kökünün dışını görmüyor.
- [ ] MCP sunucu pin'i değişince allowlist yeniden inceleniyor.

## Daha fazlası

Güncel risk listesi OWASP sayfasındadır. Bu sayfa exploit tarifi içermez.

- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Model Context Protocol](https://modelcontextprotocol.io/introduction)
