---
title: "Modül 19 — Kontrol listesi"
description: "İzlenebilir, bütçeli ve onaylı agent çalıştırması için gözlemlenebilir tamamlanma maddeleri."
tags: [agentops, kontrol, onay]
level: ileri
duration: 20 dk
---

# Modül 19 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Koşunun trajectory izini gösterebilirsiniz.
    - Bütçe ve zaman aşımının durdurduğunu kanıtlarsınız.
    - Riskli aracın onaysız çalışmadığını kaydedersiniz.

## Neden

Modül, çerçeve kuruldu diye tamamlanmaz. Tamamlanma şudur: çalıştırmalar izlenebilir, bütçe ve zaman aşımı sınırlıdır, riskli araçlar onaya bağlıdır. Üçü birden yoksa agent bir deneme olarak kalır ve Destek Talepleri Zekâ Platformuna eklenmez.

RAG asistanı bu listeyi beklemeden ayakta durabilir. Agent bir eklentidir. Liste, eklentinin üretime girebilmesi için kapıdır. Her madde çıkış kodu, span veya onay kaydıyla gösterilir.

## Kavram

İz maddesi, bir görev kimliğinde kök span, en az bir araç span'i ve token sayısı ister. Ham metin span'de yoktur. Trajectory maddesi, beklenen ile gözlenen araç sırasının raporda durmasını ister. Yasak araç görününce yayın durur.

Bütçe maddesi, tavan dolunca durumun `durdu` olmasını ve yeni model çağrısı yapılmamasını ister. Zaman aşımı maddesi, takılı aracın görevi sonsuza bırakmamasını ister. İki durdurma aynı sayaçta birleşmez.

Onay maddesi, `iade_baslat` gibi bir aracın onaysız ret döndüğünü ve onaylı çağrının idempotent anahtar taşıdığını ister. Sandbox maddesi, okuma aracının kök dışına çıkmadığını ister. Hafıza maddesi, ikinci müşterinin birinci müşterinin kaydını görmediğini ister.

Eksik madde capstone güvenlik ve güvenilirlik eksenlerinde açık söylenir. Agent'ı hiç kurmamak da geçerli bir karardır. O karar ADR'de duruyorsa bu listenin yerine 'agent yok, iş akışı var' notu yazılır ve iş akışının kendi testi gösterilir. Gizli bir agent denemesi, not yoksa eksik sayılır.

Kanıtı üç bağlantı olarak yazın: trajectory raporunun yolu, durdu durumunun görev kimliği, onaysız ret'in iz satırı. Bağlantılar açılmadan madde işaretlenmez. İşaret, sizin hafızanızdaki 'çalıştırmıştım' cümlesi değildir. Bir hafta sonra aynı kimlikle iz durmuyorsa madde yeniden açıktır. Bu disiplin, capstone sunumunda agent kararını savunmanızı sağlar. Agent kurmadıysanız üç bağlantının yerine ADR dosyasının yolu ve sabit akışın testi durur.

```mermaid
stateDiagram-v2
  [*] --> IzVar
  IzVar --> ButceVar: "durdu kaniti"
  ButceVar --> OnayVar: "ret kaydi"
  OnayVar --> Tamam: "uc kanit"
```

Nasıl okunur? Tamam durumu, iz, bütçe durdurması ve onay reddi sırayla görüldükten sonra gelir. Biri eksikse durum tamam olmaz.

![Güven sınırları tamamlanma maddelerinin haritasıdır](../assets/svg/s19-2-tehdit.svg)

*Şekil. İnsan onayı ve araç kutuları, listenin onay maddesine karşılık gelir.*

## Uygulama

Kanıt sözlüğü üç bayrak ister.

```python
def tamam_mi(kanit: dict) -> bool:
    gerekli = ("trajectory_iz", "butce_durdu", "onaysiz_ret")
    return all(kanit.get(k) for k in gerekli)
```

Üçü de doğruysa modül tamamdır. Agent kurulmadıysa işlev çağrılmaz. Onun yerine ADR dosyasında iş akışı kararı ve sabit adımların testi durur. İki yol birden boşsa capstone'da agent ekseni eksik sayılır.

!!! warning "Sık yapılan hata"

    Kibarca son cümleyi iz yerine koymak. İz, araç sırasını gösterir.

    Onay ekranı var diye onaysız yolu test etmemek. Ret kaydı, ekranın bağlı olduğunu kanıtlar.

!!! tip "Bulutta yapmak"

    Kanıtlar yönetilen iz ve onay ürününün bağlantıları olabilir. Yerel simülasyon çıktısı aynı üç bayrağı taşır.

## Kontrol

- [ ] Bir görevde trajectory izi ve token span'i var.
- [ ] Bütçe veya zaman aşımı koşuyu durduruyor.
- [ ] Riskli araç onaysız ret dönüyor veya agent kararı ADR'de iş akışı olarak duruyor.

## Daha fazlası

Laboratuvar ağacı bu üç bayrağı üretir.

- [labs/19-agent](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/19-agent)
- [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
