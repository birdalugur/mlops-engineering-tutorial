---
title: "Modül 14 — Lab"
description: "İmza politikasını, tarama komutunu, cosign doğrulamasını ve risk çalışma kağıdını depo kökünden yürütür."
tags: [lab, kyverno, cosign]
level: ileri
duration: 40 dk
---

# Modül 14 — Lab

!!! abstract "Bu bölümde"

- Politika dosyasını küme kurmadan doğrularsınız.
- Trivy, pip-audit ve cosign komutlarının yerini görürsünüz.
- İmzasız podun ret mesajını ve çalışma kağıdının aday bayrağını okursunuz.

## Neden

Geçen yayın, imza işareti taşımayan imajı kümeye aldı. Politika dosyası depodaydı, kümeye uygulanmamıştı. Dosya Enforce diyordu. Küme dosyayı görmemişti. Bu laboratuvar, dosyanın içeriğini önce doğrular, sonra komutu çalıştırır, sonra gözlemi yazar. Dosya doğrulaması depo kökünde biter. Küme varsa ret mesajı da görülür. Küme yoksa ret maddesi açık kalır.

Trivy, imaj ve dosya sistemi zafiyet tarayıcısıdır. pip-audit, Python bağımlılıklarını yayımlanmış açık kayıtlarıyla karşılaştırır. İkisi de yama uygulamaz. Bulgu listesi o günkü veri tabanına göre değişir. Bu sayfa bulgu numarası yazmaz. cosign verify, imza ile özeti karşılaştırır. EU AI Act çalışma kağıdı aday bayrağı üretir. Bu sayfa hukuki tavsiye değildir. Aşama tarihi yazılmaz.

## Kavram

Doğrulama, depo kökünde labs/14-guvenlik/require-signature.yaml dosyasının durmasını ister. Dosyada politika adı require-signed-images, eylem Enforce ve işaret mlops.dev/signed true olarak aranır. Üç parça duruyorsa betik politika okundu der. Komut bundan sonra gelir. pip-audit argümansız çalışınca bulunduğu ortamı okur. trivy fs nokta, depo ağacını okur. cosign verify, IMAJ değişkeni ve cosign.pub dosyası durunca çalışır. Araç yoksa o adım ertelenir ve not düşülür.

Gözlem üç parçadır. Betik, politika adını ve Enforce eylemini basar. Çalışma kağıdı kişiye etki varsa yüksek risk adayı yazar ve tarih alanı taşımaz. Kümede Kyverno ve politika Enforce ise işaretsiz pod kabul edilmez. Mesaj, imajın cosign imzası olmadan kabul edilmediğini söyler. İşaretli pod, boru hattı cosign verify geçtikten sonra denenir. Kyverno kurulu değilse politika türü bilinmez. Bu durumda dosya doğrulaması geçerli kalır, ret gözlemi ertelenir.

Çalışma kağıdı kredi ön eleme gibi bir kullanım cümlesi alır. Bayrak, resmi metne bakma işaretidir. CELEX 32024R1689 kaydı laboratuvar notuna elle yazılır. Bu sayfa o kaydın yürürlük takvimini üretmez. Tarama komutunun çıkış kodu bulguya göre değişir. Bulgu listesi okunur. Yoksayma, gerekçesi yazılarak yapılır.

Komutlar depo kökünden çalışır. labs/14-guvenlik altındaki yaml, Kyverno öğretim politikasıdır. İşaret, kriptografik doğrulamanın kendisi olarak arşivlenmez. İşaret, verify komutu geçtikten sonra yazılır. Üretim şeması kurulu Kyverno belgesinden alınır.

Bu sayfa hukuki tavsiye değildir. Yükümlülük, istisna, yürürlük aşaması ve sertifika durumu resmi metindedir. Bu ders tarih ve belge kodu yazmaz. Güncel metin için aşağıdaki resmi kaynağa bakın.

```mermaid
flowchart LR
  A["Dosya doğrulama"] --> B["Tarama komutu"]
  B --> C["Cosign doğrulama"]
  C --> D["Kyverno ret"]
  D --> E["Çalışma kağıdı"]
```

Nasıl okunur? Akış doğrulamayla başlar, tarama ve cosign doğrulamasından geçer. Kyverno retinden sonra çalışma kağıdı resmi metne soru bırakır.

![Yayın öncesi uyum dosyası ve laboratuvar kapısı](../assets/svg/s14-4-uyumluluk.svg)

*Şekil. Laboratuvar, imzasız imajı politikayla reddeder ve uyum dosyasının alanlarını doldurur.*

## Uygulama

Doğrulama. Depo kökünde labs/14-guvenlik/require-signature.yaml durur. İçinde require-signed-images ve Enforce aranır. pip-audit, trivy ve cosign komutları PATH üzerinde aranır. Eksik araç o adımı erteler. Bulut hesabı gerekmez.

