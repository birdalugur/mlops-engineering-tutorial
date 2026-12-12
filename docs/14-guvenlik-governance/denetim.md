---
title: "Modül 14.9 — Denetim izi"
description: "Karar kaydını, okunur gerekçeyi ve insan gözetimini aynı denetim izinde birleştirir."
tags: [denetim, iz, gozetim]
level: ileri
duration: 25 dk
---

# Modül 14.9 — Denetim izi

!!! abstract "Bu bölümde"

- Kararın hangi model sürümü ve hangi istek kimliğiyle çıktığını yazarsınız.
- Gözetmenin kabul, ret veya bekletme gerekçesini izle bağlarsınız.
- Sır erişimini gövdeyi dökmeden metadata günlüğüne alırsınız.

## Neden

Bir müşteri, reddedilen kredi ön elemesine itiraz etti. Ekip, o günün HTTP 200 satırlarını açtı. Satırlarda model sürümü, girdi özeti ve gözetmen yoktu. Aynı gün iki imaj yayınlanmıştı. Hangi imajın o isteği cevapladığı bilinmiyordu. İtiraz dosyası, yeşil sağlık kontrolüyle kapandı. Müşteri, kararın sahibini sormaya devam etti. Olay, iznin var olmasıydı. İz, kararın kimliğini taşımıyordu.

Denetim izi, audit trail adıyla da anılır. İz, kim, ne yaptı, hangi model sürümü, hangi veri görüntüsü, hangi istek kimliği ve hangi gözetim eylemi alanlarını tutar. Açıklanabilirlik, operatörün okuduğu gerekçenin model sürümüne bağlı olmasıdır. İnsan gözetimi, adı yazılmış bir kişinin kararı durdurması veya değiştirmesidir. Gerekçe kısa bir başlık olarak kalmaz.

## Kavram

İz satırı eklenir, eski satırın üzerine yazılmaz. Her satır bir önceki özetini taşır. Özet, satırın gövdesinden hesaplanır. Gövde sıralı ve kararlı biçimde yazılır ki aynı olay aynı özeti versin. Satırda sırrın değeri, ham kişisel veri ve tam girdi metni durmaz. İstek kimliği, model sürümü ve veri görüntüsünün kimliği durur. Kimlikler, kaydı yeniden kurmaya yeter. İçerik, gizlilik sayfasındaki amaç kaydına bağlı kalır.

Açıklanabilirlik, operatörün ekranda okuduğu kısa gerekçedir. Gerekçe, o sürümün hangi sinyal grubuna baktığını ve eşiğin nerede durduğunu söyler. Öznitelik atfı gibi yöntemler bu gerekçeyi besleyebilir. Bu sayfa bir atıf kütüphanesi kurmaz. Kurulan şey, gerekçenin boş bırakılamamasıdır. Gerekçe on iki karakterden kısa ise kayıt durur. Metin, operasyon kaydıdır. Hukuki sonuç resmi metinden okunur.

İnsan gözetimi üç eylem bilir: kabul, ret, beklet. Eylemi yazan kişinin adı boş olamaz. Beklet, kararın otomatik akıştan çıktığını ve sahibinin belli olduğunu söyler. Kubernetes denetim politikası, sır kaynaklarına Metadata düzeyinde bakar. Bu düzey çağrının olduğunu yazar, sırrın gövdesini dökmez. Sağlık uçları None düzeyinde kalabilir. Politika, kümenin denetim dosyasına bağlanır. Bağlantının yolu kurulum belgesindedir.

İtiraz dosyası açılınca ilk bakılan yer izdir. İzden model sürümü, istek kimliği ve gözetmen eylemi okunur. Üçünden biri boşsa dosya eksik kapanır. Eksik kapanış açık kalır. Sağlık kontrolü ayrı satırda durur.

```mermaid
sequenceDiagram
  participant Kullanici as Kullanıcı
  participant Servis as Servis
  participant Model as Model
  participant Iz as Denetim izi
  participant Gozetmen as Gözetmen
  Kullanici->>Servis: karar isteği
  Servis->>Model: sürüm ve girdi özeti
  Model-->>Servis: skor
  Servis->>Iz: kim, sürüm, istek kimliği
  Gozetmen->>Iz: gerekçe ve eylem
```

