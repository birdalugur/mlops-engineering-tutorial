---
title: "Modül 18.10 — Veri egemenliği"
description: "İsteğin hangi bölgede işlendiğini işletim kuralı olarak yazmak. Hukuki tavsiye değildir."
tags: [llmops, veri, bolge]
level: ileri
duration: 30 dk
---

# Modül 18.10 — Veri egemenliği

!!! abstract "Bu bölümde"

    - Kiracı ile bölgeyi rota kuralına bağlarsınız.
    - İz, eğitim ve saklama kopyalarını ayrı sayarsınız.
    - Hukuk sorusunu işletim notunun dışında bırakırsınız.

## Neden

Avrupa'daki bir destek kiracısının bilet metni, varsayılan rotayla başka bölgedeki bir sağlayıcıya gitti. Uygulama ekibi bunu bir ortam değişkeninin boş kalması sanıyordu. Boş değişken, 'dış API serbest' anlamına geliyordu. Müşteri sözleşmesindeki bölge beklentisi ile çalışan rota ayrı dünyalardı. Olay, teknik bir rota hatası olarak kayda geçti.

Kanada'daki bir başka kiracı, kayıtların eğitim kümesine karışmasından çekindi. İnce ayar işi maskesiz metni alıyordu. Sorun yalnızca bölge değildi. Kopyanın amacı da yazılmamıştı: anlık çıkarım, iz saklama ve eğitim üç ayrı izindir. Bu sayfa hangi iznin hukuken yeterli olduğunu söylemez. Hukuki tavsiye değildir. Söylediği, iznin işletimde rota, saklama süresi ve eğitim kapısı olarak görünmesidir.

## Kavram

Veri egemenliği, işletim dilinde şudur: hangi kiracının metni hangi bölgedeki süreçte işlenir, nerede saklanır, hangi iş için yeniden kullanılır. Avrupa ve Kanada senaryolarında ekipler çoğu zaman bölge içi işlem ve sınırlı saklama bekler. Beklentinin hukuki yorumu avukat ve resmi metindedir. Mühendislik karşılığı, varsayılan rotanın dışarı düşmemesi, saklama süresinin dolunca silinmesi ve eğitim kümesine alınmanın ayrı bir onay anahtarı olmasıdır.

Kendi barındırılan vLLM 0.35.0 bu desenin bir aracıdır. Süreç, seçilen bölgedeki kümede çalışır. Gateway, `bolge-ici` kiracıyı sağlayıcı rotasına koymaz. Sağlayıcıya giden kiracı için de sözleşme ve bölge açıkça yazılır. 'Herkes için en iyi model' rotası, bölge kuralını deler. Kural, rota tablosunda test ile korunur. Test, kiracı etiketli sahte bir isteğin hedef adresini doğrular. Gerçek müşteri metni bu teste girmez.

Saklama üç kovadır. İstek gövdesi kısa süreyle hata ayıklama için durabilir ve maskelidir. Metrik, token ve süre olarak uzun kalabilir, ham metin içermez. Eğitim kopyası ancak onay anahtarı ve maske taramasından sonra ayrı bir depoya geçer. Kovaları tek log dosyasında birleştirmek, en kısa süreyi en uzun kovaya yayar. Silme işi, süreyi dolan nesneyi gerçekten kaldırır ve kaldırma kaydı üretir.

Model kartı bu seçimleri yazar: bölgeler, saklama, eğitimde kullanılmama varsayılanı, alt işlemciler. Kart bir uyum belgesi taslağıdır, hukuki sonuç değildir. Değişiklik, rota testini ve kartı aynı birleştirmede günceller. Destek Talepleri Zekâ Platformunda öncelik modeli de aynı bölge kuralına tabidir. Metin özelliği küme dışına çıkıyorsa o çıkış da kartta durur.

```mermaid
flowchart TD
  A["Kiraci etiketi"] --> B{"Bolge ici mi?"}
  B -->|"evet"| C["Yerel vLLM"]
  B -->|"hayir"| D["Yazili saglayici"]
  C --> E["Maskeli saklama"]
  D --> E
  E --> F["Egitim kapisi"]
```

Nasıl okunur? Kiracı etiketi bölge içiyse istek yerel vLLM'de kalır. Değilse yalnızca yazılı sağlayıcıya gider. Her iki yol da maskeli saklamadan ve ayrı bir eğitim kapısından geçer.

![Kendi barındırma, bölge içi rota için bir seçenektir](../assets/svg/s18-4-breakeven.svg)

*Şekil. Maliyet çubuğu bölge kararının yerine geçmez. Bölge, rota kuralıdır.*

## Uygulama

Rota testi, hedef adresin allowlist içinde olduğunu kontrol eder. Gerçek metin taşımaz.

```python
ALLOW = {"bolge-ici": {"http://vllm.internal"}, "yazili": {"https://saglayici.example"}}


def rota_uygun(kiraci: str, hedef: str) -> bool:
    return hedef in ALLOW.get(kiraci, set())
```

`rota_uygun("bolge-ici", "https://saglayici.example")` yanlış döner. Bu yanlış, CI'da birleşmeyi durdurur. Eğitim işi, onay anahtarı yoksa veri dizinini okumaz. Model kartındaki cümle, bu iki kontrolün adını yazar. Hukuki yorum kartın dışında, yetkili metindedir.

!!! warning "Sık yapılan hata"

    Boş sağlayıcı değişkenini 'serbest çıkış' sanmak. Boş değer, bölge içi kiracı için reddedilen rotadır.

    İz günlüğü ile eğitim kümesini aynı kovada tutmak. En uzun saklama, ham metne de uygulanır.

!!! tip "Bulutta yapmak"

    Bölgesel Kubernetes ve bölgesel gizli depo bu kuralın yeridir. Hangi kiracının hangi allowlist'te olduğu sizin rota testinizdedir. Bulutun varsayılan bölgesi o testi geçmez.

## Kontrol

- [ ] Bölge içi kiracı için dış hedef CI'da reddediliyor.
- [ ] Saklama kovaları istek, metrik ve eğitim diye ayrılmış ve süreleri yazıyor.
- [ ] Model kartı hukuki tavsiye olmadığını ve bölge listesini birlikte söylüyor.

## Daha fazlası

Bu sayfa hukuki tavsiye değildir. Bölge ve saklama kararının işletim karşılığı rota testidir.

- [vLLM 0.35.0](https://docs.vllm.ai/en/v0.35.0/)
- [LiteLLM](https://docs.litellm.ai/docs/)
