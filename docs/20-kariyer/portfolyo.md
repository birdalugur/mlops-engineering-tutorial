---
title: "Modül 20.4 — Portfolyo"
description: "Capstone'u mimari, eval ve demo ile başkasının okuyabildiği bir vitrine çevirmek."
tags: [kariyer, portfolyo, capstone]
level: giris
duration: 30 dk
---

# Modül 20.4 — Portfolyo

!!! abstract "Bu bölümde"

    - README'yi mimari ve kararlarla açarsınız.
    - Demo'yu tekrar edilebilir bir senaryoya bağlarsınız.
    - Çalışmayan iddiayı vitrinden çıkarırsınız.

## Neden

Repo açıldı, ilk ekran kurulum komutlarının dökümüydü. Görüşmeci beş dakika içinde neden bu sistemin var olduğunu bulamadı. Klasik model ile RAG asistanının aynı platformda durduğu, ancak ikinci sayfadaydı. Portfolyo, kurulumdan önce kararı gösterir.

İkinci repo her özelliği 'üretim hazır' diyordu. Eval eşiği yoktu, onaysız bir araç denemesi açık kalmıştı. Dürüst bir sınır, şişkin bir iddiadan güçlüdür. Vitrin, neyin bittiğini ve neyin ADR'de reddedildiğini aynı sayfada yazar.

## Kavram

README sırası sabittir. Bir paragraf problemi söyler: destek talebinde öncelik ve politika cevabı. Bir diyagram iki yolu gösterir. Bir tablo SLO, eval eşiği ve bilerek yapılmayanı listeler. Kurulum bundan sonra gelir. Komut, repo kökünden tek sayfada durur. Gizli hesabın adı ve anahtarı yoktur.

Mimari diyagram capstone posterindeki katmanlarla aynıdır: veri, özellik, sınıflandırma, bilgi tabanı, asistan. Diyagram yeni bir hayal çizmez. Çalışan servislerle çelişirse diyagram düzeltilir. ADR bağlantıları, neden RAG ve neden ayrı öncelik modeli sorularını yanıtlar.

Demo videosu iki dakikayı aşmayan bir senaryodur. Önce hatalı bir öncelik veya bayat bir cevap, sonra kapının kırmızı yandığını, en son düzeltilmiş sürümün yeşil olduğunu gösterir. Video, konuşma yerine geçer gibi özgeçmişe gömülmez. Konuşmada video durur, siz eşiği anlatırsınız. Blog yazısı aynı hikâyenin yazılı halidir. Bir yazı yeter. Beş yarım yazı vitrini dağıtır.

Lisans, örnek veri ve kişisel veri notu README'dedir. Sentetik bilet kullanılır. Gerçek müşteri dökümü konmaz. Katkı dosyası, sizin yazdığınız ile kurs iskeletini ayırır. Ayırmamak, görüşmede dağılır.

Okur testi basittir. Depoyu hiç görmemiş birine README'nin ilk ekranını verin ve iki yolu saymasını isteyin. Sayamıyorsa diyagram veya problem paragrafı zayıftır. Kurulum komutunu ancak bu testten sonra işletirsiniz. Video çekiyorsanız aynı iki yolu ve bir kapının durum değişimini gösterin, araç logosunu saymayın. Videodaki sürüm numarası, repodaki sürümle aynı olmalıdır. Ayrışırsa video yeniden çekilir veya eski sürüm diye etiketlenir. Etiketsiz eski video, çalışan sistemden daha yüksek sesle yanlış söyler.

```mermaid
flowchart LR
  A["Problem"] --> B["Diyagram"]
  B --> C["Olcu ve sinir"]
  C --> D["Kurulum"]
  D --> E["Demo"]
```

Nasıl okunur? Okur önce problemi ve diyagramı görür. Ölçü ve sınır, kurulumdan önce gelir. Demo en sonda, ölçüyü gösterir.

![Yetkinlik radarı, vitrinde iddia ettiğiniz eksenlerdir](../assets/svg/s20-1-radar.svg)

*Şekil. README'de derin dediğiniz eksenin capstone'da dosyası vardır.*

## Uygulama

README iskeleti, boş iddia bırakmaz.

```python
BOLUMLER = ("problem", "diyagram", "olcu", "sinir", "kurulum", "demo")


def readme_tamam(basliklar: list[str]) -> bool:
    return list(basliklar) == list(BOLUMLER)
```

`sinir` bölümü 'agent kurulmadı, gerekçe ADR-04' gibi bir cümle taşıyabilir. `olcu` bölümü faithfulness eşiği ve öncelik modeli eşiğini ayrı yazar. İkisi tek yüzde olmaz.

!!! warning "Sık yapılan hata"

    README'yi yalnızca kurulum komutu yapmak. Karar görünmeden komut incelenmez.

    Çalışmayan özelliği üretim hazır diye etiketlemek. Sınır cümlesi daha güvenilir bir kanıttır.

!!! tip "Bulutta yapmak"

    GitHub sayfası ve kısa bir video barındırma yeter. Ayrı bir pazarlama sitesi bu vitrin için şart değildir.

## Kontrol

- [ ] README problem, diyagram, ölçü, sınır, kurulum ve demo sırasını izliyor.
- [ ] Demo, bir kapının kırmızıdan yeşile geçtiğini gösteriyor.
- [ ] Sentetik veri notu ve kurs iskeleti ile kendi kodumun ayrımı duruyor.

## Daha fazlası

Capstone ağacı vitrinin kaynağıdır.

- [Capstone](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/capstone)
- [MLflow model kaydı](https://mlflow.org/docs/latest/ml/model-registry/)
