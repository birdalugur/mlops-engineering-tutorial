---
title: "Modül 14.2 — Tedarik zinciri"
description: "Bağımlılık taraması, malzeme listesi, imza, safetensors ve SLSA ile model dosyasını kümeden önce doğrular."
tags: [tedarik, sbom, imza]
level: ileri
duration: 25 dk
---

# Modül 14.2 — Tedarik zinciri

!!! abstract "Bu bölümde"

- Bağımlılık taramasını ve yazılım malzeme listesini yayın kapısına bağlarsınız.
- Pickle riskini kavram olarak bırakıp safetensors kapısını kurarsınız.
- Cosign doğrulamasını ve SLSA kaynak beyanını resmi belirtimle okursunuz.

## Neden

Eğitim işi, paylaşılan kovadan bir model dosyası çekti. İşin ağı o ana kadar yalnızca veri kovasına gidiyordu. Dosya açıldıktan sonra süreç, beklenmedik bir adrese çağrı yaptı. Dosyanın uzantısı pickle idi. Defteri tutan kimse dosyayı açmadan önce özetini ve sahibini yazmamıştı. Eğitim kimliği, o çağrının taşıdığı yetkiyle dışarı baktı. Olay, skor bozulmadan önce sürecin içinde kodun çalışmasıydı. Kapı, dosya kümede açıldıktan sonra arandı.

Tedarik kapısı bu olayı kümeden önce keser. Kapı dört kanıt ister: malzeme listesi, tarama kaydı, imza ve güvenli model biçimi. SLSA, yazılım tedarik zinciri düzeyleri belirtimidir. Derlemenin hangi sistemde ve hangi girdilerle üretildiğini kaynak beyanı anlatır. Düzey tanımları resmi belirtimdedir. Bu sayfa düzey numarası atamaz. Araç sürümü de sabitlenmez. Bayrak değişmişse Sigstore belgesi esas alınır.

## Kavram

SBOM, yazılım malzeme listesidir. Paket adı, sürüm ve bileşenlerin birbirine bağını taşır. SPDX ve CycloneDX iki yaygın liste biçimidir. Tarama, listedeki sürümleri yayımlanmış açık kayıtlarıyla karşılaştırır. Trivy, imaj ve dosya sistemi tarayıcısıdır. pip-audit, Python bağımlılıklarını aynı kayıtlarla karşılaştırır. Tarayıcı yama uygulamaz. Bulgu, sahibi ve erteleme gerekçesi yazılarak boru hattında durur. Gerekçesiz erteleme, kapının açık kalmasıdır. Gerekçe yayın notuna tarihli yazılır, bu ders o tarihi uydurmaz.

Python pickle, serileştirme biçimidir ve yüklenirken kod çalıştırabilir. Etki, eğitim veya servis sürecinde başkasının kodunun çalışmasıdır. Kapı, uzantısı pickle olan dosyayı açmaz. safetensors, tensör adlarını ve baytlarını başlık uzunluğuyla saklayan biçimdir. Yükleyici bu başlığı okur. Uzantı denetimi ilk kapıdır. Asıl okuma safetensors yükleyicisindedir. Dosya, imzalanmış özetle birlikte kayıt defterine girer. Özeti yazılmamış dosya eğitim işine verilmez.

cosign, imajı veya model artefaktını bir anahtarla ya da kısa ömürlü sertifikayla imzalayan araçtır. Doğrulama, imzanın özetle eşleştiğine ve sertifika kimliğinin beklenen üreticiye ait olduğuna bakar. Rekor, imzanın düştüğü şeffaflık günlüğüdür. Kümedeki öğretim politikası, doğrulama geçtikten sonra yazılan işarete bakabilir. Boru hattı önce cosign verify çalıştırır, işareti ondan sonra yazar. Güncel bayraklar Sigstore belgesindedir. Eski bir genel bakış adresi taşınmış olabilir. Doğrulama sayfası bu yüzden ayrıca bağlıdır.

Malzeme listesi, imza kaydı ve biçim kararı aynı yayın notunda durur. Notun sahibi platform ekibidir. Model sahibi, hangi dosyanın eğitimde açılacağını bu notla sınırlar. Kayıt defterindeki özet, kümedeki imaj alanına yazılır. Yayın referansı sha256 özetidir. Etiket, örnekteki alanın yerini gösterir. Özet, kayıt defterinin verdiği değerdir.

```mermaid
sequenceDiagram
  participant Uretici as Üretici
  participant Tarama as Tarama
  participant Imza as Cosign
  participant Kayit as Kayıt
  participant Kume as Küme
  Uretici->>Tarama: malzeme listesi
  Tarama-->>Uretici: bulgu kaydı
  Uretici->>Imza: artefakt özeti
  Imza-->>Kayit: imza
  Kayit->>Kume: özet ve imza
  Kume-->>Uretici: kabul kararı
```