Nasıl okunur? İstek servisten modele gider, skor izde sürüm ve istek kimliğiyle durur. Gözetmen aynı ize gerekçe ve eylem yazar.

![Yayın öncesi uyum dosyası](../assets/svg/s14-4-uyumluluk.svg)

*Şekil. İnsan gözetimi ve log saklama, uyum dosyasının yedinci ve sekizinci satırlarıdır.*

## Uygulama

Yerel betik iki olayı birbirine özet zinciriyle bağlar ve gözetmen eylemini gerekçesiz kabul etmez. Kubernetes örneği sır erişimini Metadata düzeyinde tutar. Bulut örneği iz alanlarının adlarını sabitler. Betik sırrın değerini yazmaz.

=== "Yerel"

    ```python
    import hashlib
    import json


    def satir(onceki: str, olay: dict) -> dict:
        govde = json.dumps(olay, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        ozet = hashlib.sha256((onceki + "\n" + govde).encode("utf-8")).hexdigest()
        return {"onceki": onceki, "olay": olay, "ozet": ozet}


    def insan_karari(karar_id: str, eylem: str, gerekce: str, kim: str) -> dict:
        if eylem not in {"kabul", "red", "bekle"}:
            raise ValueError("eylem kabul, red veya bekle olmali")
        if len(gerekce.strip()) < 12 or not kim.strip() or not karar_id.strip():
            raise ValueError("kim, karar ve gerekce zorunlu")
        return {"karar": karar_id.strip(), "eylem": eylem, "gerekce": gerekce.strip(), "kim": kim.strip()}


    if __name__ == "__main__":
        ilk = satir("kok", {"eylem": "skor", "surum": "denetim", "istek": "i-1"})
        ikinci = satir(ilk["ozet"], {"eylem": "bekle", "kim": "gozetmen"})
        assert ikinci["onceki"] == ilk["ozet"]
        karar = insan_karari("i-1", "bekle", "sinir skor, insan bakacak", "gozetmen")
        assert karar["eylem"] == "bekle"
        print(ikinci["ozet"][:12])
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: audit.k8s.io/v1
    kind: Policy
    rules:
      - level: Metadata
        resources:
          - group: ""
            resources: ["secrets"]
      - level: None
        nonResourceURLs:
          - "/healthz*"
          - "/readyz*"
    ```

=== "Bulut"

    ```yaml
    audit_fields:
      - actor
      - action
      - model_version
      - data_snapshot
      - request_id
      - oversight
    secret_body: omitted
    ```


!!! warning "Sık yapılan hata"

- Yalnızca HTTP 200 günlüğü tutup model sürümünü yazmamak. İtiraz dosyası sürümü bulamaz.
- Gözetmen adını boş bırakıp otomatik kararı insan onaylı saymak. Eylem, ad ve gerekçe ister.

!!! tip "Bulutta yapmak"

Yönetilen günlük hizmeti aynı alan adlarını saklar. Saklama süresi hizmetin kendi ayarıdır, bu sayfa süre yazmaz. Sır çözme çağrısı bulut günlüğünde kim ve anahtar kimliği olarak durur. Gövde günlüğe kopyalanmaz. İz alanlarının listesi yereldekiyle aynı kalır ki itiraz dosyası ortam değiştirince dağılmasın.

## Kontrol

- [ ] İki denetim satırının özet zinciriyle bağlandığını gördüm.
- [ ] Gözetmen eyleminin gerekçe ve ad istediğini yazdım.
- [ ] Sır günlüğünün Metadata düzeyinde kaldığını not ettim.

## Daha fazlası

- [Kubernetes denetim kaydı](https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/)
- [Kubernetes günlükleri](https://kubernetes.io/docs/concepts/cluster-administration/logging/)
- [Sorumlu AI](sorumlu-ai.md)
- [Risk çerçeveleri](risk-yonetimi.md)