Komut. Yerel sekme dosyayı okur ve çalışma kağıdını basar. Kubernetes sekmesi politikayı, işaretsiz podu ve işaretli podu gösterir. Bulut sekmesi tarama ve cosign verify komutlarını çalıştırır. Küme varsa kubectl apply -f labs/14-guvenlik/require-signature.yaml politika nesnesini kurar.

Gözlem. Betik politika okundu der ve yüksek risk adayı basar. Tarih alanı yoktur. Kümede işaretsiz pod, politikanın ret mesajıyla döner. İşaretli pod, verify geçtikten sonra denenir. Tarama raporu araç sürümüne ve o günkü kayda göre değişir. Bu sayfa bulgu numarası ve yürürlük tarihi yazmaz.

=== "Yerel"

    ```python
    from pathlib import Path

    POLITIKA = Path("labs/14-guvenlik/require-signature.yaml")


    def dogrula(yol: Path) -> dict:
        metin = yol.read_text(encoding="utf-8")
        gerek = [
            "require-signed-images",
            "validationFailureAction: Enforce",
            'mlops.dev/signed: "true"',
        ]
        eksik = [parca for parca in gerek if parca not in metin]
        if eksik:
            raise SystemExit("eksik: " + ",".join(eksik))
        return {"politika": "require-signed-images", "eylem": "Enforce"}


    def risk_kagidi(kullanim: str, kisiye_etki: bool) -> dict:
        if not kullanim.strip():
            raise ValueError("kullanim amaci zorunlu")
        return {
            "kullanim": kullanim.strip(),
            "gozden_gecirme": "yuksek_risk_adayi" if kisiye_etki else "diger_sinif_sorusu",
            "belge": "resmi metin",
        }


    if __name__ == "__main__":
        sonuc = dogrula(POLITIKA)
        assert sonuc["eylem"] == "Enforce"
        kagit = risk_kagidi("kredi on eleme", True)
        assert kagit["gozden_gecirme"] == "yuksek_risk_adayi"
        assert "tarih" not in kagit
        print(sonuc["politika"])
        print(kagit["belge"])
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
    ---
    apiVersion: v1
    kind: Pod
    metadata:
      name: imzasiz-deneme
      namespace: ml-skor
    spec:
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
        - name: skor
          image: registry.example.com/skor:denetim
          securityContext:
            allowPrivilegeEscalation: false
            runAsNonRoot: true
            capabilities:
              drop: ["ALL"]
    ---
    apiVersion: v1
    kind: Pod
    metadata:
      name: imzali-deneme
      namespace: ml-skor
      annotations:
        mlops.dev/signed: "true"
    spec:
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
        seccompProfile:
          type: RuntimeDefault
      containers:
        - name: skor
          image: registry.example.com/skor:denetim
          securityContext:
            allowPrivilegeEscalation: false
            runAsNonRoot: true
            capabilities:
              drop: ["ALL"]
    ```

=== "Bulut"

    ```bash
    #!/usr/bin/env bash
    set -euo pipefail
    test -f labs/14-guvenlik/require-signature.yaml
    if command -v pip-audit >/dev/null; then
      pip-audit
    else
      echo "pip-audit yok, adim ertelendi"
    fi
    if command -v trivy >/dev/null; then
      trivy fs .
    else
      echo "trivy yok, adim ertelendi"
    fi
    if command -v cosign >/dev/null && [[ -n "${IMAJ:-}" && -f cosign.pub ]]; then
      cosign verify --key cosign.pub "$IMAJ"
    else
      echo "cosign dogrulama icin komut, IMAJ ve cosign.pub gerekir"
    fi
    ```


!!! warning "Sık yapılan hata"

- Politikayı dosyada bırakıp kümeye uygulamadan imzasız imajı kabul etmek. Ret, Enforce eylemi kümede durunca görülür.
- Çalışma kağıdındaki aday bayrağına yürürlük tarihi eklemek. Tarih, resmi metinden okunur.

!!! tip "Bulutta yapmak"

Yönetilen kayıt defterinde cosign verify aynı açık anahtar ve aynı özetle çalışır. Küme yönetilen olsa da ret gözlemi Kyverno politikasının Enforce olmasını ister. Tarama hizmeti bulutta duruyorsa bulgu numarasını bu sayfaya yazmayın. Raporu koşum notuna koyun. Bulut hesabı laboratuvarın dosya doğrulaması için gerekmez.

## Kontrol

- [ ] Politika dosyasını depo kökünden okuyup Enforce alanını gördüm.
- [ ] İşaretsiz podun ret mesajını veya küme yoksa ertelemeyi not ettim.
- [ ] Çalışma kağıdında tarih alanı olmadığını ve resmi metne bakılacağını yazdım.

## Daha fazlası

- [Trivy belgeleri](https://trivy.dev/)
- [pip-audit](https://github.com/pypa/pip-audit)
- [Cosign doğrulama](https://docs.sigstore.dev/cosign/verifying/verify/)
- [Kyverno belgeleri](https://kyverno.io/docs/)
- [EU AI Act EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/14-guvenlik)
- [Kontrol listesi](kontrol-listesi.md)
