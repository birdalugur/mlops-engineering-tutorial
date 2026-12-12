---
title: "Modül 08 — Kontrol listesi"
description: "Prod modelinin sürüm, imza ve onay geçmişinin doğrulanabilir olmasını ölçer."
tags: ["kontrol", "registry", "imza"]
level: orta
duration: "15 dk"
---

# Modül 08 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Bitiş ölçütünü üç kanıta bölersiniz: sürüm, imza, onay.
    - Alias hareketinin kapısız yapılamayacağını yeniden üretirsiniz.
    - Eksik maddeyi ilgili derse geri bağlarsınız.

## Neden

Sunumda champion etiketi gösterilir. Soru şudur: bu numara hangi çalıştırmadan geldi, imzası var mı, kim onayladı. Üçünden biri ekranda yoksa modül bitmemiştir. Etiketin varlığı bir klasörün dolu olduğunu gösterir. Doğrulanabilirlik, numaranın çalıştırma kimliğine, özün cosign çıktısına ve olayın insan kimliğine çözülmesidir.

İkinci kanıt negatif yoldur. AUC veya dilim kırmızıyken alias'ın durduğu bir çalıştırma saklanır. Yalnızca yeşil terfi, kapının gerçekten bağlı olduğunu göstermez. Üçüncü kanıt geri almadır. Önceki numaranın URI'si hâlâ 200 döner. Silinmiş bir önceki sürüm, listenin depo maddesini açık bırakır.

## Kavram

Liste gözlem ister. Sürüm gözlemi, alias çözümünün numara, format, çalıştırma kimliği ve paket özü döndürmesidir. İmza gözlemi, `cosign verify` çıkış kodudur. Onay gözlemi, champion olayındaki kimlik ve rapor URI'sidir. Format gözlemi, prod artefaktının pickle olmamasıdır. Depo gözlemi, champion URI'sine HEAD atılmasıdır. Terfi gözlemi, kırmızı dilimde alias'ın kıpırdamamasıdır. Rollback gözlemi, olay sözlüğünde giden ve gelen numaradır.

Madde kapanmıyorsa yeni bir registry ürünü kurulmaz. İlgili dersin fonksiyonu yeniden koşulur. Kart boşsa [Model Card](model-card.md), ömür kuralı agresifse [depolar](depolar.md), kapı tek sayıysa [terfi](promotion.md) açılır. Lab komutları [lab](lab.md) sayfasındadır ve derleme sıfırla bitmeden liste kapanmaz.

Modül, prod'daki modelin sürümü, imzası ve onay geçmişi doğrulanabilir olduğunda tamamlanır. Doğrulama bir kişinin cümlesi değil, komut çıktısı ve olay kaydıdır. Serving modülü bu alias'ı okuyarak pod açar. Alias kapısız hareket ediyorsa serving doğru imajı yanlış modele bağlar.

```mermaid
mindmap
  root(("Kayit kaniti"))
    "Surum"
      "Alias numara cozer"
    "Imza"
      "Cosign sifir"
    "Onay"
      "Kimlik ve rapor"
```

Nasıl okunur? Kök, kaydın kanıtıdır. Üç dal sürüm, imza ve onayı ayırır. Yapraklar, dalın ekranda veya komutta aranacak çıktısıdır.

![Kontrol listesinin kart maddesi](../assets/svg/s08-2-model-card.svg)

*Şekil. Onay dalı, karttaki sahip ve sınır alanları dolu değilse kapanmaz.*

## Uygulama

Fonksiyon üç bayrağı birden ister. Biri eksikse modül bitmiş sayılmaz. Bayraklar komut çıktısından elle konur.

```python
def modul_bitti(surum_var: bool, imza_var: bool, onay_var: bool) -> bool:
    return bool(surum_var and imza_var and onay_var)
```

Üçü de doğruysa `True` döner. İmza henüz kimlik olmadığı için atlandıysa ve ekip labın çekirdeğini kabul ettiyse imza bayrağı ancak `cosign verify` veya bilinçli bir istisna kaydıyla kapanır. İstisna, champion'ın imzasız prod'a çıktığı anlamına gelmez. Prod maddesi imzasız kapanmaz.

!!! warning "Sık yapılan hata"

    - Yalnızca alias ekran görüntüsünü kanıt saymak. Ekran, çalıştırma kimliği, imza çıkış kodu ve onaylayan olmadan eksiktir.
    - Kırmızı kapı koşusunu saklamamak. Yeşil terfi, kapının bağlı olduğunu tek başına göstermez.

!!! tip "Bulutta yapmak"

    Yönetilen kayıtta aynı üç kanıt aranır. Konsoldaki yeşil rozet, cosign çıktısının ve onay olayının yerine geçmez. Liste, lab komutlarıyla bulut hesabı açmadan da büyük ölçüde kapanır. İmaj itmesi isteğe bağlı pekiştirmedir.

## Kontrol

- [ ] Champion alias'ı numara, çalıştırma kimliği, format ve paket özüne çözülür.
- [ ] Kırmızı dilim veya AUC altında alias hareket etmez ve bu koşunun kimliği saklanır.
- [ ] Geri alma olayında giden numara, gelen numara ve kimlik yazılıdır, gelen URI 200 döner.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/08-registry)
- [Sigstore cosign](https://docs.sigstore.dev/cosign/overview/)
