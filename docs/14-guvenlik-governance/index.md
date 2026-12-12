---
title: "Modül 14 — Güvenlik ve Uyumluluk"
description: "Tehdit yüzeyi, tedarik zinciri, kimlik, ağ, gizlilik ve risk çerçevesini tek güvenlik düzeninde toplar."
tags: [guvenlik, uyumluluk, yonetisim]
level: ileri
duration: 30 dk
---

# Modül 14 — Güvenlik ve Uyumluluk

!!! abstract "Bu bölümde"

- Tehdit kaydını varlık, etki ve kontrol olarak aynı satırda okursunuz.
- İmza, kimlik, ağ ve gizlilik kapılarını yayın kararının önüne koyarsınız.
- Laboratuvarın ret gözlemi ile uyum dosyasının alanlarını eşlersiniz.

## Neden

Cuma akşamı skor servisi yeni bir imajla açıldı. Küme yeşildi, hata oranı yerindeydi, nöbetçi dağıldı. Pazartesi güvenlik kaydı, imajda imza özeti olmadığını ve taban katmanda yayımlanmış bir açık bulunduğunu yazıyordu. Servis üç gün o katmanla cevap vermişti. Aynı hafta risk ekibi eğitim dosyasının kimden geldiğini aradı. Kayıt yoktu. Artefaktın kimliği ve verinin amacı aynı yayın kararında boştu. Olayın bedeli bir yama satırından büyüktü çünkü kapı, imaj kümede çalıştıktan sonra aranmıştı.

Üretimde güvenlik, yayın kapısında duran kanıttır. Kanıtın türü sayfaya göre değişir: imza, rol, ağ kuralı, amaç kaydı, denetim satırı. Mevzuat başlıkları da bu kapının belgesidir. Bu modüldeki mevzuat özetleri hukuki tavsiye değildir. Yükümlülüğün güncel hali resmi metindedir. Bu ders yürürlük tarihi, ücret ve sertifika kodu yazmaz.

## Kavram

Tehdit modeli, varlığı, etkiyi ve kontrolü aynı satırda tutar. Satırın konu adları veri zehirleme (eğitim kümesine müdahalenin etkisi), model hırsızlığı (yoğun sorguyla karar yüzeyini kopyalama girişiminin etkisi), üyelik çıkarımı (bir kaydın eğitimde olup olmadığını kestirme girişiminin etkisi), hasmane girdi (kararı değiştiren meşru görünümlü girdi), tedarik zinciri ve istem enjeksiyonudur (güvenilmeyen metnin talimatın önüne geçme girişimi). Her ad bir etki cümlesi ve bir kapı ister. Kapının kanıtı laboratuvarda veya denetim izinde görünür.

Tedarik sayfası SBOM (yazılım malzeme listesi), imza ve safetensors (tensörü kod çalıştırmadan okuyan biçim) üzerinde durur. Kimlik sayfası RBAC (rol tabanlı erişim denetimi), iş yükü kimliği ve sır kasasını anlatır. Ağ sayfası NetworkPolicy (podlar arası izin listesi), pod güvenlik standardı ve Kyverno politikasını gösterir. Gizlilik sayfası amaç sınırlamasını, silme hakkını ve kişisel veriyi işler. Sonraki sayfalar Avrupa Birliği yapay zeka düzenini, Kanada ve Türkiye başlıklarını, risk çerçevelerini, denetim izini ve model kartını açar.

Yayın kapısı iki gözlemlenebilir sonuç arar. Birincisi, imza işareti taşımayan imajın kümede reddedilmesidir. İşaret, boru hattı cosign doğrulamasını geçirdikten sonra yazılır. İkincisi, model için uyum dosyasının dolu olmasıdır. Dosyada amaç, veri notu, risk çalışma kağıdı, imza kaydı, gözetmen ve sahip durur. Laboratuvar bu iki sonucu depo kökünden yürür. Kontrol listesi aynı sonuçları madde madde işaretletir. Araç sürümü bu sayfalarda sabitlenmez. Bayrak değişmişse aracın kendi belgesi esas alınır.

