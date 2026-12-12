---
title: "Modül 13 — Lab"
description: "Depo kökünden pytest ile veri, davranış ve kalite kapısını yerelde doğrularsınız."
tags: [lab, pytest, kapı]
level: ileri
duration: 35 dk
---

# Modül 13 — Lab

!!! abstract "Bu bölümde"

- Önce veri sözleşmesini ve davranış çiftlerini doğrularsınız.
- Depo kökünden pytest komutunu çalıştırıp gözlemi okursunuz.
- Fairlearn raporunu ve dilim kapısını aynı çıkış koduna bağlarsınız.

## Neden

Kalite kapısı slaytta yeşil, depoda kırmızıdır. Ekip ortalama skoru paylaşır, kısa metin satırını dosyaya koymaz. Laboratuvar bu kopukluğu kapatır. Önce neyin doğrulanacağı yazılır, sonra komut çalışır, sonra gözlem okunur. Gözlem bir cümle ve bir çıkış kodudur. Akış dizüstü bilgisayarda biter.

Depodaki davranış dosyası iki çifti kilitler. Fatura cümlesi yüksek bant, rapor cümlesi orta banttır. Veri testleri kanal sözleşmesini ve bozuk kanalı yoklar. Fairlearn raporu sentetik gruplarda seçim oranını basar. Dilim kapısı, sentetik ısı haritasındaki kısa metin gerilemesinde sıfırdan farklı çıkar. Sürekli entegrasyon (CI, bu çıkış kodlarını birleştirme isteğinde otomatik okuyan kapı) kırmızı işi görünür kılar.

## Kavram

Doğrulama sırası sabittir. Birinci adım veri sözleşmesidir. Kanal kümesi dışındaki satır ve aralık dışı süre hata listesine düşer. İkinci adım davranış çiftleridir. Üçüncü adım dilim kapısıdır. Tüm küme artıp kısa metin düşünce kapı, düşen dilimin adını yazar. Dördüncü adım Fairlearn grup raporudur. Rapor hukuki sonuç üretmez. Seçim oranını ve farkı sayı olarak bırakır.

Komut depo kökünden çalışır. `python -m pytest -q labs/04-veri/tests labs/13-test` veri testleri ile davranış testlerini aynı süreçte koşar. Beklenen gözlem, dört testin geçmesi ve sürecin sıfır koduyla bitmesidir. İki test veri sözleşmesindendir, iki test davranış dosyasındandır. Sıfırdan farklı kod, bir iddianın bozulduğunu söyler. Çıktıyı okumadan yeşil ilan edilmez.

Dilim betiği bu dört teste ek bir kapıdır. Sentetik kısa metin satırında aday, şampiyonun altındadır. Betik o satırda sıfırdan farklı çıkar. Bu çıkış, tamamlanma ölçütünün ta kendisidir. Zayıf bir alt grupta regresyon yakalanır. Fairlearn betiği aynı makinede grup oranını basar. İkisi de dizüstü bilgisayarda biter. Yönetilen küme ancak aynı komutu tekrar etmek isteyen ekip için vardır.

Kubernetes sekmesi, pytest komutunu bir işe sarar. İş, test ad alanında biter ve üretim trafiğine dokunmaz. Bulut sekmesi aynı komutu birleştirme isteğinin kapısı diye yazar. Kapı, bulut hesabı açmadan da yerel süreçte doğrulanır. Yerel sıfır kodu, kapının beklentisidir.

Çalıştırmadan önce bulunduğunuz dizinin depo kökü olduğunu kontrol edin. Alt dizinden verilen göreli yol testleri bulamaz ve bu, modelin bozuk olduğu anlamına gelmez. Kökte dört test görünüyorsa davranış dosyası ve veri sözleşmesi yerindedir. Ardından dilim betiğini ayrıca çalıştırıp kırmızı çıkışı gözlemleyin.

```mermaid
flowchart LR
  A["Veri testi"] --> D["Kalite kapısı"]
  B["Davranış testi"] --> D
  C["Dilim raporu"] --> D
  D --> E["Sürekli entegrasyon"]
```

Nasıl okunur? Üç doğrulama aynı kapıya gelir. Kapının çıkış kodu, sürekli entegrasyon işinin rengini belirler.

![Laboratuvarın oturduğu test piramidi](../assets/svg/s13-2-test-piramidi.svg)