Nasıl okunur? Üretici önce taramadan bulgu kaydı alır, sonra özeti imzalar. Küme, kayıt defterindeki özet ve imza dururken kabul kararını üretir.

![Yayın öncesi uyum dosyası](../assets/svg/s14-4-uyumluluk.svg)

*Şekil. İmza ve SBOM, model kartının yanında duran yayın kanıtlarıdır.*

## Uygulama

Yerel betik pickle uzantısını reddeder, safetensors adını kabul eder ve malzeme listesindeki boş sürümü geri çevirir. Yükleyici fonksiyonu safetensors başlığını okur. Kubernetes örneği, doğrulama geçtikten sonra yazılan işareti taşır. Bulut örneği cosign doğrulamasını anahtar dosyası ve imaj değişkeni olmadan başlatmaz. Sürüm pini yoktur.

=== "Yerel"

    ```python
    from pathlib import Path


    def model_yolu(yol: str) -> Path:
        path = Path(yol)
        ad = path.name.lower()
        if ad.endswith(".pkl") or ad.endswith(".pickle"):
            raise ValueError("pickle dosyasi acilmaz")
        if not ad.endswith(".safetensors"):
            raise ValueError("beklenen uzanti safetensors")
        return path


    def anahtarlari_oku(yol: str) -> list[str]:
        hedef = model_yolu(yol)
        from safetensors import safe_open

        with safe_open(hedef, framework="numpy", device="cpu") as handle:
            return list(handle.keys())


    def sbom_ozeti(bilesenler: list[dict]) -> dict:
        satirlar = []
        for bilesen in bilesenler:
            ad = str(bilesen.get("ad", "")).strip()
            surum = str(bilesen.get("surum", "")).strip()
            if not ad or not surum:
                raise ValueError("bilesen adi ve surumu zorunlu")
            satirlar.append({"ad": ad, "surum": surum})
        return {"adet": len(satirlar), "bilesenler": satirlar}


    if __name__ == "__main__":
        try:
            model_yolu("agirlik.pkl")
            raise SystemExit("pickle gecmemeli")
        except ValueError as exc:
            assert "pickle" in str(exc)
        assert model_yolu("agirlik.safetensors").suffix == ".safetensors"
        ozet = sbom_ozeti([{"ad": "pyyaml", "surum": "kilit"}])
        assert ozet["adet"] == 1
        print(ozet["adet"])
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Pod
    metadata:
      name: skor
      namespace: ml-skor
      annotations:
        mlops.dev/signed: "true"
    spec:
      automountServiceAccountToken: false
      containers:
        - name: skor
          image: registry.example.com/skor:denetim
    ```

=== "Bulut"

    ```bash
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ -z "${IMAJ:-}" ]]; then
      echo "IMAJ zorunlu" >&2
      exit 1
    fi
    if [[ ! -f cosign.pub ]]; then
      echo "cosign.pub yok" >&2
      exit 1
    fi
    cosign verify --key cosign.pub "$IMAJ"
    ```


!!! warning "Sık yapılan hata"

- Pickle dosyasını paylaşılan kovada duruyor diye eğitim işine vermek. Yükleme sırasında kod çalışabilir.
- İmaj etiketini kalıcı kimlik sanıp özeti kaydetmemek. Yayın referansı, kayıt defterinin sha256 özetidir.

!!! tip "Bulutta yapmak"

Yönetilen kayıt defteri imzayı ve malzeme listesini aynı artefakta bağlayabilir. Bağlantının adı buluttan buluta değişir. Siz özet, imzalayan kimlik ve tarama kaydının yayın notunda durduğunu kontrol edin. Uzun ömürlü kayıt anahtarını imaj katmanına koymayın. Doğrulama anahtarının yolu koşum sırrında durur. Bayrakları Sigstore belgesinden okuyun.

## Kontrol

- [ ] Pickle uzantısının açılmayacağını ve safetensors kapısını yazdım.
- [ ] Malzeme listesinde ad ve sürüm boşsa kaydın reddedildiğini gördüm.
- [ ] cosign verify için imaj ve açık anahtar olmadan komutun durduğunu not ettim.

## Daha fazlası

- [SLSA belirtimi](https://slsa.dev/spec/latest/)
- [Cosign imza belgesi](https://docs.sigstore.dev/cosign/signing/overview/)
- [Cosign doğrulama](https://docs.sigstore.dev/cosign/verifying/verify/)
- [Cosign genel bakış](https://docs.sigstore.dev/cosign/overview/)
- [Tehdit modeli](tehdit-modeli.md)
- [Kimlik ve erişim](kimlik.md)