Sayfalar birbirine kardeş bağlantıyla gider. Resmi mevzuat ve araç belgeleri https adresindedir. İstem enjeksiyonunun koruma katmanı dil modeli operasyonunda ayrıntılanır. Bu modül etkiyi, kapıyı ve kanıtın yerini yazar. Okuma sırası tehdit modelinden başlar, laboratuvar ve kontrol listesiyle kapanır.

```mermaid
flowchart LR
  A["Varlık"] --> B["Tehdit kaydı"]
  B --> C["Kontrol"]
  C --> D["Kanıt"]
  D --> E["Gözden geçirme"]
```

Nasıl okunur? Soldan sağa ok, varlığın önce kayıt, sonra kontrol ve kanıt ile bağlandığını gösterir. Gözden geçirme, kanıtın sahibi olan ekibin kaydı kapattığı yerdir.

![Modül 14 güvenlik ve uyumluluk kapak görseli](../assets/svg/s14-banner.svg)

*Şekil. Modül, tedarik zincirini, gizliliği ve yapay zeka düzenini aynı operasyon dilinde toplar.*

![Modül 14'ün kurs haritasındaki yeri](../assets/svg/s14-konum.svg)

*Şekil. Güvenlik ve uyumluluk, yayınlanmış modelin işletme halkasındaki yerini gösterir.*

![Veriden çıktıya uzanan saldırı yüzeyi](../assets/svg/s14-1-saldiri.svg)

*Şekil. Her ok bir güven sınırıdır. Sınırın kanıtı sonraki sayfalarda tek tek kurulur.*

## Uygulama

Aşağıdaki kayıt, kontrolün adını, sahibini ve kanıtını boş bırakmayı reddeder. Yerel betik küme istemez. Kubernetes örneği ad alanına kısıtlı pod standardını yazar. Bulut örneği sahip ve veri sınıfını etiket olarak taşır. Sürüm numarası yoktur.

=== "Yerel"

    ```python
    def kontrol_paketi(ad: str, sahip: str, kanit: str) -> dict:
        if not ad.strip() or not sahip.strip() or not kanit.strip():
            raise ValueError("ad, sahip ve kanit zorunlu")
        return {
            "ad": ad.strip(),
            "sahip": sahip.strip(),
            "kanit": kanit.strip(),
            "durum": "acik",
        }


    if __name__ == "__main__":
        kayit = kontrol_paketi("imza", "platform", "cosign verify kaydi")
        assert kayit["durum"] == "acik"
        assert kayit["sahip"] == "platform"
        print(kayit["ad"])
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Namespace
    metadata:
      name: ml-skor
      labels:
        pod-security.kubernetes.io/enforce: restricted
        pod-security.kubernetes.io/audit: restricted
        pod-security.kubernetes.io/warn: restricted
    ```

=== "Bulut"

    ```yaml
    service: skor
    owner: risk
    data_class: kisisel
    signature_required: true
    human_oversight: gozetmen
    ```


Bu modüldeki mevzuat özetleri hukuki tavsiye değildir. Güncel metin resmi kaynaktadır.

!!! warning "Sık yapılan hata"

- Küme yeşil diye modeli ve imajı güvenli saymak. Ayakta olma kaydı imzayı ve veri amacını taşımaz.
- Mevzuat başlığını slayta yazıp madde metnini açmamak. Slaytın yanında resmi metin de açılır.

!!! tip "Bulutta yapmak"

Yönetilen Kubernetes aynı Namespace etiketini ve aynı rol nesnesini kabul eder. Bulut kimliğini hizmet hesabına bağlayın. Uzun ömürlü erişim anahtarını imaj katmanına koymayın. Etiket adlarını yereldeki sahip ve veri sınıfıyla aynı tutun ki denetim kaydı ortamlar arasında dağılmasın.

## Kontrol

- [ ] İki yayın boşluğunu, imza ve veri amacı, kendi cümlemle yazdım.
- [ ] Modüldeki mevzuat özetinin hukuki tavsiye olmadığını not ettim.
- [ ] Laboratuvar bağlantısını ve kontrol listesini modülün kapanışı olarak gördüm.

## Daha fazlası

- [OWASP makine öğrenmesi güvenliği](https://owasp.org/www-project-machine-learning-security-top-10/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [Tehdit modeli](tehdit-modeli.md)
- [Kontrol listesi](kontrol-listesi.md)
- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/14-guvenlik)
