---
title: "Modül 18.6 — Fine-tuning operasyonu"
description: "SFT, LoRA ve DPO işlerini veri sürümü, eval ve adaptör servisiyle işletmek."
tags: [llmops, lora, fine-tuning]
level: ileri
duration: 35 dk
---

# Modül 18.6 — Fine-tuning operasyonu

!!! abstract "Bu bölümde"

    - Tam ince ayar ile LoRA adaptörünün artefakt farkını yazarsınız.
    - Eğitim verisini sürümler ve eval kapısına bağlarsınız.
    - Çoklu adaptörü tabanı kopyalamadan servis edersiniz.

## Neden

Ekip, temsilci üslubunu öğretmek için tabanın tüm ağırlığını güncelledi. Artefakt onlarca gigabayt oldu. Üslup regresyonu çıkınca geri alma, eski dev ağırlığı yeniden indirmekti. O sırada politika cevapları da etkilendi, çünkü üslup verisi ile politika cümleleri aynı kümede karışmıştı.

LoRA bu işi küçük matrislerde tutar. Taban W donuktur. Öğrenen A ve B küçüktür. Adaptör değişir, taban yerinde kalır. Şekil tam ince ayar ile bu ayrımı yan yana koyar. Çoklu adaptör, aynı tabanı kopyalamadan servis edilir. Üslup adaptörü ile başka bir ekibin adaptörü aynı süreçte yan yana durabilir ve eval'leri ayrıdır.

## Kavram

SFT, supervised fine-tuning, örnek girdi ve beklenen çıktı ile denetimli uyarlamadır. DPO, direct preference optimization, tercih çiftleriyle davranışı hizalar. İkisi de veri seti ister. Veri setinin sürümü, lisansı ve kişisel veri taraması eğitim işinin kapısıdır. Destek biletinden üretilen örnek, maskesiz müşteri cümlesi içeremez. Politika metni bu kümeye kopyalanmaz. Politika RAG'de kalır. İnce ayar, üslup ve şema disiplini gibi yavaş değişen davranış içindir.

TRL, Axolotl ve Unsloth bu eğitimi koşturan araçlardandır. Seçim, ekibin tekrar edebildiği komuta ve kaydedilen hiperparametreye bakarak yapılır. İş, orkestrasyon görevidir: veri hash'i, taban model digest'i, adaptör çıktısı ve eval raporu aynı koşudadır. MLflow 3.18.1 bu koşuyu kaydeder. Başarısız eval, adaptörü üretim takma adına almaz.

QLoRA, tabanı nicel tutup adaptörü öğrenen yoldur. Bellek kazancı vardır. Kalite yine altın kümeyle ölçülür. Adaptör servisi, istekteki ekip veya iş anahtarına göre doğru adaptörü yükler. Yanlış adaptör, başka ekibin üslubunu destek müşterisine taşır. Anahtar, prompt sürümü kadar izde görünür.

Eğitim ile sunum aynı GPU havuzunu paylaşıyorsa kuyruk ikisini ayırır. Eğitim işi, mesai içi çıkarım SLO'sunu yiyemez. Checkpoint, yarıda kesilen işin sürdüğü dosyadır. Checkpoint kişisel veri içerebileceği için saklama süresi ve erişim, model kartındaki notla birlikte yazılır.

```mermaid
flowchart LR
  A["Maskeli veri"] --> B["LoRA egitimi"]
  B --> C["Eval"]
  C --> D{"Esik"}
  D -->|"gecer"| E["Adaptor takma adi"]
  D -->|"kalir"| F["Aday arsiv"]
```

Nasıl okunur? Maskeli veri LoRA eğitimine girer, çıktı eval'den geçer. Eşik üstü adaptör takma adı alır. Eşik altı aday arşivde kalır.

![LoRA adaptörü ile tam ince ayar](../assets/svg/s18-5-lora.svg)

*Şekil. Taban ağırlık donuktur. Küçük matrisler öğrenir ve adaptör değişir.*

## Uygulama

Koşu kaydı, taban digest ile adaptörü birbirine kilitler.

```python
def adaptor_kaydi(taban: str, veri_hash: str, faithfulness: float, esik: float = 0.80) -> dict:
    return {
        "taban": taban,
        "veri": veri_hash,
        "yayin": faithfulness >= esik,
    }
```

`yayin` yanlışsa servis bu adaptörü yüklemez. İstekte adaptör adı yoksa tabanın kendi davranışı kullanılır ve izde `adaptor=yok` yazılır. Çoklu LoRA yapılandırması, adları allowlist ile sınırlar. Allowlist dışı ad 400 döner.

!!! warning "Sık yapılan hata"

    Politika sayfalarını SFT kümesine kopyalamak. Sayfa değişince adaptör eski süreyi taşımaya devam eder.

    Maskesiz bilet metniyle eğitmek. Checkpoint, kişisel verinin ikinci kopyası olur.

!!! tip "Bulutta yapmak"

    Yönetilen bir eğitim işi GPU kuyruğunu üstlenebilir. Veri maskesi, eval eşiği ve hangi adaptörün üretim takma adı olduğu sizin kaydınızdadır.

## Kontrol

- [ ] Adaptör kaydında taban digest, veri hash'i ve eval sonucu var.
- [ ] Eşik altı adaptör servis allowlist'inde yok.
- [ ] Eğitim kümesinde ham e-posta ve ham müşteri numarası yok.

## Daha fazlası

MLflow 3.18.1 pinleri [sürüm tablosundadır](../ek/surum-tablosu.md).

- [MLflow model kaydı](https://mlflow.org/docs/latest/ml/model-registry/)
- [vLLM 0.35.0](https://docs.vllm.ai/en/v0.35.0/)
