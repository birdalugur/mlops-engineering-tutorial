---
title: "Modül 21 — Lab"
description: "Capstone ağacında iki yolun kaydını ve seksen puan eşiğinin sözleşmesini doğrulamak."
tags: [capstone, lab]
level: ileri
duration: 90 dk
---

# Modül 21 — Lab

!!! abstract "Bu bölümde"

    - İki yolun aynı bilet kaydında ayrı durduğunu doğrularsınız.
    - Rubrik toplamının seksen eşiğini işletirsiniz.
    - Üç laboratuvar ağacının bağlantısını not edersiniz.

## Neden

Capstone, slaytla tamamlanmaz. Laboratuvar, deponun sözleşmesini çalıştırır. Birinci sözleşme, bilet kaydında öncelik ve RAG durumunun ayrı alan olmasıdır. İkinci sözleşme, beş eksenin toplamının seksenin altındaysa tamam sayılmamasıdır. Bulut şart değildir.

Kaynak ağaç GitHub'da capstone yolundadır. RAG, vLLM ve agent laboratuvarları ayrı ağaçlardır ve bu modülün içine kopyalanmaz. Komutlar repo kökünden çalışır.

## Kavram

Gözlem bir: örnek kayıt `oncelik` ve `rag` alanlarını birlikte taşır, tek skor taşımaz. Gözlem iki: eksik bir eksenle toplam seksenin altında kalır ve `tamam` yanlış döner. Gözlem üç: not dosyasında üç laboratuvar bağlantısı durur. Bu üçü, iskeletin ayakta olduğunu gösterir. Tam puan, sizin kendi kanıt cümlelerinizdir.

Betik sentetik sayılar kullanır. 15 ve 20 gibi puanlar sözleşmeyi göstermek içindir, sizin öz değerlendirmeniz değildir. Kendi dosyanızda her sayının yanında kanıt yolu vardır.

Ağaçta `make` veya eşdeğer bir kök komut varsa onu da koşarsınız. Yoksa bu betik sözleşmeyi yine kanıtlar. Çıktı uydurma bir F1 yazmaz.

Beklenen satır `kayit=ayri tamam=hayir` olabilir, çünkü örnek puanlar kasıtlı olarak eşiğin altındadır. Eşiğin üstünü de bir ikinci çağrıda görürsünüz. İkisini birden not etmek, eşiğin bağlı olduğunu kanıtlar.

İkinci çağrıda kendi öz değerlendirmenizin beş sayısını aynı işleve verin. Toplam seksenin altındaysa çıktıyı gizlemeyin. Çıktı, hangi eksenin düşük olduğunu söyleyen bir sonraki işin listesidir. Laboratuvar, düşük toplamı kırmızı bir leke diye silmez. Kırmızı sonuç, rubriğin çalıştığını gösterir. Yüksek örnekteki on altıların dördü seksen dört eder. Kendi dosyanızda on altı yazmak için kanıt cümlesi şarttır. Kanıtsız on altı, betiği geçse bile sunumda düşer.

```mermaid
flowchart LR
  A["Ornek bilet"] --> B["Iki alan"]
  C["Bes puan"] --> D{"En az 80"}
  B --> E["Not"]
  D --> E
```

Nasıl okunur? Örnek bilet iki alana ayrılır. Beş puan seksen eşiğine bakar. İkisi de notta toplanır.

![Kilometre taşları laboratuvarın sırasını hatırlatır](../assets/svg/s21-2-milestone.svg)

*Şekil. Lab, taşların hepsini bir günde bitirmez. Sözleşmeyi doğrular.*

## Uygulama

Önce neyin doğrulanacağı: alanlar ayrı, eşiğin altı tamam değildir.

```bash
python3 - <<'PY'
def kayit(oncelik, rag):
    return {"oncelik": oncelik, "rag": rag}
def tamam(puanlar):
    return sum(puanlar) >= 80 and len(puanlar) == 5
ornek = kayit("kritik", "kaynakli")
assert "oncelik" in ornek and "rag" in ornek
dusuk = tamam([20, 20, 20, 10, 0])
yuksek = tamam([20, 16, 16, 16, 16])
assert dusuk is False and yuksek is True
print("kayit=ayri esik=bagli")
PY
```

Beklenen gözlem: `kayit=ayri esik=bagli` ve çıkış kodu sıfır. Düşük örnek yetmiş puandır ve tamam sayılmaz. Yüksek örnek seksen dört puandır ve tamam sayılır. Kendi puanınız bu örneğin yerine geçer.

Kaynak: [capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone), [labs/17-rag](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/17-rag), [labs/18-vllm](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/18-vllm), [labs/19-agent](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/19-agent).

!!! warning "Sık yapılan hata"

    Örnek 20 puanları kendi rubriğiniz sanmak. Örnek, aritmetiği gösterir.

    Üç laboratuvarı capstone dizinine kopyalayıp sürümü ikiye çıkarmak. Bağlantı yeter.

!!! tip "Bulutta yapmak"

    Kök komut yereldir. Canlı bir küme bu sözleşmeyi doğrulamak için şart değildir.

## Kontrol

- [ ] Kayıt iki alanı birden taşıyor.
- [ ] Seksenin altı tamam dönmüyor, eşiğin üstü dönüyor.
- [ ] Üç laboratuvar bağlantısı notta duruyor.

## Daha fazlası

Ağaçlar resmi depodadır.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [labs/19-agent](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/19-agent)
