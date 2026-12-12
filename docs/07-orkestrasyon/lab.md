---
title: "Modül 07 — Lab"
description: "Aynı eğitim hattını Airflow ve Dagster'da kurar, kalite kapısı düşünce kaydı durdurur."
tags: ["lab", "airflow", "dagster", "kind"]
level: orta
duration: "50 dk"
---

# Modül 07 — Lab

!!! abstract "Bu bölümde"

    - Doğrulanacak gözlemi, komutlardan önce adlandırırsınız.
    - Repo kökünden lab ağacını derler ve kapı testini çalıştırırsınız.
    - Eşik altı ölçümde kaydın açılmadığını çıktıdan okursunuz.

## Neden

İki kişilik bir ekip aynı churn hattını iki araçta yazar. Airflow DAG'i AUC 0,80 altında kayıt görevini atlar. Dagster asset check aynı sayıyı yalnızca ekranda kırmızı gösterir, sensör yine de alias taşır. Labın amacı iki yazımın aynı fonksiyonu çağırması ve o fonksiyon kırmızıysa kayıt URI'sinin üretilmemesidir. Araçların arayüzü farklı kalabilir. Kapının sonucu aynı kalır.

Lab bulut hesabı istemez. Kind, yerel bir Kubernetes kümesidir ve yalnızca ikinci adımda, makinenizde çalışıyorsa, PodOperator veya Dagster run pod'unu gösterir. Küme yoksa ilk doğrulama yine tamamlanır: kod derlenir, kapı testi eşik altını reddeder, eşik üstünü geçirir. Böylece dizüstü, labın ön koşuludur. GPU ve ücretli hesap değildir.

## Kavram

Doğrulama üç gözlemdir. Birincisi lab ağacındaki Python dosyaları sözdizimi hatası vermeden derlenir. İkincisi kapı fonksiyonu `auc=0.79` ve `satir=2400` için kayıt üretmez, `auc=0.86` ve `satir=2400` için bir URI döndürür. Üçüncüsü, kind varsa, bir pod günlüğünde aynı kapının çalıştığı ve başarısız kapıda model URI'sinin yazılmadığı görülür. Üçüncü gözlem yoksa lab eksik sayılmaz; yerel gözlemler modülün bitiş ölçütünü karşılar. Küme gözlemi, Kubernetes yürütücüsünü ayrıca pekiştirir.

Komutlar repo kökünden çalışır. Lab dizini `labs/07-orkestrasyon` altındadır. Dizin, Airflow TaskFlow tanımını ve Dagster `Definitions` nesnesini taşır. İkisi de bu sayfadaki `kayit_var_mi` fonksiyonunu çağırır. Fonksiyonu araç kodunun içine kopyalamak, labın yakalamak istediği sapmadır. Tek modül, iki ince sarmalayıcı.

Beklenen gözlem komutun ardından yazılır. `compileall` sıfırla çıkar. Kapı testi iki satır basar: `red` ve `ok`. Kind adımı isteğe bağlıdır. Pod günlüğünde `kayit yok` geçiyorsa eşik altı çalıştırma kayda gitmemiştir. Günlükte champion URI varsa ve AUC satırı 0,80 altındaysa lab başarısızdır, sarmalayıcı kapıyı atlıyordur.

```mermaid
flowchart LR
  A["Derle"] --> B["Kapı testi"]
  B --> C["Airflow sarmalayıcı"]
  B --> D["Dagster sarmalayıcı"]
  C --> E["Kayıt kararı"]
  D --> E
```

Nasıl okunur? Derleme ve kapı testi ortaktır. İki sarmalayıcı aynı karara gider. Karar kutusuna, testi atlayan bir ok çizilmez.

![Labda yan yana duran orkestratörler](../assets/svg/s07-1-orkestrasyon-radar.svg)

*Şekil. İki araç aynı kapıyı çağırır; radar, hangisinin ekibe kaldığını seçim sayfasına bırakır.*

## Uygulama

Önce gözlem: eşik altı ölçüm kayıt URI'si üretmez, eşik üstü üretir, lab Python'u derlenir. Sonra komutlar. En sonda beklenen çıktı. Ağaç: [labs/07-orkestrasyon](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/07-orkestrasyon).

```python
def kayit_var_mi(olcum: dict) -> str | None:
    if olcum["auc"] < 0.80 or olcum["satir"] < 1000:
        return None
    return "s3://ml-data/churn/model.onnx#challenger"


def _demo() -> None:
    assert kayit_var_mi({"auc": 0.79, "satir": 2400}) is None
    assert kayit_var_mi({"auc": 0.86, "satir": 2400}) is not None
    print("red")
    print("ok")


if __name__ == "__main__":
    _demo()
```

Repo kökünden lab ağacını derleyin ve kapı dosyasını çalıştırın. Kind yalnızca kuruluysa ikinci komuttur.

```bash
python3 -m compileall -q labs/07-orkestrasyon
python3 labs/07-orkestrasyon/kapi.py
```

Beklenen gözlem: `compileall` hiçbir iz yazmadan biter ve çıkış kodu 0 olur. `kapi.py` sırayla `red` ve `ok` basar. `red`, 0,79 AUC'nin `None` döndürdüğünü, `ok` ise 0,86 AUC'nin URI döndürdüğünü assert etmiştir. Kind kümeniz varsa `kubectl logs` çıktısında eşik altı iş için `kayit yok` satırı aranır. Bulut kaynağı açılmaz.

!!! warning "Sık yapılan hata"

    - Kapı fonksiyonunu Airflow dosyasına ve Dagster dosyasına ayrı ayrı yapıştırmak. Birindeki eşik 0,80, diğerinde 0,75 kalır. Lab tek modülü içe aktarır.
    - Kind kurulmadan labı başarısız saymak. Derleme ve kapı testi bitiş ölçütünü karşılar. Küme adımı pekiştirmedir.

!!! tip "Bulutta yapmak"

    Bu lab bulutta tamamlanmak zorunda değildir. Yönetilen Airflow veya Dagster kullanacaksanız aynı `kapi.py` imajın içine girer, eşik orada da 0,80 kalır. Küme kimliği kısa ömürlü belirteçtir. Ücretli GPU işi bu labın parçası değildir.

## Kontrol

- [ ] `python3 -m compileall -q labs/07-orkestrasyon` çıkış kodu 0'dır.
- [ ] AUC 0,79 iken fonksiyon `None` döner, 0,86 iken challenger URI döner.
- [ ] Airflow ve Dagster sarmalayıcıları kapı eşiğini kendi içlerinde yeniden tanımlamaz.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/07-orkestrasyon)
- [Airflow yerel çalıştırma](https://airflow.apache.org/docs/apache-airflow/stable/start.html)
