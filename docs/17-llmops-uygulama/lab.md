---
title: "Modül 17 — Lab"
description: "RAG servisinde eval kapısını ve iz kaydını repo kökünden doğrulamak."
tags: [llmops, lab, rag]
level: ileri
duration: 90 dk
---

# Modül 17 — Lab

!!! abstract "Bu bölümde"

    - Doğrulanacak davranışı komuttan önce yazarsınız.
    - Eval kapısını eşik altında kırmızı görürsünüz.
    - İz kaydında prompt ve indeks damgasını birlikte görürsünüz.

## Neden

Sayfaları okumak, kapının gerçekten birleşmeyi durdurduğunu göstermez. Laboratuvar, küçük bir RAG hattında bu duruşu elle koşturur. Bulut hesabı gerekmez. Yerel bir Python süreci ve örnek bir rapor yeter. Amaç, faithfulness düşünce çıkış kodunun değiştiğini ve iz satırının sürüm taşıdığını görmektir.

Kaynak ağaç GitHub üzerindedir: labs/17-rag. Site içi göreli lab bağlantısı kullanılmaz. Komutlar, depoyu klonladıktan sonra repo kökünden çalışır. Ağaç henüz yerel kopyada yoksa önce o yolu getirirsiniz. Aşağıdaki gömülü komut, ağaçtan bağımsız olarak kapının sözleşmesini gösterir.

## Kavram

Doğrulama üç gözlemdir. Birincisi, eşik üstü rapor sıfır çıkar. İkincisi, faithfulness veya context recall eşik altındayken çıkış sıfırdan farklıdır ve standart çıktıda hangi eksenin kapandığı yazılır. Üçüncüsü, örnek bir istek kaydı prompt özeti ile indeks damgasını aynı sözlükte taşır. Bu üçü yoksa laboratuvar tamamlanmış sayılmaz.

Örnek veri sentetiktir. Gerçek müşteri cümlesi bu laboratuvara konmaz. Parça metni kısa bir politika cümlesidir. Gömme, laboratuvarın küçük modunda hash tabanlı bir yer tutucu vektör olabilir. Üretim gömmesi Modül 18 ve capstone hattında ayrıdır. Laboratuvar, vektör motorunun markasını değil kapının davranışını kanıtlar.

İz, dosyaya yazılan bir JSON satırıdır. Toplayıcı koşmuyorsa dosya yeterlidir. Satırda maskeli bir alan işareti bulunur. Ham e-posta yoksa gözlem doğrudur. Maliyet alanları sıfırdan büyük örnek sayılardır. Sayıların büyüklüğü bu laboratuvarın konusu değildir. Alanların varlığı konudur.

Beklenen başarısızlık da senaryonun parçasıdır. Bilerek düşük bir faithfulness yazıp komutun kırmızı yandığını görürsünüz. Sonra sayıyı eşiğin üstüne çekip yeşili görürsünüz. İki sonucu not etmek, kapının sürekli yeşil kalmadığını kanıtlar. Not, capstone rubriğindeki otomasyon eksenine malzeme olur.

```mermaid
flowchart LR
  A["Ornek rapor"] --> B["Eval kapisi"]
  B --> C{"Esik"}
  C -->|"ust"| D["Cikis 0"]
  C -->|"alt"| E["Cikis 1"]
  D --> F["Iz satiri"]
```

Nasıl okunur? Örnek rapor eval kapısına girer. Eşik üstü sıfır, eşik altı bir çıkış kodu üretir. Yeşil çıkıştan sonra iz satırı yazılır.

![RAG hattı laboratuvarın konusudur](../assets/svg/s17-1-rag.svg)

*Şekil. Laboratuvar, bu hattın eval kapısını ve damgasını doğrular.*

## Uygulama

Önce neyin doğrulanacağı: eşik altı rapor birleşmeyi durduran çıkış kodu üretir, eşik üstü rapor iz satırıyla birlikte sıfır döner.

Komut repo kökünden çalışır. Gömülü örnek, ağaçtaki sözleşmenin aynısıdır.

```bash
python3 - <<'PY'
import json, sys
rapor = {"faithfulness": 0.62, "context_recall": 0.90}
esik = 0.80
for ad in ("faithfulness", "context_recall"):
    if rapor[ad] < esik:
        print(f"kapali {ad}={rapor[ad]:.2f}")
        sys.exit(1)
print("acik")
print(json.dumps({"prompt_surum": "3", "indeks": "kb-ornek", "maskeli": True}))
PY
```

Beklenen gözlem: süreç `kapali faithfulness=0.62` yazar ve çıkış kodu sıfırdan farklıdır. Rapordaki faithfulness değerini 0.91 yapıp yeniden koşunca `acik` satırı ve JSON iz satırı görünür. `maskeli` true olur. Ardından laboratuvar ağacındaki tam servis aynı sözleşmeyle koşturulur.

Kaynak: [labs/17-rag](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/17-rag). Bulut şart değildir.

!!! warning "Sık yapılan hata"

    Yalnızca eşik üstü raporu koşturup kapının kırmızı yanabildiğini hiç görmemek. Sürekli yeşil komut, eşiğin bağlı olduğunu kanıtlamaz.

    Gerçek müşteri biletini laboratuvar günlüğüne yapıştırmak. Sentetik parça bu doğrulama için yeterlidir.

!!! tip "Bulutta yapmak"

    İsterseniz aynı komutu yönetilen bir CI işinde de koşarsınız. Yerel çıkış kodu, bulut hesabı olmadan laboratuvarın kanıtıdır.

## Kontrol

- [ ] Eşik altı raporda çıkış kodu sıfırdan farklı.
- [ ] Eşik üstü raporda iz satırı prompt sürümü ve indeks damgası taşıyor.
- [ ] GitHub ağacındaki labs/17-rag yolu notlarda duruyor.

## Daha fazlası

Tam ağaç ve sonraki modülün sunum laboratuvarı resmi depodadır.

- [labs/17-rag](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/17-rag)
- [MLflow GenAI](https://mlflow.org/docs/latest/genai/)
