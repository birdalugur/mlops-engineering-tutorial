---
title: "Modül 19.6 — Hafıza"
description: "Kısa ve uzun vadeli hafızayı kiracı sınırı ve saklama süresiyle yönetmek."
tags: [agentops, hafiza, gizlilik]
level: ileri
duration: 25 dk
---

# Modül 19.6 — Hafıza

!!! abstract "Bu bölümde"

    - Kısa hafızayı görev ömrüyle sınırlarsınız.
    - Uzun hafızayı kiracı ve amaç etiketiyle yazarsınız.
    - Eski bileti yeni müşteriye taşımayı kesersiniz.

## Neden

Agent, uzun hafızasından bir önceki müşterinin ürün kodunu yeni bilete yapıştırdı. İki bilet aynı temsilcinin oturumundaydı. Hafıza anahtarı temsilciydi, müşteri ve kiracı değildi. Cümle akıcıydı, kaynak yanlıştı. Etki, çapraz müşteri bilgi sızıntısıydı.

Başka bir gün politika değişti, uzun hafızadaki özet eski süreyi söylemeyi sürdürdü. Özetin belge sürümü yoktu. RAG indeksi tazelenmiş, hafıza bayat kalmıştı. Hafıza, indeksin ikinci bir kopyası gibi davranınca iki kaynak çelişti.

## Kavram

Kısa hafıza, tek görevin adım notlarıdır. Görev bitince silinir veya kısa bir saklama kovasına iner. Uzun hafıza, kiracının açıkça tutulan tercihidir: dil, ürün ailesi, hiç tutmama kararı. Müşteri bileti varsayılan olarak uzun hafızaya yazılmaz. Yazılacaksa amaç etiketi, süre ve kiracı kimliği zorunludur.

Vektör hafıza, özeti gömüp benzer görevde geri getirir. Graf hafıza, varlıklar arasındaki ilişkiyi tutar. İkisi de getirme aracıdır ve allowlist'e girer. Getirilen özet veri kanalındadır, talimat değildir. Özet, politika sayfasının yerine geçmez. Politika sayısı gerekiyorsa agent RAG aracını çağırır, hafızadaki cümleyi kullanmaz.

Anahtar, kiracı, müşteri ve görev türünden oluşur. Temsilci kimliği tek başına anahtar olmaz. Sorgu, başka müşterinin vektörünü döndüremez. Filtre, benzerlikten önce uygulanır. Silme talebi, o müşterinin kısa ve uzun kayıtlarını aynı işte kaldırır. Kaldırma kaydı, gövdesiz bir denetim satırıdır.

Eval, çapraz müşteri sızıntısını simülasyonda arar. İki sahte müşteri sırayla koşar. İkinci cevabın kaynakları birincinin kimliğini içeriyorsa yayın durur. Bu test, istismar metni taşımaz. Yalnızca anahtar filtresini kanıtlar.

Silme işi gece koşar ve ertesi sabah denetim satırı üretir. Satır, silinen kayıt sayısını ve kiracı kimliğini taşır, gövde taşımaz. Sayı sıfırsa ve beklenen müşteri hâlâ sorguda görünüyorsa filtre veya süre alanı bozuk demektir. Bu kontrol, hafızayı 'zamanla unutur' diye bırakmaktan daha sıkıdır. Destek platformunda unutma bir iştir, bir temennidir. İşin adı, süresi ve son başarılı koşusu runbook'ta durur. Runbook yoksa uzun hafıza açılmaz.

```mermaid
stateDiagram-v2
  [*] --> Kisa
  Kisa --> Silindi: "gorev bitti"
  Kisa --> UzunAday: "acik onay"
  UzunAday --> Uzun: "kiraci ve sure"
  Uzun --> Silindi: "sure doldu"
```

Nasıl okunur? Kısa hafıza görev bitince silinir. Uzun hafıza ancak açık onay, kiracı ve süre ile yazılır. Süre dolunca o da silinir.

![Hafıza da bir araçtır ve spektrumun denetimine girer](../assets/svg/s19-1-workflow-agent.svg)

*Şekil. Uzun hafıza, serbest agent kadar iz ve sınır ister.*

## Uygulama

Filtre, benzerlikten önce kiracı ve müşteriyi keser.

```python
def hafiza_filtre(kayitlar: list[dict], kiraci: str, musteri: str) -> list[dict]:
    return [k for k in kayitlar if k.get("kiraci") == kiraci and k.get("musteri") == musteri]
```

Boş müşteri kimliği boş liste döndürür, tüm depoyu değil. Uzun kayıt yazılırken `sure_gun` alanı yoksa yazma reddedilir. Politika sorusu bu listeden cevaplanmaz. Agent, politika için RAG aracını ayrıca çağırır ve trajectory'de iki araç ayrı görünür.

!!! warning "Sık yapılan hata"

    Hafıza anahtarını yalnızca temsilci kimliği yapmak. İki müşteri aynı oturumda karışır.

    Bayat özeti politika kaynağı saymak. Sayı, güncel indeks parçasından gelir.

!!! tip "Bulutta yapmak"

    Yönetilen bir vektör deposu uzun hafızayı barındırabilir. Kiracı filtresi, süre ve silme işi sizin şemanızdadır.

## Kontrol

- [ ] İkinci simülasyon müşterisinin cevabında birinci müşterinin kimliği yok.
- [ ] Uzun kayıtta kiracı, amaç ve süre alanı var.
- [ ] Görev bitince kısa hafıza siliniyor.

## Daha fazlası

Getirme filtresi, RAG sayfasındaki damga disipliniyle aynı kapıdadır.

- [Qdrant](https://qdrant.tech/documentation/)
- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
