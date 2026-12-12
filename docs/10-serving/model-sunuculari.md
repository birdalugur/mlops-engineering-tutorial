---
title: "Modül 10.3 — Model sunucuları"
description: "BentoML, MLServer, Triton, ONNX Runtime ve Ray Serve arasından yükleyici seçer."
tags: ["triton", "mlserver", "bentoml", "onnx"]
level: ileri
duration: "25 dk"
---

# Modül 10.3 — Model sunucuları

!!! abstract "Bu bölümde"

    - Tek süreçli servisin eşzamanlılıkta kuyruğa düştüğünü görürsünüz.
    - Sunucuların batch, format ve işletme yükünü karşılaştırırsınız.
    - TorchServe kurulumunu yeni işin varsayılanı yapmamayı gerekçelendirirsiniz.

## Neden

FastAPI süreci tek model nesnesi tutar ve her istek GIL arkasında sıraya girer. Dört çekirdek boştur, p95 yine büyür. Ekip replikayı artırır, her replika modeli yeniden yükler, bellek dörde katlanır. Dinamik batch ve paylaşılan yükleyici olmadığı için ölçek, verimsiz bir çarpımdır.

Model sunucusu bu çarpımı içeri alır. İstekleri kısa bir pencerede birleştirir, formatın runtime'ını kullanır, modeli bir kez yükler. Seçim, haritadaki kolaylık ve ölçek eksenidir. Kolay Python servisi BentoML veya MLServer ile kalır. Çok modelli GPU işi Triton'a gider. Kubernetes'te bu sunucuların çoğu KServe runtime'ı olarak da açılır.

## Kavram

BentoML, servis sınıfını ve modeli bir Bento olarak paketler. API Python'dır, imaj Bento'dan çıkar. MLServer, V2 inference protokolünü konuşur ve sklearn, XGBoost, ONNX gibi runtime'ları açar. KServe'in birçok standart runtime'ı MLServer veya kendi sunucusudur. Triton Inference Server, dinamik batch, eşzamanlı model çalıştırma ve GPU bellek paylaşımı sunar. ONNX Runtime, tek bir ONNX dosyasını CPU veya GPU'da yürütür ve Triton'un içinde de çalışabilir.

Ray Serve, Python objesini bir kümeye yayar ve bir istek içinde birden fazla modeli zincirler. İşletme yükü bir Ray kümesidir. TorchServe, mevcut kurulumlarda görülen bir PyTorch sunucusudur. Yeni servis bu kursta Triton, KServe runtime veya ONNX Runtime ile kurulur. Mevcut TorchServe işi duruyorsa taşıma ayrı bir plandır, gece bir varsayılan değişimi değildir.

Seçim üç soru sorar. Format ne. Eşzamanlı model sayısı kaç. Ekip Python servisi mi yoksa GPU runtime mı işletecek. Cevap haritaya konur. Protokol, mümkünse KServe'in de konuştuğu V2 protokolüdür. Böylece aynı istemci FastAPI kapısının arkasındaki sunucuyu değiştirince gövdeyi yeniden yazmaz. Sürüm pin'i [sürüm tablosu](../ek/surum-tablosu.md) içindedir, bu sayfa Triton'un yama numarasını uydurmaz.

```mermaid
flowchart LR
  A["Format"] --> D["Sunucu"]
  B["Eşzamanlı model"] --> D
  C["Ekip"] --> D
  D --> E["V2 protokol"]
```

Nasıl okunur? Format, model sayısı ve ekip aynı seçim kutusuna girer. Çıkış, mümkünse V2 protokol konuşan bir sunucudur. Protokol kutusu, istemcinin gövdesini sabit tutar.

![Serving araçlarının kolaylık ve ölçek konumu](../assets/svg/s10-3-serving-harita.svg)

*Şekil. Kolaylık ekseni Python servisine, ölçek ekseni Triton ve KServe runtime'ına yakındır.*

## Uygulama

Fonksiyon üç bayrağa göre bir sunucu adı döner. Bu ad bir kurulum sihirbazı değil, tasarım notunun ilk satırıdır. GPU ve çok model Triton'a gider.

```python
def sunucu_sec(gpu: bool, cok_model: bool, python_servis: bool) -> str:
    if gpu and cok_model:
        return "triton"
    if python_servis and not gpu:
        return "bentoml"
    return "mlserver"
```

GPU ve çok model `triton` döner. Python servisi ve GPU yoksa `bentoml` döner. Diğer kombinasyon `mlserver` döner çünkü V2 protokolü KServe runtime'ı ile aynı çizgidedir. TorchServe dönüş değerleri arasında yoktur. Seçilen sunucunun imaj özü, registry sürümünün paket alanına yazılır.

!!! warning "Sık yapılan hata"

    - Tek süreçli API'yi replika ile çoğaltıp bellek maliyetini görmemek. Sunucu modeli bir kez yükler, isteği içeride gruplar.
    - Her yeni iş için TorchServe kurmak. Yeni iş Triton, MLServer veya KServe runtime ile açılır. Eski kurulum ayrı bir taşıma planıdır.

!!! tip "Bulutta yapmak"

    Bulutun yönetilen Triton veya özel runtime'ı aynı protokolü sunabilir. Sunmuyorsa KServe 0.21 runtime'ı kendi kümenizde kalır. GPU örneği, modelin sığdığı en küçük profildir. Profilün saatlik ücreti konsoldan okunur.

## Kontrol

- [ ] Seçilen sunucunun adı ve protokolü tasarım notunda yazılıdır.
- [ ] Aynı istemci gövdesi, sunucu değişince V2 sözleşmesi sayesinde yeniden yazılmaz.
- [ ] Yeni prod servisi TorchServe imajı açmaz.

## Daha fazlası

- [Triton Inference Server](https://docs.nvidia.com/deeplearning/triton-inference-server/user-guide/docs/index.html)
- [MLServer](https://mlserver.readthedocs.io/)
