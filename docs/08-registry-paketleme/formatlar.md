---
title: "Modül 08.3 — Model formatları"
description: "Pickle riskini, ONNX, TorchScript, SavedModel, safetensors ve GGUF seçimini ayırır."
tags: ["onnx", "safetensors", "pickle", "format"]
level: orta
duration: "25 dk"
---

# Modül 08.3 — Model formatları

!!! abstract "Bu bölümde"

    - Pickle yüklemesinin neden kod çalıştırabildiğini bir tehdit yoluyla görürsünüz.
    - Taşınabilirlik, hız ve güvenlik sütunlarına göre format seçersiniz.
    - sklearn modelini ONNX baytına çeviren bir fonksiyon yazarsınız.

## Neden

Bir araştırma deposundan inen `model.pkl` staging'de yüklenir. Dosya bir sklearn ağacı gibi görünür. Pickle açıcı, gömülü bir indirgeyiciyi çalıştırır ve süreç, model skorundan önce dışarı bir istek atar. Staging'in hizmet hesabı dardır, istek reddedilir, yine de yükleme bir yan etki denemiştir. Aynı dosya prod hesabıyla açılırsa deneme prod kimliğiyle gider. Format seçimi bu sınırdır.

İkinci olay taşınabilirliktir. Eğitim PyTorch iledir, servis ONNX Runtime ister. `state_dict` kopyalanır ama önişleme Python fonksiyonu dosyada kalmaz. Skorlar sessizce kayar. Format, ağırlığın yanında girdi tensörünün adını ve şeklini de taşımıyorsa paket eksiktir. Karşılaştırma görseli üç sütunu birden sorar: taşınabilirlik, hız, güvenlik.

## Kavram

Pickle ve ona dayanan joblib, Python nesnesini serileştirir. Açılış, sınıfta tanımlı kodu çalıştırabilir. Güvenmediğiniz bir depodan inen pickle dosyası yüklenmez. Kendi eğitiminizin pickle'ı bile, depo yetkisi genişse tedarik zincirinde değişmiş olabilir. Üretim değiş tokuşu, kod çalıştırmayan bir formata yapılır. sklearn için bu çoğu zaman ONNX'tir. PyTorch ağırlığı için safetensors tensör taşır, kod taşımaz. GGUF, nicemlenmiş büyük model ağırlığını ayrı bir yükleyiciyle okur.

ONNX, hesap grafını işlem düğümleriyle yazar. ONNX Runtime, TensorRT veya OpenVINO aynı dosyayı farklı donanımda çalıştırır. Dönüşüm, desteklenmeyen bir katmanda kırılır. Kırılma sessiz bir skor farkı da olabilir. Bu yüzden dönüşümden sonra aynı girdiyle eğitim çerçevesi ve ONNX çıktısı karşılaştırılır. TorchScript ve `torch.export` PyTorch grafını dondurur. SavedModel, TensorFlow grafını bir dizin olarak saklar. Hepsi imza (girdi adı ve şekli) taşır.

Seçim, servisin yükleyicisine bakar. Triton ve KServe runtime'ları ONNX, TensorRT ve framework formatlarını bildirir. Python pickle isteyen bir pyfunc, güven sınırının içinde kalır: bayt yalnızca kendi eğitiminizden gelir, imza doğrulanır, süreç ağsız bir kullanıcıyla açılır. Dışarıdan inen ağırlıkta varsayılan safetensors veya ONNX'tir. Görseldeki güvenlik sütunu bu ayrımı taşır.

```mermaid
flowchart LR
  A["Eğitim çerçevesi"] --> B["Dönüşüm"]
  B --> C["Sayısal karşılaştırma"]
  C --> D["Kayıt formatı"]
  D --> E["Runtime"]
```

Nasıl okunur? Çerçeve önce dönüşür, sonra aynı girdiyle sayısal olarak karşılaştırılır. Kayıt, karşılaştırma kutusundan sonra gelir. Runtime, kayıttaki formatı açar.

![Pickle yüklemesinin gömülü kodu çalıştırabileceğini gösteren uyarı](../assets/svg/s08-3-pickle.svg)

*Şekil. Sol kolon güvenilmeyen pickle açılışını, sağ kolon kod yürütmeyen formatları durur.*

## Uygulama

Dönüşüm, girdi tensörünün adını ve özellik sayısını açık yazar. Dosya yazıldıktan sonra bayt uzunluğu sıfırsa fonksiyon hata verir. Sayısal karşılaştırma çağıran işin sorumluluğundadır.

```python
def sklearn_onnx(model, ozellik: int, yol: str) -> str:
    from skl2onnx import convert_sklearn
    from skl2onnx.common.data_types import FloatTensorType

    if ozellik < 1:
        raise ValueError("ozellik sayisi yok")
    onnx_model = convert_sklearn(
        model,
        initial_types=[("float_input", FloatTensorType([None, ozellik]))],
    )
    govde = onnx_model.SerializeToString()
    if not govde:
        raise RuntimeError("onnx bos")
    with open(yol, "wb") as handle:
        handle.write(govde)
    return yol
```

Özellik sayısı 0 ise dönüşüm başlamaz. Boş serileştirme `RuntimeError` verir. Dönen yol, registry sürümünün format alanı `onnx` ile kaydedilir. Aynı 8 satırlık bir örneklem, eğitim modeli ve ONNX Runtime üzerinde skorlanır. Fark eşiği aşılırsa alias güncellenmez. Pickle dosyası bu fonksiyonun çıktısı değildir.

!!! warning "Sık yapılan hata"

    - İnternetten inen `.pkl` dosyasını prod sürecinde açmak. Yükleme kod çalıştırabilir. Dış ağırlık safetensors veya ONNX ile alınır.
    - ONNX dönüşümünden sonra skor karşılaştırmasını atlamak. Graf dönüşür, önişleme Python'da kalırsa prod skoru kayar.

!!! tip "Bulutta yapmak"

    Bulutun model optimizasyon hizmeti ONNX veya TensorRT derlemesi sunabilir. Derlenmiş dosya yine bir sürümdür ve kaynak ONNX'in alias'ına metadata olarak yazılır. Dönüşüm işinin kimliği, eğitim kimliğinden ayrıdır. Bölge, dosyanın yazıldığı kovadır.

## Kontrol

- [ ] Prod artefaktının format alanı pickle veya joblib değildir.
- [ ] ONNX dönüşümü, aynı örneklemde çerçeve skoruyla karşılaştırılmış ve fark kayda yazılmıştır.
- [ ] Girdi tensörünün adı ve şekli artefaktın içinden okunur.

## Daha fazlası

- [ONNX giriş](https://onnx.ai/onnx/intro/)
- [safetensors](https://huggingface.co/docs/safetensors/index)
