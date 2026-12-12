---
title: "Modül 07 — Kontrol listesi"
description: "Zamanlanmış hattın veri, eğitim, kapı ve kayıt adımlarını gözlemlenebilir ölçütlere böler."
tags: ["kontrol", "orkestrasyon", "kapı"]
level: orta
duration: "15 dk"
---

# Modül 07 — Kontrol listesi

!!! abstract "Bu bölümde"

    - Modülün bitti sayılması için hangi kanıtın yeterli olduğunu görürsünüz.
    - Yeşil bir kutuyu, eşik altı kaydın yokluğuyla değiştirirsiniz.
    - Eksik maddeyi ilgili derse geri bağlarsınız.

## Neden

Demo günü hat yeşildir. Eğitmen champion alias'ının değiştiğini gösterir. Sorulardan biri şöyledir: AUC 0,70 olsaydı alias yine hareket eder miydi? Ekip arayüzde başarısız bir çalıştırma bulamaz çünkü o senaryo hiç koşturulmamıştır. Yeşil yol kanıttır, kırmızı yol da kanıttır. Bitiş ölçütü ikisini birden ister. Zamanlanmış bir hat veriyi alır, eğitir, doğrular ve ancak eşik geçilirse kaydeder.

İkinci boşluk yeniden çalıştırmadadır. Aynı gün ikinci kez koşunca satır sayısı artıyorsa liste kapanmaz. Üçüncü boşluk nöbet arayüzündedir. İki orkestratör açıksa liste, hangisinin üretim sayıldığını yazmadan tamamlanmış sayılmaz. Bu sayfa maddeleri duygusal bir özete değil, ekranda veya çıkış kodunda görülen olaylara bağlar.

## Kavram

Her madde bir gözlemdir. Gözlem, bir kişinin "çalışıyor" cümlesi değildir. Gözlem, bir URI, bir çıkış kodu, bir alias ve bir sayıdır. Veri adımı, bölüm URI'sini ve satır sayısını çalıştırma kaydına yazar. Eğitim adımı, kodun git kimliğini ve imaj etiketini aynı kayda koyar. Doğrulama adımı, şema ve eşik raporunu artefakt olarak bırakır. Kayıt adımı, rapor geçmeden alias değiştirmez. Bu dördü [ML pipeline deseni](ml-pipeline.md) ile aynı sıradır.

Liste ayrıca işletmeyi sorar. Retry, satır çoğaltmadan aynı bölümü değiştirir mi. Sensör, boş işaret dosyasında uyanır mı. Ortam, prod adıyla dev kovasına çözülür mü. Retraining, aynı veri kimliğinde GPU açar mı. Araç seçimi tek arayüzde mi. Bu soruların her biri ilgili dersteki fonksiyonla yeniden üretilebilir. Madde kapanmıyorsa o dersin uygulama bloğu yeniden koşulur, yeni bir araç kurulmaz.

Modül, [lab](lab.md) komutları sıfırla bittiğinde ve aşağıdaki maddeler işaretlendiğinde tamamlanır. İşaret, ekran görüntüsü veya çıkış kaydı ile konur. İşaretsiz madde, sonraki modüle taşınan bir açık iştir. Registry modülü alias'ın nasıl saklandığını anlatır. Bu liste, alias'ın kapısız hareket etmediğini kanıtlar.

```mermaid
mindmap
  root(("Bitis olcutu"))
    "Zamanlama"
      "Hat kendiliginden uyanir"
    "Kapı"
      "Esik alti kayit yok"
    "Kimlik"
      "Ikinci kosu ayni satir"
```

Nasıl okunur? Kök, bitiş ölçütüdür. Üç dal zamanlama, kapı ve kimliktir. Dalın altındaki yaprak, o dalın ekranda aranacak kanıtıdır.

![Kontrol maddelerinin takip ettiği varlık sırası](../assets/svg/s07-2-asset-graph.svg)

*Şekil. Liste, grafdaki her düğümün bir gözlemi olması için okunur.*

## Uygulama

Aşağıdaki fonksiyon, listenin kapı maddesini tek başına yeniden üretir. Diğer maddeler lab çıktısı ve orkestratör arayüzüyle kapanır.

```python
def modul_bitti(alias_hareketi: bool, auc: float, ikinci_satir: int, ilk_satir: int) -> bool:
    if auc < 0.80 and alias_hareketi:
        return False
    if ikinci_satir != ilk_satir:
        return False
    return True
```

`auc=0.70` ve alias hareketi `True` ise fonksiyon `False` döner, modül bitmemiştir. İkinci koşunun satırı birinciden farklıysa yine `False` döner. Eşik üstü ve aynı satır sayısı `True` üretir. Bu fonksiyon arayüzün yerine geçmez; arayüzdeki sayıyı okuyup buraya yazarsınız.

!!! warning "Sık yapılan hata"

    - Yalnızca yeşil prod çalıştırmasını kanıt saymak. Eşik altı bir koşu da vardır ve o koşuda alias durur.
    - Maddeyi araç kuruldu cümlesiyle kapatmak. Kurulum bir gözlem değildir. Gözlem, URI, çıkış kodu veya alias farkıdır.

!!! tip "Bulutta yapmak"

    Yönetilen orkestratörde aynı liste geçerlidir. Ekran görüntüsü, çalıştırma kimliği ve alias geçmişi kanıt olur. Bulut konsolundaki yeşil tik, kapı fonksiyonunun yerine yazılmaz. Liste bulut hesabı açmadan, lab komutlarıyla da kapanır.

## Kontrol

- [ ] Zamanlanmış bir çalıştırma veri URI'sinden eğitim görevine kendiliğinden geçer.
- [ ] AUC 0,80 altındaki çalıştırmada kayıt alias'ı değişmez ve bu koşunun kimliği saklanır.
- [ ] Aynı günün ikinci koşusunda satır sayısı ilk koşuyla aynıdır.
- [ ] Üretim hattı tek orkestratör arayüzünde izlenir ve kapı eşiği tek modüldedir.

## Daha fazlası

- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/07-orkestrasyon)
- [Airflow 3.4 sürüm notları](https://airflow.apache.org/docs/apache-airflow/stable/release_notes.html)
