---
title: "Modül 21.4 — Özellik ve eğitim"
description: "Öncelik modelini Feature Store tanımı ve tekrarlanabilir bir eğitim koşusuyla üretmek."
tags: [capstone, feast, egitim]
level: ileri
duration: 35 dk
---

# Modül 21.4 — Özellik ve eğitim

!!! abstract "Bu bölümde"

    - Eğitim ve sunumun aynı özellik tanımını okumasını sağlarsınız.
    - Koşuyu veri hash'i ve metrik ile kaydedersiniz.
    - Eşiği doğrulama diliminde seçip testte bir kez ölçersiniz.

## Neden

Notebook'ta üretilen özellik, serviste elle yazılmış bir kopyaydı. Kopya bir hafta gecikti, canlı skor ile offline F1 ayrıştı. Feature Store bu kopyayı tek tanım yapar. Eğitim ve sunum aynı adı okur.

Koşu kaydı da yoktu. Hangi veri hash'inin hangi F1'i ürettiği bilinmiyordu. MLflow 3.18.1 bu bağı kurar. Ayrıntı sürüm tablosundadır. Capstone'da her eğitim bir koşudur, bir notebook çıktısı değildir.

## Kavram

Özellikler örnek olarak kanal, saat dilimi, metin uzunluğu ve geçmiş bilet sayısıdır. Geçmiş sayı, yalnızca o andan önceki olayları sayar. Gelecek bilgi sızmaz. Tanım Feast veya eşdeğer bir depoda sürülür. Servis, eğitimde kullanılan adı ister. Ad yoksa skor üretilmez.

Eğitim işi orkestrasyondadır. Girdi, veri sürümü ve özellik tanımı sürümüdür. Çıktı, model artefaktı, dilim F1 ve karışıklık özetidir. Kritik sınıfın hatırlaması tek başına da eşiğe bağlanabilir, çünkü ortalama F1 nadir kritik bileti gizler. Eşik doğrulama diliminde seçilir.

Test dilimi en sonda bir kez raporlanır. Eşik testte ayarlanmaz. Rapor, capstone panosundaki F1 kutusunun kaynağıdır. Çözüm süresi modeli kurulacaksa ayrı bir koşu ve ayrı bir metriktir. Aynı artefakta gömülmez.

RAG bu işin içinde eğitilmez. Gömme modeli değişecekse o değişiklik M5 eval'idir. İki eğitimi aynı komutta gizlemek, hangi kapının kırmızı yandığını siler.

Canlı istek, özellik deposunda adı olmayan bir alanı sıfırla doldurmaz. Eksik ad, skor yerine açık bir hata döner. Hata, panoda 'eksik özellik' diye sayılır ve sessizce orta önceliğe yuvarlanmaz. Eğitim koşusu da aynı hatayı, veri penceresi dışına taşan bir örnekte verir. Böylece sızıntı, yüksek F1 ile gizlenemez. Koşu süresi ve kullanılan çekirdek not edilir. Süre, sonraki kapasite konuşmasında CPU satırının gerekçesidir. RAG eval bu süreye eklenmez. İki süreyi tek grafikte toplamak, hangi işin uzadığını siler.

```mermaid
flowchart LR
  A["Ozellik tanimi"] --> B["Egitim kosusu"]
  B --> C["Dilim F1"]
  C --> D{"Esik"}
  D -->|"gecer"| E["Aday artefakt"]
  D -->|"kalir"| F["Kayit durur"]
```

Nasıl okunur? Özellik tanımı eğitim koşusuna girer, dilim F1 eşikle karşılanır. Eşik altı kayıt durur. Eşik üstü aday artefakt olur.

![Klasik yol, mimarideki sınıflandırma kutusudur](../assets/svg/s21-1-referans-mimari.svg)

*Şekil. Feast ve KServe bu yolun parçasıdır. RAG kutusu bu eğitim işine girmez.*

## Uygulama

Koşu özeti, hash ve kritik hatırlamayı birlikte taşır.

```python
def kosu_ozeti(veri_hash: str, f1: float, kritik_hatirla: float, esik: float = 0.80) -> dict:
    return {
        "veri": veri_hash,
        "f1": f1,
        "kritik_hatirla": kritik_hatirla,
        "aday": f1 >= esik and kritik_hatirla >= esik,
    }
```

`aday` yanlışsa registry'ye üretim takma adı verilmez. MLflow 3.18.1 koşusu bu sözlüğü parametre ve metrik olarak yazar. Özellik tanımı sürümü de parametredir.

!!! warning "Sık yapılan hata"

    Notebook özelliği ile servis özelliğini ayrı tutmak. Canlı skor, offline rapordan ayrışır.

    Test diliminde eşiği ayarlamak. Test, tek seferlik rapordur.

!!! tip "Bulutta yapmak"

    Feast ve MLflow yerel olarak da kalkar. Yönetilen sürümleri aynı sözleşmeyi taşır. Sözleşme, sizin koşu özetinizdir.

## Kontrol

- [ ] Eğitim ve sunum aynı özellik adını okuyor.
- [ ] Koşu kaydında veri hash'i, F1 ve kritik hatırlama var.
- [ ] Eşik doğrulama diliminde seçildi, testte yeniden ayarlanmadı.

## Daha fazlası

Özellik deposu ve deney kaydı resmi belgelerdedir. Sürüm pinleri tablodadır.

- [Feast](https://docs.feast.dev/)
- [MLflow model kaydı](https://mlflow.org/docs/latest/ml/model-registry/)
