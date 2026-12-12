---
title: "Modül 14.8 — Risk çerçeveleri"
description: "NIST yapay zeka risk çerçevesi ile ISO/IEC 42001 yönetim sistemi kavramlarını kanıt düzenine bağlar."
tags: [nist, iso-42001, risk]
level: ileri
duration: 25 dk
---

# Modül 14.8 — Risk çerçeveleri

!!! abstract "Bu bölümde"

- NIST çerçevesinin dört işlevini kanıt satırına indirirsiniz.
- ISO/IEC 42001 yönetim sistemi kavramını aynı dosyada okursunuz.
- Sertifika kodu ve baskı tarihi uydurmadan resmi sayfaya bakarsınız.

## Neden

Denetim, yapay zeka risk kaydını istedi. Ekip, son çeyreğin doğruluk tablosunu gönderdi. Denetçi tabloyu okudu ve yönetişim, haritalama, ölçme ve yönetme kanıtını sordu. Tabloda sahip, etki ve önlem yoktu. Toplantı, metrik ile çerçevenin aynı belge olmadığını görünce dağıldı. Çerçeve, skorun yanındaki dosyadır.

NIST AI RMF, ABD Ulusal Standartlar ve Teknoloji Enstitüsü'nün yapay zeka risk yönetim çerçevesidir. Dört işlev resmi sitede Govern, Map, Measure ve Manage adlarıyla durur. Türkçe karşılıkları yönetişim, haritalama, ölçme ve yönetmedir. ISO/IEC 42001, yapay zeka yönetim sistemi standardıdır. Bu sayfa hukuki tavsiye değildir. Baskı, ek belge ve sertifika durumu resmi sayfadadır. Bu ders tarih ve sertifika kodu yazmaz.

## Kavram

Yönetişim, politikanın, sahibin ve gözden geçirme düzeninin yazılı olmasıdır. Haritalama, sistemin bağlamını, etkilenen kişileri ve amaçlanan kullanımı kaydeder. Ölçme, seçilen metriklerin ve testlerin kanıtını tutar. Yönetme, önlemin, eşiğin ve geri almanın sahibini yazar. Dört işlevden biri boşsa kayıt eksik döner. Doğruluk tablosu ölçmenin bir parçası olabilir. Tablo, diğer üç işlevin kanıtı olarak durmaz.

ISO/IEC 42001, kuruluşun yapay zeka politikasını, risk işini, etki değerlendirmesini ve sürekli iyileştirmeyi yönetim sistemi düzeninde ister. Sistem, planlanan işin, yapılan işin ve gözden geçirmenin aynı dosyada izlenmesidir. Sertifika bir akreditasyon kaydıdır. Kayıt numarası bu sayfada üretilmez. Kuruluş, numarayı belgeyi veren kuruluşun kaydından ve ISO sayfasından okur. Standartın güncel baskısı da o sayfadadır.

İki çerçeve aynı uyum dosyasında yan yana durur. NIST satırı dört işlevin kanıt yolunu tutar. ISO satırı politikanın, etki notunun ve gözden geçirme tutanağının yolunu tutar. Yollar boşsa yayın durur. Çerçeve adı, dosyada nist-ai-rmf ve iso-42001 olarak yazılır. Başka bir ad betikte reddedilir. Bu adlandırma dersin dosya düzenidir. Sertifika durumu resmi kayıttan okunur.

Denetim klasörü her işlev için bir kanıt ister. Kanıt, bağlantı veya belge adıdır. Bağlantı açılmadan klasör kapanmaz. Klasörün sahibi risk ekibidir. Model sahibi ölçme satırını doldurur. Platform sahibi imza ve kimlik satırını doldurur.

Bu sayfa hukuki tavsiye değildir. Yükümlülük, istisna, yürürlük aşaması ve sertifika durumu resmi metindedir. Bu ders tarih ve belge kodu yazmaz. Güncel metin için aşağıdaki resmi kaynağa bakın.

```mermaid
flowchart LR
  A["Bağlam"] --> B["Haritalama"]
  B --> C["Ölçme"]
  C --> D["Yönetme"]
  E["Yönetişim"] --> B
  D --> F["Kanıt"]
  E --> F
```

Nasıl okunur? Yönetişim haritalamayı besler. Haritalama ölçmeye, ölçme yönetmeye gider ve kanıt kutusu dört işlevin belge yolunu tutar.

![Yayın öncesi uyum dosyası](../assets/svg/s14-4-uyumluluk.svg)

*Şekil. Risk sınıfı ve DPIA notu, çerçeve kanıtının dosyadaki yeridir.*

## Uygulama

Yerel betik dört işlevden eksik olanları listeler ve çerçeve adını nist-ai-rmf ile iso-42001 dışında reddeder. Kubernetes örneği kanıt yollarını ConfigMap olarak tutar. Bulut örneği sertifika kodu alanı taşımaz. Betik numara üretmez.

=== "Yerel"

    ```python
    ISLEV = ("yonetisim", "harita", "olcum", "mudahale")


    def bosluk(dolu: set[str]) -> list[str]:
        return [ad for ad in ISLEV if ad not in dolu]


    def cerceve_kaydi(ad: str, kanit: str) -> dict:
        if ad not in {"nist-ai-rmf", "iso-42001"}:
            raise ValueError("cerceve kimligi tanimli degil")
        if len(kanit.strip()) < 8:
            raise ValueError("kanit yolu yazilmali")
        return {"cerceve": ad, "kanit": kanit.strip()}


    if __name__ == "__main__":
        assert bosluk({"olcum"}) == ["yonetisim", "harita", "mudahale"]
        kayit = cerceve_kaydi("iso-42001", "politika.md")
        assert kayit["cerceve"] == "iso-42001"
        try:
            cerceve_kaydi("sertifika-99", "yok")
            raise SystemExit("uydurma kod gecmemeli")
        except ValueError:
            pass
        print("tamam")
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: skor-risk-cerceve
      namespace: ml-skor
    data:
      yonetisim: politika-yolu
      harita: baglam-yolu
      olcum: metrik-yolu
      mudahale: onlem-yolu
      iso: yonetim-sistemi-yolu
    ```

=== "Bulut"

    ```yaml
    frameworks:
      - nist-ai-rmf
      - iso-42001
    certificate_code: ""
    edition_date_in_repo: false
    owner: risk
    ```


!!! warning "Sık yapılan hata"

- Doğruluk tablosunu risk kaydı diye göndermek. Tablo, ölçmenin bir parçasıdır. Diğer işlevlerin kanıtı ayrıca durur.
- Sertifika numarası uydurup dosyaya yazmak. Numara, veren kuruluşun kaydından okunur.

!!! tip "Bulutta yapmak"

Yönetilen uyum kasası politika ve tutanak dosyalarını sürümler. Sürüm tarihi kasanın kaydıdır. Siz dört işlevin ve yönetim sisteminin dosya yolunu aynı notta tutun. NIST ve ISO sayfalarını okumadan baskı yılı yazmayın. Sertifika kodu alanını boş bırakın, dolunca kayıttan kopyalayın.

## Kontrol

- [ ] Dört işlevin Türkçe karşılığını ve boşluk listesini gördüm.
- [ ] ISO/IEC 42001 için sertifika kodu üretmediğimi not ettim.
- [ ] Bu sayfanın hukuki tavsiye olmadığını ve resmi sayfaya bakılacağını yazdım.

## Daha fazlası

- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
- [ISO/IEC 42001](https://www.iso.org/standard/81230.html)
- [EU AI Act](eu-ai-act.md)
- [Denetim izi](denetim.md)
