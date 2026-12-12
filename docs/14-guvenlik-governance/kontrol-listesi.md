---
title: "Modül 14 — Kontrol listesi"
description: "İmzasız imajın reddini ve model uyum dosyasının tamamını gözlemlenebilir maddelere böler."
tags: [kontrol, uyum, imza]
level: ileri
duration: 20 dk
---

# Modül 14 — Kontrol listesi

!!! abstract "Bu bölümde"

- Modülün bitti sayıldığı iki gözlemi adıyla yazarsınız.
- Uyum dosyasının alanlarını boş bırakmadan işaretlersiniz.
- Resmi metin okunmadan kapanan mevzuat maddesini açık bırakırsınız.

## Neden

Yayın adayı cuma toplantısına geldi. İmaj kümede çalışıyordu. Uyum dosyası bir başlıktı. Toplantı iki soru sordu. İşaretsiz imaj reddediliyor mu. Modelin kartı, risk notu, imza kaydı ve gözetmeni dolu mu. İkisi de gösterilemedi. Aday, iki gözlem eksik olduğu için ertelendi.

Bu liste, modülün tamamlandı sayılması için gözlemlenebilir maddeleri tutar. Birinci gözlem, imza işareti taşımayan imajın kümede reddedilmesidir. İkinci gözlem, model için uyum dosyasının hazır olmasıdır. EU AI Act çalışma kağıdı bu dosyanın risk satırıdır. Bu sayfa hukuki tavsiye değildir. Yürürlük tarihi ve sertifika kodu listede yoktur. Resmi metin okunmadan o satır işaretlenmez.

## Kavram

Ret gözlemi laboratuvar politikasıyla yürür. Politika Enforce durur. İşaretsiz podun kabul mesajı, cosign imzasının şart olduğunu söyler. İşaret, verify komutu geçtikten sonra yazılır. Küme yoksa dosya doğrulaması not edilir ve ret maddesi açık kalır. Açık madde, tamamlandı diye kapanmaz. Küme kurulunca aynı pod yeniden denenir. Mesaj tutanağa yapıştırılır.

Uyum dosyasında amaç, veri, risk notu, imza, gözetim ve sahip dolu olur. Risk notu, çalışma kağıdının aday bayrağını ve açılan resmi metnin kimliğini taşır. Kimlik, CELEX 32024R1689 kaydından kopyalanır. NIST AI RMF ve ISO/IEC 42001 satırları kanıt yolu ister. Sertifika kodu bu listede üretilmez. PIPEDA, Quebec Law 25, KVKK ve GDPR satırları resmi adres açıldıktan sonra işaretlenir. Adres açılmadan kutu dolmaz.

Yan maddeler ret ve dosyayı ayakta tutar. Tehdit satırında etki ve kontrol vardır. Malzeme listesi ve safetensors kapısı yazılır. Rol, tek kaynak ve tek fiille durur. Ağ politikası ve kısıtlı pod standardı aynı ad alanındadır. Silme kuyruğu eğitim görüntüsünü de sayar. Denetim izi model sürümünü taşır. Bu maddeler dosyanın içidir. Dosya ve ret birlikte tamamlanır.

Toplantı tutanağı iki cümleyle kapanır. İşaretsiz imaj reddedildi. Uyum dosyası hazır. Cümlelerin altında mesajın kopyası ve dosyanın yolu durur. Yol açılınca altı alan görünür. Altı alan görünmeden ikinci cümle yazılmaz.

Bu sayfa hukuki tavsiye değildir. Yükümlülük, istisna, yürürlük aşaması ve sertifika durumu resmi metindedir. Bu ders tarih ve belge kodu yazmaz. Güncel metin için aşağıdaki resmi kaynağa bakın.

```mermaid
mindmap
  root((Kontrol))
    İmza
      Ret
    Uyum
      Kart
      Risk
    Erişim
      Rol
    Gizlilik
      Amaç
      Silme
    Denetim
      İz
      Gözetmen
```

Nasıl okunur? Kök, modülün kapanış kontrolüdür. İmza dalı ret gözlemini, uyum dalı kartı ve risk notunu, diğer dallar ise iç kapıları tutar.

![Yayın öncesi uyum dosyası](../assets/svg/s14-4-uyumluluk.svg)

*Şekil. Sekiz satır, kontrol listesinin dosya tarafındaki gözlemlenebilir alanlarıdır.*

## Uygulama

Yerel betik uyum dosyasındaki boş alanları listeler. Liste boşalınca dosya hazır sayılır. Kubernetes örneği ret politikasının adını sabitler. Bulut örneği iki kapanış cümlesinin etiketini tutar. Betik sertifika kodu ve tarih üretmez.

=== "Yerel"

    ```python
    ALAN = ("amac", "veri", "risk_notu", "imza", "gozetim", "sahip")


    def eksikler(kart: dict) -> list[str]:
        return [alan for alan in ALAN if not str(kart.get(alan, "")).strip()]


    if __name__ == "__main__":
        bos = eksikler({"amac": "kredi on eleme"})
        assert "imza" in bos and "gozetim" in bos
        dolu = {
            "amac": "kredi on eleme",
            "veri": "basvuru ozeti",
            "risk_notu": "resmi metin okundu",
            "imza": "cosign verify kaydi",
            "gozetim": "risk",
            "sahip": "model",
        }
        assert eksikler(dolu) == []
        print("hazir")
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: kyverno.io/v1
    kind: ClusterPolicy
    metadata:
      name: require-signed-images
    spec:
      validationFailureAction: Enforce
      background: false
      rules:
        - name: check-image-signature-annotation
          match:
            any:
              - resources:
                  kinds: ["Pod"]
          validate:
            message: İmaj cosign imzası olmadan kabul edilmez.
            pattern:
              metadata:
                annotations:
                  mlops.dev/signed: "true"
    ```

=== "Bulut"

    ```yaml
    unsigned_image_rejected: observed
    compliance_file_ready: observed
    certificate_code: ""
    effective_date_in_repo: false
    owner: yayin
    ```


!!! warning "Sık yapılan hata"

- Dosya doğrulamasını ret gözlemi diye işaretlemek. Ret, kümede işaretsiz podun mesajıdır.
- Risk satırını resmi metni açmadan doldurmak. Kimlik, EUR-Lex kaydından kopyalanır.

!!! tip "Bulutta yapmak"

Yönetilen kümede aynı ClusterPolicy ret mesajını üretir. Mesajın metnini tutanağa yapıştırın. Uyum dosyasını belge ambarında sürümleyin. Sürüm tarihi ambarın kaydıdır. NIST, ISO, GDPR, EU AI Act, PIPEDA ve KVKK için resmi sayfayı açmadan kutuyu kapatmayın. Sertifika kodunu listeden üretmeyin.

## Kontrol

- [ ] İşaretsiz imajın kümede reddedildiğini veya küme yoksa maddenin açık kaldığını gördüm.
- [ ] Uyum dosyasında amaç, veri, risk notu, imza, gözetim ve sahip dolu.
- [ ] Mevzuat satırlarını resmi metne bakarak işaretledim. Bu liste hukuki tavsiye değildir.

## Daha fazlası

- [Kyverno belgeleri](https://kyverno.io/docs/)
- [SLSA belirtimi](https://slsa.dev/spec/latest/)
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
- [Lab](lab.md)
- [Sorumlu AI](sorumlu-ai.md)
