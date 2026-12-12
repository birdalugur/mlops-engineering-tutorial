---
title: "Modül 14.6 — EU AI Act"
description: "Risk sınıflarını, yüksek risk gerekliliklerini ve genel amaçlı model yükümlülüklerini resmi metne bağlar."
tags: [eu-ai-act, risk, gpai]
level: ileri
duration: 25 dk
---

# Modül 14.6 — EU AI Act

!!! abstract "Bu bölümde"

- Risk sınıflarını bir okuma haritası olarak görürsünüz.
- Yüksek risk gerekliliklerini ve genel amaçlı model başlıklarını kavram olarak yazarsınız.
- Belgelendirme ile kaydı resmi metne bırakır, aşama tarihi yazmazsınız.

## Neden

Kredi ön eleme modeli, slaytta asgari risk diye duruyordu. Bir kurumsal müşteri kayıt dosyasını ve insan gözetiminin sahibini istedi. Slaytta ikisi de yoktu. Ekip, modelin iç metriğini gönderdi. Müşteri sınıflandırma cümlesinin hangi metne dayandığını sordu. Toplantı, dosya boş olduğu için dağıldı. Slayt etiketi, tüzük metninin okunduğu anlamına gelmiyordu.

EU AI Act, Avrupa Birliği yapay zeka tüzüğüdür. Resmi kimliği CELEX 32024R1689 kaydındadır. Bu sayfa hukuki tavsiye değildir. Yürürlük ve uygulama takvimi resmi metinde ve o metnin güncel konsolide halinde durur. Bu sayfa aşama tarihi yazmaz. Sınıf, gereklilik ve kayıt başlıkları kavram haritasıdır. Bağlayıcı liste güncel resmi metindedir.

## Kavram

Okuma haritası dört kata ayrılır. Kabul edilemez kat, yasak uygulamaları işaret eder. Yüksek risk katı, kişinin haklarını veya güvenliğini etkileyen kritik karar sistemlerini işaret eder. Sınırlı risk katı, şeffaflık yükümlülüğünü işaret eder. Asgari risk katı, gönüllü iyi pratiği işaret eder. Harita, şeklin dilidir. Bir kullanımın hangi kata girdiği tüzük metninden okunur. Çalışma kağıdı aday bayrağı üretir. Bayrak, resmi metne bakma işaretidir.

Yüksek risk kavram haritasında risk yönetimi, veri yönetimi, teknik belge, kayıt tutma, dağıtıcıya bilgi, insan gözetimi, doğruluk, dayanıklılık, siber güvenlik, kalite sistemi, uygunluk değerlendirmesi ve kayıt vardır. GPAI, genel amaçlı yapay zeka modelidir. Kavram düzeyinde teknik belge, sonraki sağlayıcıya bilgi, telif politikası ve eğitim içeriğinin özeti konuşulur. Sistemik risk grubundaki ek değerlendirme ve olay bildirimleri metnin kendi tanımına bağlıdır. Listeyi bu sayfa dondurmaz.

Belgelendirme, teknik dosyanın ve uygunluk kaydının bir arada durmasıdır. Kayıt, tüzüğün gösterdiği yere yazılır. Günlük, kararın hangi model sürümüyle üretildiğini tutar. İnsan gözetiminin adı dosyada boş bırakılmaz. Çalışma kağıdındaki kullanım cümlesi, kişiye etki ve biyometrik bayrakları resmi metni açmak için soru üretir. Kağıt tarih alanı taşımaz. Kağıdı dolduran kişi, okuduğu resmi sürümü dosyanın kenarına kendi eliyle not eder.

Yayın toplantısı slayt etiketini kabul etmez. Toplantı, çalışma kağıdını, gözetmenin adını ve resmi metnin bağlantısını ister. Bağlantı EUR-Lex kaydıdır. Konsolide sürüm değişebilir. Ekip, indirdiği metnin kimliğini dosyaya yazar. Bu ders o kimliğin tarihini üretmez.

