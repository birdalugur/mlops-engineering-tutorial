---
title: "Modül 06.6 — Lineage"
description: "Git commit, veri sürümü ve özellik sürümünü aynı çalıştırma kaydında birleştirir."
tags: [lineage, dvc, mlflow]
level: orta
duration: "25 dk"
---

# Modül 06.6 — Lineage

!!! abstract "Bu bölümde"

    - Skorun hangi üç kimlik olmadan denetimsiz kaldığını görürsünüz.
    - Kod, veri ve özellik sürümünü parametre olarak yazan bir kapı kurarsınız.
    - Kayıtlı modelden bu üç kimliğe geri yürürsünüz.

## Neden

Model dosyası bulunur, F1 de yazar. Denetçi veri dosyasını sorar. Depoda `son.parquet` vardır ve özeti başkadır. Özellik penceresi de o hafta değişmiştir. Kod commit'i etikette yoktur. Üç kimlikten hiçbiri çalıştırmaya yazılmamıştır. Dosya, bir skorun hatırasıdır, kökeni değildir.

Lineage, üç kimliği aynı çalıştırma kimliğine bağlar. Kod için Git commit, veri için DVC veya tablo anlık görüntüsü, özellik için Feature Store sürümü. MLflow 3.18.1 kaydı bu üçünü parametre olarak taşır. Pin [sürüm tablosundadır](../ek/surum-tablosu.md). Model adayı, üçü dolu olmayan çalıştırmadan çıkmaz.

## Kavram

Köken bir grafiktir. Düğümler veri sürümü, özellik sürümü, çalıştırma ve model kimliğidir. Oklar 'üretildi' ilişkisidir. Grafik, araçların ekranında ayrı ayrı durabilir. Dürüst olan, üç kimliğin aynı dizeyle yazılmasıdır. Ekran yoksa bile parametreler sorguyu cevaplar.

Commit, çalışma ağacının temiz halidir. Kirli ağaçtan alınan hash, o skorun kodu değildir. Kapı, `git status` temiz değilse çalıştırma açmaz. Veri sürümü, işaretçideki özettir. Özüt çekilmeden eğitim başlarsa köken, yerel bir dosyayı anlatır ve başka makinede yoktur.

Özellik sürümü, eğitimde kullanılan FeatureView kimliğidir. Servis başka bir sürüm okuyacaksa bu, kökenin değil, yayının ayrı bir kararıdır. Karar, çalıştırmadaki dize ile servis günlüğündeki dize karşılaştırılarak görünür. Ayrışma, training-serving skew'in kayıt halidir.

Geri yürüyüş, model kimliğinden çalıştırmaya, oradan üç parametreye gider. MLflow 3'te `model_id` bu yürüyüşün başlangıcıdır. Yürüyüş bir tıklama veya bir sorgu olabilir. Sorgu cevabı boşsa model aday olmaktan çıkar.

```mermaid
sequenceDiagram
  participant Kod as "Git commit"
  participant Veri as "Veri sürümü"
  participant Ozellik as "Özellik sürümü"
  participant Run as "Çalıştırma"
  participant Model as "LoggedModel"
  Kod->>Run: "commit"
  Veri->>Run: "sha256"
  Ozellik->>Run: "feature@"
  Run->>Model: "model_id"
```

**Nasıl okunur?** Üç kimlik çalıştırmaya parametre olarak girer. LoggedModel, çalıştırmadan doğar ve model kimliğiyle geri yürüyüşü başlatır. Üçünden biri boşsa ok kurulmaz.

![Tekrarlanabilirlik posteri](../assets/svg/s06-3-tekrarlanabilirlik.svg)

*Şekil. Köken posteri, commit, veri ve özellik sürümünü aynı çalıştırmada ister.*


Veri özeti [versiyonlama](../04-veri/versiyonlama.md), özellik dizesi [sahiplik](../05-feature-store/sahiplik.md) sayfasındadır. Model kimliği [MLflow 3](mlflow-3.md) çağrısının dönüşüdür. Temiz ağaç kuralı [Git](../02-temeller/git.md) bölümündeki kısa dal ile birlikte durur.

## Uygulama

Kapı, üç kimlik ve temiz çalışma ağacı olmadan model kaydetmez.

=== "Yerel"

    ```python
    def koken_tam(commit: str, veri: str, ozellik: str, temiz: bool) -> None:
        if not temiz:
            raise RuntimeError("kirli agac")
        if not (commit and veri and ozellik):
            raise RuntimeError("eksik koken")
        if "@" not in ozellik:
            raise RuntimeError("ozellik surumu")
    ```

=== "Kayıt"

    ```yaml
    parametreler:
      commit: "${GIT_COMMIT}"
      veri_surumu: "${VERI_SHA256}"
      feature_surumu: "tutar_ort@4"
    model_id_alani: model_id
    ```

`koken_tam` geçmeden `log_model` çağrılmaz. `tutar_ort@4` örnektir, laboratuvardaki gerçek dize FeatureView adından gelir. Boş ortam değişkeni, kabuğun sessizce boş dize basmasıyla aynı kapıya takılır.

!!! warning "Sık yapılan hata"

    Kirli bir çalışma ağacının commit'ini köken saymak, o anda diskte duran yamayı kayıt dışı bırakır.

    Veri dosyasının adını sürüm sanmak, içerik değişince aynı adın yeni bir bayt olduğunu gizler.

!!! tip "Bulutta yapmak"

    Uzak iş, commit'i derleme kimliğinden, veri özetini nesne deposundan, özellik sürümünü kayıttan okur. Üçü günlüğe de basılır. Biri boşsa iş modeli yüklemez. Yönetilen kayıt, aynı parametre adlarını bekler.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Çalıştırmada commit, veri özeti ve özellik sürümü dolu.
- [ ] Kirli ağaçtan model kaydı açılmıyor.
- [ ] model_id üzerinden üç parametreye geri yürünüyor.

## Daha fazlası

- [MLflow 3 geçiş notu](https://mlflow.org/docs/latest/ml/mlflow-3/)
- [DVC belgesi](https://dvc.org/doc)
