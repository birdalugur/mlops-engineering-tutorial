---
title: "Modül 13 — Kontrol listesi"
description: "Zayıf dilim gerilemesinin sürekli entegrasyonda yakalandığını gözlemlenebilir maddelerle kontrol edersiniz."
tags: [kontrol, kapı, dilim]
level: ileri
duration: 20 dk
---

# Modül 13 — Kontrol listesi

!!! abstract "Bu bölümde"

- Tamamlanma ölçütünü gözlemlenebilir bir çıkış koduna bağlarsınız.
- Veri, davranış, adalet ve üretim deneyi maddelerini aynı listede görürsünüz.
- Ortalama skorun zayıf dilimi gizlemediğini raporda doğrularsınız.

## Neden

Modül bitti sayılması için slayt yetmez. Zayıf bir alt grupta regresyon, sürekli entegrasyonda yakalanır. Somut sahne şudur. Sentetik tabloda tüm küme artar, kısa metin dilimi geriler. Kapı betiği düşen dilimin adını basar ve sıfırdan farklı çıkar. Birleştirme isteğinin işi kırmızı görünür. Bu dört gözlem bir aradaysa ölçüt tamamdır.

Liste, niyet cümlesi biriktirmez. Her madde bir dosya, bir komut veya bir rapor satırı gösterir. Gösterilemeyen madde açık kalır. Sürekli entegrasyon (CI, çıkış kodunu her değişiklik isteğinde okuyan kapı) listenin omurgasıdır. Kapı yeşilse ve kısa metin satırı raporda yoksa liste yanıltır. Satır raporda duruyorsa ve iş kırmızıysa liste doğruyu söyler.

## Kavram

Veri maddesi, şema, aralık ve tazelik testinin eğitim adımından önce çalıştığını gösterir. Kanal kümesi dışındaki örnek hata listesine düşer. Özellik deposu kaydı, aynı anahtar için eğitim satırıyla kıyaslanır. Feature Store (özellik deposu) bu kıyasın kaynağıdır. Kıyas yoksa madde açık kalır.

Model maddesi değişmezlik, yön beklentisi, dilim ve altın çifti içerir. Adalet maddesi, Fairlearn seçim oranı farkının grup büyüklüğüyle birlikte basıldığını gösterir. Bu ölçüm hukuki tavsiye değildir ve liste de yasa tarihi taşımaz. Dayanıklılık maddesi, aralık dışı skorun ve mesafe eşiğinin reddedildiğini gösterir. Performans maddesi soğuk süreyi, yüksek yüzdelik gecikmeyi ve bellek zirvesini ayrı yazar.

Üretim maddesi gölge, kanarya ve örneklem kuralını gösterir. Canary (kanarya yayını) küçük dilimdedir ve durdurma koşulu yazılıdır. Karar, minimum gözlem dolmadan yazılmaz. Golden dataset parmak izi karar satırındadır. Chaos engineering hipotezi, durdurma çizgisi ve toparlama adımı deney dosyasındadır. Eksik adım, maddeyi açık bırakır.

Tamamlanma kanıtını tek ekran görüntüsüne sıkıştırmayın. Kanıt üç parçadır. Pytest çıktısında geçen veri ve davranış testleri. Dilim betiğinin sıfırdan farklı çıkışı ve düşen dilimin adı. Birleştirme isteğinde kırmızı görünen işin bağlantısı. Üçü de bir hafta sonra yeniden okunabiliyorsa modül kapanır.

Sahip sütunu boşsa madde tamamlanmış sayılmaz. Veri sözleşmesinin sahibi, model davranışının sahibi ve deneyin sahibi ayrı kişiler olabilir. Aynı kişi hepsini taşıyorsa bu da yazılır. Yazılmayan sahip, alarm çalınca kimsenin bakmadığı bir grafik üretir.

```mermaid
mindmap
  root((Kalite kapısı))
    Veri
      Şema
      Tazelik
    Model
      Dilim
      Regresyon
    Kapı
      Çıkış kodu
      Kırmızı iş
```

Nasıl okunur? Kök, kapıyı veri, model ve çıkış kodu diye üçe ayırır. Kırmızı iş, düşen dilimin yakalandığının görünür halidir.

![Tamamlanma ölçütünün dayandığı dilim tablosu](../assets/svg/s13-1-heatmap.svg)

*Şekil. Sentetik tabloda kısa metin geriler. Liste, bu satırın sürekli entegrasyonda yakalanmasını tamamlanma sayar.*

## Uygulama

Yerel fonksiyon, ortalama artsa bile gerileyen dilimi listeler. Listede ad varsa çıkış kodu sıfırdan farklıdır. Kubernetes işi aynı kuralı test ad alanında koşar. Bulut kaydı tamamlanma maddelerini çıkış koduna bağlar ve bulutu önkoşul yapmaz.

=== "Yerel"

    ```python
    def dusen_dilimler(satirlar: list[dict], pay: float = 0.03) -> list[str]:
        bulunan = []
        for satir in satirlar:
            if satir["aday"] + pay < satir["sampiyon"]:
                bulunan.append(satir["dilim"])
        return bulunan


    if __name__ == "__main__":
        rapor = [
            {"dilim": "tumu", "sampiyon": 0.86, "aday": 0.88},
            {"dilim": "kisa", "sampiyon": 0.81, "aday": 0.72},
        ]
        dusen = dusen_dilimler(rapor)
        assert dusen == ["kisa"]
        raise SystemExit(1 if dusen else 0)
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: dilim-kapisi
      namespace: ml-test
    spec:
      backoffLimit: 0
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: dilim
              image: skor-test:yerel
              command: ["python", "dilim_kapisi.py"]
    ```

=== "Bulut"

    ```yaml
    tamamlanma:
      olcu: zayif_dilim_regresyonu_yakalanir
      kanit:
        - pytest_yesil
        - dilim_cikis_kodu
        - kirmizi_is
      bulut_zorunlu: false
    ```


!!! warning "Sık yapılan hata"

- Tüm küme arttı diye listeyi tamamlandı işaretlemek. Kısa metin satırı ayrıca kırmızı olmalıdır.
- Çıkış kodunu yutan bir sarmalayıcı yazmak. İş yeşil görünür, gerileme raporda kalır.

!!! tip "Bulutta yapmak"

Listeyi yönetilen işin açıklamasına bağlayın. Her madde bir komut ve bir gözlem taşısın. Kırmızı işin adresi kayda yazılsın. Bulut paneli ancak aynı çıkış kodunu gösteriyorsa kanıta eklenir. Panel yeşil, depo kırmızıyken madde kapanmaz.

## Kontrol

- [ ] Kısa metin diliminde adayın gerilediği bir raporu kapıya verdim ve sıfırdan farklı çıkış aldım.
- [ ] Çıkış kodunun birleştirme isteğinde kırmızı iş olarak göründüğünü kaydettim.
- [ ] Veri, davranış ve Fairlearn raporu için sahip ve komut yazdım.
- [ ] Ortalama artışın düşen dilimi gizlemediğini aynı raporda gösterdim.

## Daha fazlası

- [pytest işaretleri](https://docs.pytest.org/en/stable/how-to/mark.html)
- [The ML Test Score](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/)
- [Kubernetes Job](https://kubernetes.io/docs/concepts/workloads/controllers/job/)
- [Lab](lab.md)
- [ML Test Score sayfası](test-skoru.md)