Bu sayfa hukuki tavsiye değildir. Yükümlülük, istisna, yürürlük aşaması ve sertifika durumu resmi metindedir. Bu ders tarih ve belge kodu yazmaz. Güncel metin için aşağıdaki resmi kaynağa bakın.

```mermaid
flowchart TD
  A["Kullanım amacı"] --> B["Yasak uygulama sorusu"]
  B --> C["Yüksek risk sorusu"]
  C --> D["Şeffaflık sorusu"]
  D --> E["Çalışma kağıdı"]
  E --> F["Resmi metin"]
```

Nasıl okunur? Akış, kullanım amacından üç soruya ve çalışma kağıdına iner. Son kutu, sınıfın resmi metinden okunduğu yerdir.

![EU AI Act risk sınıfları](../assets/svg/s14-2-eu-ai-act.svg)

*Şekil. Dört kat bir okuma haritasıdır. Hukuki tavsiye değildir. Bağlayıcı sınıf resmi metindedir.*

## Uygulama

Yerel betik kullanım cümlesi boşsa durur. Kişiye etki veya biyometrik bayrak varsa gözden geçirme alanına yüksek risk adayı yazar. Alan, resmi metne bakma işaretidir. Kubernetes örneği gözetmen ve risk notunu etikete taşır. Bulut örneği kayıt dosyasının yolunu tutar. Betik tarih üretmez.

=== "Yerel"

    ```python
    def calisma_kagidi(kullanim: str, kisiye_etki: bool, biyometrik: bool) -> dict:
        if not kullanim.strip():
            raise ValueError("kullanim amaci zorunlu")
        aday = bool(kisiye_etki or biyometrik)
        return {
            "kullanim": kullanim.strip(),
            "gozden_gecirme": "yuksek_risk_adayi" if aday else "diger_sinif_sorusu",
            "belge": "resmi metin",
        }


    if __name__ == "__main__":
        kagit = calisma_kagidi("kredi on eleme", True, False)
        assert kagit["gozden_gecirme"] == "yuksek_risk_adayi"
        assert "tarih" not in kagit
        try:
            calisma_kagidi("  ", False, False)
            raise SystemExit("bos amac gecmemeli")
        except ValueError:
            pass
        print(kagit["belge"])
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: skor-uyum
      namespace: ml-skor
    data:
      kullanim: kredi-on-eleme
      gozetmen: risk-ekibi
      risk_notu: resmi-metne-bak
      belge: CELEX-32024R1689
    ```

=== "Bulut"

    ```yaml
    record_store: uyum-dosyasi
    human_oversight: risk-ekibi
    registration_note: resmi-metin
    date_in_repo: false
    ```


!!! warning "Sık yapılan hata"

- Slayta asgari risk yazıp tüzük metnini açmamak. Etiket, okuma kaydı taşımaz.
- Çalışma kağıdındaki aday bayrağını hukuki sınıf ilanı sanmak. Bayrak, resmi metne bakma işaretidir.

!!! tip "Bulutta yapmak"

Yönetilen belge ambarı dosyayı sürümler. Sürümün tarihi ambarın kendi kaydıdır, bu sayfa onu yazmaz. Dosyada gözetmen, kullanım cümlesi ve açılan resmi metnin kimliği durur. Kimlik, EUR-Lex kaydından kopyalanır. Konsolide metin değişince dosyaya yeni okuma notu eklenir.

## Kontrol

- [ ] Dört katı okuma haritası olarak yazdım.
- [ ] Aşama tarihi uydurmadığımı ve resmi metne baktığımı not ettim.
- [ ] Çalışma kağıdının aday bayrağı ürettiğini, sınıf ilan etmediğini gördüm.

## Daha fazlası

- [EU AI Act EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)
- [EU AI Act ELI](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng)
- [Veri gizliliği](gizlilik.md)
- [Risk çerçeveleri](risk-yonetimi.md)