*Şekil. Lab, tabandaki veri ve davranış testlerini kapıya bağlar. Tepe deneyi bu sayfanın dışında kalır.*

## Uygulama

Önce üç iddia doğrulanır. Veri testi sözleşme dışı kanalı reddeder. Davranış testi fatura cümlesini yüksek, rapor cümlesini orta bantta kilitler. Dilim kapısı kısa metin gerilemesini yakalar. Sonra depo kökünden komut çalışır: `python -m pytest -q labs/04-veri/tests labs/13-test`. Beklenen gözlem dört testin geçmesi ve çıkış kodunun sıfır olmasıdır. Fairlearn raporu yerel betikle üretilir. Kısa metin satırı eşiğin altındaysa dilim betiği sıfırdan farklı biter ve kalite kapısı kırmızı kalır. Bulut hesabı açmadan aynı gözlem alınır.

=== "Yerel"

    ```python
    import subprocess
    import sys

    import numpy as np
    from fairlearn.metrics import MetricFrame, demographic_parity_difference, selection_rate


    def pytest_kapisi() -> int:
        sonuc = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "labs/04-veri/tests", "labs/13-test"],
            check=False,
        )
        return int(sonuc.returncode)


    def grup_raporu() -> float:
        y_true = np.array([1, 0, 1, 1, 0, 0, 1, 0])
        y_pred = np.array([1, 1, 1, 0, 0, 0, 1, 0])
        grup = np.array(["a", "a", "a", "a", "b", "b", "b", "b"])
        cerceve = MetricFrame(metrics=selection_rate, y_true=y_true, y_pred=y_pred, sensitive_features=grup)
        print(cerceve.by_group.to_dict())
        return float(demographic_parity_difference(y_true, y_pred, sensitive_features=grup))


    def dilim_sorunlari(satirlar: list[dict], pay: float = 0.03) -> list[str]:
        return [s["dilim"] for s in satirlar if s["aday"] + pay < s["sampiyon"]]


    if __name__ == "__main__":
        print("fark", grup_raporu())
        sentetik = [
            {"dilim": "tumu", "sampiyon": 0.86, "aday": 0.88},
            {"dilim": "kisa", "sampiyon": 0.81, "aday": 0.72},
        ]
        dusen = dilim_sorunlari(sentetik)
        print("dusen", dusen)
        pytest_kodu = pytest_kapisi()
        print("pytest", pytest_kodu)
        raise SystemExit(pytest_kodu or (1 if dusen else 0))
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: lab-kalite
      namespace: ml-test
    spec:
      backoffLimit: 0
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: pytest
              image: skor-test:yerel
              workingDir: /work
              command: ["python", "-m", "pytest", "-q", "labs/04-veri/tests", "labs/13-test"]
    ```

=== "Bulut"

    ```yaml
    kapı:
      komut: python -m pytest -q labs/04-veri/tests labs/13-test
      ek: dilim raporu sifirdan farkliysa kirmizi
      fairlearn: yerel_rapor
      bulut_zorunlu: false
    ```


!!! warning "Sık yapılan hata"

- Komutu depo kökü dışında çalıştırıp yolu bulamayınca testi bozuk sanmak. Komut kökten verilir.
- Dört test yeşil diye kısa metin kapısını atlamak. Tamamlanma ölçütü düşen dilimin yakalanmasıdır.

!!! tip "Bulutta yapmak"

Aynı pytest komutunu yönetilen bir derlemede de koşabilirsiniz. Bu lab için hesap açmanız gerekmez. Çıkış kodunu ve düşen dilimin adını iş günlüğüne yazın. Fairlearn çıktısındaki grup adları sentetik kalsın. Ham kişisel veri bu rapora girmez.

## Kontrol

- [ ] Depo kökünden pytest komutunu çalıştırdım ve dört testin geçtiğini gördüm.
- [ ] Kısa metin diliminde dilim betiğinin sıfırdan farklı çıktığını gördüm.
- [ ] Fairlearn grup raporunu yerelde ürettim ve bulutu önkoşul saymadım.

## Daha fazlası

- [pytest belgesi](https://docs.pytest.org/)
- [Fairlearn kullanıcı kılavuzu](https://fairlearn.org/main/user_guide/)
- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/13-test)
- [Kontrol listesi](kontrol-listesi.md)
