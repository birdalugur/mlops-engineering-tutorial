---
title: "Modül 08.8 — Rollback"
description: "Champion alias'ını önceki sürüme çevirerek bayt silmeden geri alır."
tags: ["rollback", "alias", "surum"]
level: orta
duration: "25 dk"
---

# Modül 08.8 — Rollback

!!! abstract "Bu bölümde"

    - Silinen bir dosyayla yapılamayan geri almayı görürsünüz.
    - Alias hareketini ve paketin özetinin birlikte geri gitmesini yazarsınız.
    - Geri alma olayının kimlik ve saat taşıdığını kontrol edersiniz.

## Neden

Champion 18 numarası kötü skor üretir. Nöbetçi 17 numarayı arar. Biri temizlik işi 17'nin ONNX dosyasını deney sanıp silmiştir. Registry satırı durur, URI 404 döner. İmaj etiketi de üzerine yazılmıştır. Geri alma konuşulur, yapılacak bayt yoktur. Servis 18'de kalır ve trafik kesilir.

Geri alma bir silme tersi değildir. Geri alma, alias'ın gösterdiği numarayı bir önceki numaraya çevirmektir. Önceki numaranın baytı sıcak önekte duruyordur. İmaj özü de o numaranın metadatasında yazılıdır. Hareket bir olaydır: kim, nereden, nereye, saat. Olay yoksa servis hâlâ hangi numarada olduğu bilinmeden yeniden başlatılır.

## Kavram

Sürüm stratejisi monoton numaradır. Yeni eğitim yeni numara açar, eskisini yerinde bırakır. `champion` alias'ı bir numarayı gösterir. `onceki_champion` son hareketten önceki numarayı tutar. Rollback, bu iki alanı yer değiştirir ve olayı yazar. İki adım geri gerekirse alias geçmişi bir listedir. Liste, temizlik işinin koruma kümesidir. Listedeki URI'ler [depolar](depolar.md) sayfasındaki sıcak önektedir.

Paket de alias ile gider. Model dosyası geri alınıp imaj eski kalırsa önişleme yeni, ağırlık eski olur. Metadata'daki imaj özü ile dosya URI'si aynı sürümün parçasıdır ve birlikte çözülür. Servis, numarayı konfigürasyonda tutmuyorsa alias çözümü yeni özü çeker. Pod'un yerel önbelleği eski özü tutuyorsa geri alma yarım kalır. Bu yüzden geri alma runbook'u pod'un yeniden çekmesini de söyler.

Geri alma kapıyı atlamaz. Önceki sürüm zaten bir kez kapıdan geçmiş bir numaradır. Yine de olay insan kimliği taşır çünkü üretim hareketidir. Otomatik geri alma, hata oranı eşiğini gören bir kontrolcüyse, kontrolcünün kimliği olayda görünür ve ertesi sabah insan bakar. Sessiz alias hareketi yoktur. İleri terfi [promotion](promotion.md) sayfasındaki kapılarla, geri hareket bu sayfadaki olayla kapanır.

```mermaid
sequenceDiagram
  participant Nobet as "Nöbetçi"
  participant Kayit as "Registry"
  participant Servis as "Servis"
  Nobet->>Kayit: "champion'ı önceki numaraya al"
  Kayit-->>Nobet: "olay ve özet"
  Servis->>Kayit: "alias'ı yeniden çöz"
  Servis-->>Nobet: "eski özet çalışıyor"
```

Nasıl okunur? Nöbetçi registry'de alias'ı çevirir, kayıt olay ve özeti döner. Servis alias'ı yeniden çözer ve nöbetçiye çalışan özeti bildirir. Çözüm atlanırsa pod eski bellekte kalır.

![Geri alınan sürümün formatı değişmeden durur](../assets/svg/s08-1-format-karsilastirma.svg)

*Şekil. Rollback format dönüştürmez. Önceki numaranın kendi formatı ve özüyle hizmete döner.*

## Uygulama

Fonksiyon alias'ı önceki numarayla değiştirir ve bir olay sözlüğü döndürür. Önceki numara yoksa hareket etmez. Kimlik boşsa reddeder.

```python
def geri_al(kayit: dict, kimlik: str) -> dict:
    if not kimlik:
        raise ValueError("geri alma kimliksiz")
    onceki = kayit.get("onceki_champion")
    if not onceki:
        raise RuntimeError("onceki surum yok")
    simdiki = kayit["champion"]
    kayit["champion"] = onceki
    kayit["onceki_champion"] = simdiki
    return {"kim": kimlik, "giden": simdiki, "gelen": onceki}
```

Kayıtta champion 18 ve önceki 17 ise dönüş `giden=18`, `gelen=17` olur ve sözlük yer değiştirir. Önceki alan boşsa `RuntimeError` çıkar, alias kıpırdamaz. Kimlik boşsa `ValueError` olur. Servis bu olaydan sonra alias'ı yeniden çözer ve pod imajı metadata'daki özü çeker.

!!! warning "Sık yapılan hata"

    - Geri almak için eski sürümün dosyasını silip yeniden eğitmek. Eğitim yeni bir numaradır, geri alma değildir. Alias önceki numaraya döner.
    - Dosyayı geri alıp imajı yeni özde bırakmak. Önişleme ve ağırlık ayrılır. İkisi aynı sürüm metadata'sından çözülür.

!!! tip "Bulutta yapmak"

    Yönetilen uç nokta bir model sürümüne bağlıysa geri alma o kaynağın trafiğini önceki sürüme çevirir. Kaynak, registry alias'ı ile aynı numarayı göstermelidir. İki yerde iki geri alma, iki gerçeklik üretir. Tek hareket kaydı tutun, diğerini ondan güncelleyin. Ücret, ayakta kalan ikinci uç nokta için konsoldan okunur.

## Kontrol

- [ ] Geri alma sonrası champion URI'si HEAD ile 200 döner.
- [ ] Olayda kimlik, giden numara ve gelen numara yazılıdır.
- [ ] Servis pod'u metadata'daki imaj özünü yeniden çekmiştir.

## Daha fazlası

- [MLflow alias](https://mlflow.org/docs/latest/ml/model-registry/)
- [Sigstore doğrulama](https://docs.sigstore.dev/cosign/verifying/verify/)
