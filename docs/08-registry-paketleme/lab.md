---
title: "Modül 08 — Lab"
description: "Modeli ONNX'e çevirir, alias ile kaydeder, Bento olarak paketler ve cosign ile imzalar."
tags: ["lab", "onnx", "cosign", "bentoml"]
level: orta
duration: "50 dk"
---

# Modül 08 — Lab

!!! abstract "Bu bölümde"

    - Doğrulanacak dört gözlemi komuttan önce adlandırırsınız.
    - Repo kökünden lab ağacını derler ve kapıyı çalıştırırsınız.
    - İmza ve alias olmadan champion olmadığını çıktıdan okursunuz.

## Neden

Lab, tek bir küçük modeli dört adımdan geçirir. Adım eksik kalırsa modül bitmiş sayılmaz. Birinci adım sklearn ağacını ONNX baytına çevirir ve pickle dosyasını prod artefaktı olarak bırakmaz. İkinci adım, metrik eşiği geçilince challenger alias'ını yazar, geçilmezse hiç yazmaz. Üçüncü adım aynı sözleşmeyi bir Bento hizmetine koyar. Dördüncü adım imajı cosign ile imzalar. GHCR'a gerçek itme, kimliğiniz varsa yapılır. Kimlik yoksa imza komutu `--help` ile doğrulanır ve lab yerel gözlemle kapanır. Bulut şart değildir.

İki yazımın sapması bu labda da yasaktır. ONNX yolu, alias kararı ve sütun listesi tek modüldedir. Bento sarmalayıcısı eşiği kendi içinde yeniden tanımlamaz. İmza, kapının yerine geçmez. Kapı kırmızıysa imzalanacak champion imajı üretilmez.

## Kavram

Doğrulama sırası sabittir. Önce lab Python'u derlenir. Sonra kapı fonksiyonu 0,79 AUC için `None`, 0,86 için `challenger` döndürür. Sonra ONNX yazan fonksiyon boş baytı reddeder. Bento sınıfı aynı sütun listesini taşır. Cosign binary'si yoksa lab, imza adımını atlanmış olarak işaretler ve diğer üç gözlemle tamamlanır. Binary varsa `cosign version` sıfırla çıkar. Gerçek `sign` yalnızca bir kayıt defterine itme yetkiniz varsa çalıştırılır. Yetki yok diye lab başarısız sayılmaz.

Komutlar repo kökünden çalışır. Dizin `labs/08-registry` altındadır. Beklenen gözlem: derleme sessiz biter, kapı betiği `red` ve `ok` basar. ONNX dosyası geçici bir yolda sıfır bayttan büyüktür. Ağaç bu dersin sarmalayıcılarını içerir. Fonksiyonları buradan kopyalayıp eşiği değiştirmek labın reddettiği sonuçtur.

İmaj adı örnekte `ghcr.io/ornek/churn:1.4.0` olarak durur. Kendi kuruluşunuzun yolu farklıysa yalnızca o dize değişir. Alias adı değişmez: eşik üstü `challenger`, eşik altı hareketsiz. Champion, bu labda insan onayı olmadan yazılmaz.

```mermaid
flowchart LR
  A["ONNX"] --> B["Kapı"]
  B --> C["Challenger"]
  C --> D["Bento"]
  D --> E["Cosign"]
```

Nasıl okunur? ONNX baytı kapıya girer. Kapı geçilmezse challenger kutusu çalışmaz. Bento ve imza, challenger oluştuktan sonraki paket adımlarıdır.

![Labın pickle üretmeden ONNX yazması](../assets/svg/s08-3-pickle.svg)

*Şekil. Lab çıktısı sağ kolondaki yükleyicidir. Sol kolondaki pickle prod artefaktı olmaz.*

## Uygulama

Gözlem: eşik altı alias yazılmaz, eşik üstü challenger adı döner, lab derlenir. Ağaç: [labs/08-registry](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/08-registry).

```python
def alias_adi(auc: float) -> str | None:
    if auc < 0.80:
        return None
    return "challenger"


def _demo() -> None:
    assert alias_adi(0.79) is None
    assert alias_adi(0.86) == "challenger"
    print("red")
    print("ok")


if __name__ == "__main__":
    _demo()
```

Repo kökünden:

```bash
python3 -m compileall -q labs/08-registry
python3 labs/08-registry/kapi.py
```

Beklenen gözlem: derleme çıkış kodu 0'dır. Betik `red` ve `ok` basar. `red`, 0,79 AUC'nin `None` olduğunu assert eder. Cosign kuruluysa `cosign version` ayrıca sıfırla çıkar. GHCR itmesi ve `cosign sign` yalnızca kimliğiniz varsa çalışır. Kimlik yoksa ilk iki komut labı kapatır.

!!! warning "Sık yapılan hata"

    - Eşiği Bento dosyasına ayrı yazmak. Kapı tek modüldedir, Bento onu içe aktarır.
    - İmza komutu çalışmadı diye ONNX adımını da başarısız saymak. İmza, kimlik varsa pekişir. Derleme ve kapı bitişin çekirdeğidir.

!!! tip "Bulutta yapmak"

    GHCR veya bulut registry'sine itmek isteğe bağlıdır. Yerel dosya ve alias kararı bulutsuz tamamlanır. İtmeyi deneyecekseniz kişisel erişim belirtecini komut satırına düz metin yazmayın. Ortam değişkeni veya `docker login` oturumu yeterlidir.

## Kontrol

- [ ] `compileall` lab dizininde çıkış kodu 0 döner.
- [ ] AUC 0,79 alias adı üretmez, 0,86 `challenger` üretir.
- [ ] Prod çıktısı olarak pickle yolu yazılmaz.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/08-registry)
- [ONNX giriş](https://onnx.ai/onnx/intro/)
