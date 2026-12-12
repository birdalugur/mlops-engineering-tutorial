---
title: "Modül 21.2 — Repo ve CI"
description: "Tek depoda iki yolun testini ve eval kapısını birleştirme korumasına bağlamak."
tags: [capstone, ci, git]
level: ileri
duration: 30 dk
---

# Modül 21.2 — Repo ve CI

!!! abstract "Bu bölümde"

    - Klasik test ile RAG eval'ini ayrı iş yaparsınız.
    - İkisi de kırmızıysa birleşmeyi durdurursunuz.
    - İskeleti capstone ağacından alırsınız.

## Neden

İlk birleştirme yalnızca README değiştirdi sanıldı. İş, yalnızca birim testi koştu. Prompt dosyası da aynı daldaydı ve eval çalışmadı. Üretim takma adı ertesi gün eski faithfulness'e düştü. CI, değişen dosyaya göre iş seçer. Prompt değişince eval, özellik kodu değişince eğitim testi koşar.

İkinci sorun, iki yolun aynı işte tek çıkış koduna sıkışmasıydı. Klasik test yeşildi, eval kırmızıydı, ortalama yeşil sayıldı. Ayrı işler, ayrı koruma ister. Biri kırmızıysa birleştirme durur.

## Kavram

Depo düzeni capstone ağacındadır. Klasik yol, RAG yolu, manifestolar ve belgeler ayrı dizinlerdir. Kökteki komut her yolu tanıtır. Gizli dosya ve gerçek müşteri dökümü repoda yoktur. Sentetik veri küçük ve lisanslıdır.

CI üç işten oluşur. Birim ve veri sözleşmesi her dalda koşar. Eğitim veya özellik değişince klasik eval işi F1 eşiğine bakar. Prompt, parça veya gömme değişince RAG eval işi faithfulness ve context recall eşiğine bakar. İşler birbirinin yerine geçmez. Koruma kuralı, ikisinin de gerekli olduğu yollarda ikisini de ister.

Git grafiği, özellik dalının ana dala eval commit'i ile birleşmesini gösterir. Takma ad commit'i bundan sonra gelir. Doğrudan ana dala itmek kapıyı deler. İnceleme, rapor artefaktı yoksa tamamlanmaz.

M2'ye geçmeden CI'nın kırmızı yanabildiği bir kez kanıtlanır. Sürekli yeşil iş, eşiğin bağlı olduğunu göstermez. Bu kanıt otomasyon ekseninin ilk puanıdır.

Koruma kuralını bir kez kasıtlı olarak delmeye çalışın. Prompt dosyasına boş bir satır ekleyip eval işini atlayan bir değişiklik deneyin. İş kuyruğa giriyorsa kural tutuyor demektir. Girmiyorsa yol filtresi dardır ve düzeltilir. Klasik test için de aynı deneme, özellik dosyasında yapılır. İki denemenin kırmızı çıktısı, otomasyon ekseninin kanıt klasörüne konur. Yeşil ana dal ekran görüntüsü bu klasörün yerine geçmez. İnceleme şablonuna 'rapor bağlantısı' alanı eklenir. Alan boşsa birleştirme düğmesi inceleme politikasında kapalı kalır.

```mermaid
gitGraph
  commit id: "iskelet"
  branch ozellik
  checkout ozellik
  commit id: "eval"
  checkout main
  merge ozellik id: "kapi"
  commit id: "takma"
```

Nasıl okunur? Özellik dalındaki eval commit'i, ana dala kapı birleşmesiyle gelir. Takma ad ancak bu birleşmeden sonra yazılır.

![Kilometre taşları, CI'nın hangi taşta kapı olduğunu gösterir](../assets/svg/s21-2-milestone.svg)

*Şekil. M3 model ve M5 RAG, ayrı eval işleridir. Taş atlanmaz.*

## Uygulama

İki kapı ayrıdır. Biri kırmızıysa genel sonuç kırmızıdır.

```python
def birlesme(f1_gecti: bool, rag_gecti: bool, rag_degisti: bool) -> bool:
    if rag_degisti:
        return f1_gecti and rag_gecti
    return f1_gecti
```

RAG değişmediyse RAG işi zorunlu değildir. Değiştiyse iki kapı birden geçmek gerekir. `False` dönüş birleştirmeyi durdurur. Komutlar repo kökünden çalışır. Ağaç: [capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone).

!!! warning "Sık yapılan hata"

    Tek yeşil birim testini iki yolun kapısı sanmak. Prompt değişince RAG eval koşar.

    Ana dala doğrudan itmek. Kapı, korumalı dalda durur.

!!! tip "Bulutta yapmak"

    Yönetilen bir CI hizmeti işi barındırır. Hangi dosyanın hangi işi tetiklediği sizin depo kuralınızdadır.

## Kontrol

- [ ] Prompt değişince RAG eval işi kuyruğa giriyor.
- [ ] Klasik test yeşil, RAG eval kırmızıyken birleştirme duruyor.
- [ ] Repoda gizli anahtar ve gerçek müşteri dökümü yok.

## Daha fazlası

İskelet ve RAG laboratuvarı resmi ağaçlardadır.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [labs/17-rag](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/17-rag)
