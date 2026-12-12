---
title: "Modül 17.10 — LLM CI/CD"
description: "Prompt ve retriever değişikliklerini eval kapısından geçirmeden birleştirmemek."
tags: [llmops, cicd, eval]
level: ileri
duration: 30 dk
---

# Modül 17.10 — LLM CI/CD

!!! abstract "Bu bölümde"

    - Prompt farkını CI işinin tetikleyicisi yaparsınız.
    - Eşik altı skorda birleşmeyi durdurursunuz.
    - Raporu commit ile aynı kayıtta saklarsınız.

## Neden

Birleştirme isteği yalnızca şablonun iki satırını değiştiriyordu. İnceleme metni 'üslup' diyordu. Üretimde iade başlığının faithfulness değeri eşiğin altına indi. Kapı olmadığı için değişiklik ana dala girdi. Geri alma, takma adı elle çevirmek oldu ve aradaki bir saatlik trafik hatalı cümle taşıdı.

Retriever tarafında da aynı boşluk vardı. Parça boyu değişince CI yalnızca birim testi çalıştırdı. Birim testi işlevin liste döndürdüğünü gördü, doğru parçanın gelip gelmediğini görmedi. LLM CI/CD, sürekli entegrasyonun eval raporunu çıkış koduna bağlamasıdır. CT, sürekli eğitim, bu modülde çoğu zaman indeksin yeniden kurulmasıdır. Model ağırlığı her prompt değişiminde eğitilmez.

## Kavram

Tetikleyici, prompt dosyası, parçalama ayarı, gömme modeli veya eval kümesidir. Sıradan bir belge düzeltmesi de indeks işini tetikler. İş üç adım koşar: altın kümeyi çalıştır, profili eşikle karşılaştır, raporu artefakt olarak sakla. Çıkış kodu sıfır değilse birleştirme durur. İnceleyen, farkın yanında raporu görür. Rapor yoksa inceleme tamamlanmış sayılmaz.

Eşikler başlık bazında yazılır. İade başlığı, üslup başlığından daha sıkı olabilir. Ortalama yeşil, iade kırmızıysa birleştirme yine durur. Regresyon biletleri ayrı bir iş olarak koşar ve gerileme sıfır tolerans taşır. Flaky bir yargıç, kapıyı gürültülü yapar. Aynı commit iki kez koşunca skor bandın dışına çıkıyorsa rubrik veya sıcaklık sabitlenir. Yargıç sıcaklığı düşük tutulur.

GitOps, istenen durumu Git'te tutup ortama otomatik uygulamaktır. Prompt takma adı da istenen durumun parçası olabilir. Ana dala gelen sürüm, staging takma adını günceller. Üretim takma adı, staging raporu eşik üstündeyken ayrı bir iş ile çevrilir. Böylece şablon değişikliği ile üretim yayını aynı anda olmak zorunda kalmaz. Geri alma, önceki takma ada dönen küçük bir iştir.

İnsan onayı kaybolmaz. Kapı, sayının altını çizmek içindir. Ürün sahibi riskli başlıkta sayıyı geçse bile yayını bekletebilir. Bekletme gerekçesi kayıtta durur. MLflow 3.18.1 raporu commit hash'i ile etiketlenebilir. Ayrıntı sürüm tablosundadır. İz ve maliyet panosu, yayınlanan sürümün etiketini taşır ki üretim ile CI aynı kimliği konuşsun.

```mermaid
gitGraph
  commit id: "kume"
  branch prompt
  checkout prompt
  commit id: "sablon"
  checkout main
  merge prompt id: "eval"
  commit id: "takma-ad"
```

Nasıl okunur? Şablon ayrı dalda durur. Ana dala birleşme, eval commit'i ile olur. Takma ad commit'i, ancak bu birleşmeden sonra üretim işaretini çevirir.

![Eval profili radar grafiği](../assets/svg/s17-3-eval-radar.svg)

*Şekil. CI kapısı radarın tek eksenine bakmaz. Profil birlikte okunur.*

## Uygulama

İş, rapor eşiğini kabuk çıkışına çevirir. Repo kökünden koşar.

```bash
python3 - <<'PY'
import json, sys
rapor = {"faithfulness": 0.91, "context_recall": 0.84, "iade": 0.88}
esik = {"faithfulness": 0.80, "context_recall": 0.80, "iade": 0.85}
for ad, skor in rapor.items():
    if skor < esik[ad]:
        print(f"kapali {ad}={skor}")
        sys.exit(1)
print("acik")
PY
```

Gerçek işte rapor dosyası eval koşusunun artefaktıdır. Örnek sayılar kapının nasıl kapandığını göstermek içindir. Birleştirme koruması, bu komutun sıfırdan farklı çıkışında isteği durdurur. MLflow kaydı aynı commit hash'ini etiket olarak alır.

!!! warning "Sık yapılan hata"

    Yalnızca Python birim testini LLM değişikliğinin kapısı sanmak. Liste dönmesi, doğru parçanın geldiğini göstermez.

    Eşiği bir kez kırmızı diye işin içinden çıkarmak. Kapatılan kapı, bir sonraki hatalı şablonu da içeri alır.

!!! tip "Bulutta yapmak"

    Yönetilen bir CI sağlayıcısı işi ve birleştirme korumasını barındırır. Hangi dosyanın eval tetiklediği ve hangi başlığın daha sıkı eşik taşıdığı sizin iş tanımınızdadır.

## Kontrol

- [ ] Prompt dosyası değişince eval işi kuyruğa giriyor.
- [ ] İade başlığı eşik altındayken birleştirme duruyor.
- [ ] Rapor artefaktı commit hash'i ile bulunabiliyor.

## Daha fazlası

MLflow 3.18.1 pinleri [sürüm tablosundadır](../ek/surum-tablosu.md). Kapının çalıştırıldığı laboratuvar ağacı aşağıdaki bağlantıdadır.

- [MLflow GenAI](https://mlflow.org/docs/latest/genai/)
- [RAG laboratuvarı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/17-rag)
