---
title: "Modül 13.8 — Golden dataset"
description: "Altın değerlendirme kümesini sürümler, parmak izini ve değişmezliğini kayıt altına alırsınız."
tags: [golden, surum, degerlendirme]
level: ileri
duration: 25 dk
---

# Modül 13.8 — Golden dataset

!!! abstract "Bu bölümde"

- Altın değerlendirme kümesinin eğitim kümesinden ayrı durduğunu görürsünüz.
- Parmak izi ve sürüm kaydıyla eski kararı yeniden okursunuz.
- Etiket değişince yeni sürüm açılıp eskisinin kilitli kaldığını uygularsınız.

## Neden

Geçen ayın yayın kararı, belirli bir değerlendirme dosyasına dayanır. Birisi dosyadaki üç etiketi yerinde düzeltir. Aynı dosya adıyla yeni aday ölçülür ve skor yükselir. Ekip, modelin iyileştiğini sanır. Yükselişin bir kısmı etiketin değişmesindendir. Eski karar artık üretilemez. Altın küme, karar anının dosyası olarak kilitlenmediği için hafıza silinmiştir.

Golden dataset (altın değerlendirme kümesi, etiketi gözden geçirilmiş ve sürümü kilitli ölçüm kümesidir) bu hafızayı tutar. Her yayın kararı bir parmak izine bağlanır. Parmak izi değişince yeni sürüm açılır. Eski sürüm yerinde kalır. Regresyon testi o sürümün çiftlerini koşar. Sürekli entegrasyon (CI, parmak izi uyuşmazsa işi kırmızı yapan kapı) sessiz düzenlemeyi yakalar.

## Kavram

Altın küme eğitim tablosundan ayrı durur. Eşik ayarı başka bir doğrulama parçasında yapılır. Altın küme, yayın kararının sabit ölçümüdür. Aynı satır hem eğitimde hem altın kümede durursa karar, modelin ezberlediği örneği över. Ayrım, dosya kimliğiyle yazılır. Kimlik yoksa ayrım bir niyet olarak kalır.

Sürüm iki katmandır. Küçük metin kümesi Git kaydında durur. Büyük dosyada DVC (veri sürüm aracı, içerik büyükse parmak izini depoda ve gövdeyi uzakta tutan katman) aynı işi görür. İkisi de bir içerik özetidir. Özet, alan sırasından etkilenmesin diye kayıt kanonik yazılır. Anahtarlar sıralanır, gereksiz boşluk atılır. Özetin kısa hali rapora, uzun hali karara yazılır.

Etiket düzeltilince eski dosya değiştirilmez. Yeni sürüm açılır, gerekçe ve gözden geçiren yazılır. Eski karar eski özete bağlı kalır. Yeni aday yeni özette ölçülür. İki skor yan yana konabilir çünkü ikisi de hangi dosyaya ait olduğunu bilir. Gözden geçiren boşsa sürüm açılmaz. Sahipsiz etiket, bir sonraki tartışmada savunulamaz.

Küme büyüdükçe her çift bir gerekçe satırı taşır. Gerekçe, ürün dilinde bir cümledir. Cümle yoksa çift, bir süre sonra silinmeye adaydır. Silme de bir sürüm işidir. Sessiz silme, eski kararı yine üretilemez kılar.

Rapor, ölçülen model kimliği ile altın kümenin özetini aynı satırda yazar. Satır eksikse skor panoda asılı kalır ve hangi dosyayla üretildiği unutulur. Karar toplantısı o satırı açmadan skor okumaz.

```mermaid
gitGraph
  commit id: "t0"
  commit id: "altin"
  branch aday
  checkout aday
  commit id: "olcum"
  checkout main
  merge aday id: "karar"
  commit id: "kilit"
```

Nasıl okunur? Altın kaydı ana hatta kilitlenir, aday dalı ölçümü taşır. Birleşme karar kaydıdır ve sonraki kilit eski özete dokunmaz.

![Altın küme üzerinde dilim karşılaştırması](../assets/svg/s13-1-heatmap.svg)

*Şekil. Sentetik tablo, kilitli bir ölçüm kümesinde dilim satırının nasıl okunduğunu gösterir.*

## Uygulama

Yerel fonksiyon satırları kanonik JSON ile özetler ve kısa parmak izini döndürür. Aynı içerik aynı izi verir. Kubernetes işi özeti test ad alanında basar. Bulut kaydı eğitim dosyasıyla altın dosyanın ayrı kimliklerini tutar.

=== "Yerel"

    ```python
    import hashlib
    import json


    def parmak_izi(satirlar: list[dict]) -> str:
        govde = json.dumps(satirlar, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(govde.encode("utf-8")).hexdigest()[:12]


    if __name__ == "__main__":
        a = [{"text": "Fatura iki kez çekildi", "label": "high"}]
        b = [{"label": "high", "text": "Fatura iki kez çekildi"}]
        assert parmak_izi(a) == parmak_izi(b)
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: batch/v1
    kind: Job
    metadata:
      name: altin-ozet
      namespace: ml-test
    spec:
      backoffLimit: 0
      template:
        spec:
          restartPolicy: Never
          containers:
            - name: ozet
              image: skor-test:yerel
              command: ["python", "parmak_izi.py"]
    ```

=== "Bulut"

    ```yaml
    golden:
      egitim_kimligi: ayri_dosya
      altin_ozeti: icerik_hash
      etiket_degisimi: yeni_surum
      gozden_geciren: zorunlu
    ```


!!! warning "Sık yapılan hata"

- Değerlendirme dosyasını yerinde düzeltip aynı adla yeni skor üretmek. Eski karar artık üretilemez.
- Eğitim satırını altın kümeye kopyalamak. Karar, modelin gördüğü örneği över.

!!! tip "Bulutta yapmak"

Özeti yönetilen yapı deposunda, büyük gövdeyi ise veri sürüm aracının gösterdiği uzak depoda tutun. Karar kaydına model kimliği ve altın özet birlikte yazılsın. Gözden geçiren alanı boşsa sürüm adımı reddedilsin. Konsolda dosyayı elle değiştirip özeti güncellemeyi unutmayın. Unutulan özet, kapıyı anlamsız kılar.

## Kontrol

- [ ] Aynı içeriğin alan sırası değişse de aynı parmak izini verdiğini gördüm.
- [ ] Etiket düzeltmesini yeni sürüm olarak açtım, eski sürümü yerinde bıraktım.
- [ ] Karar satırında model kimliği ve altın özet yan yana duruyor.

## Daha fazlası

- [DVC belgesi](https://dvc.org/doc)
- [Git belgesi](https://git-scm.com/docs/git)
- [Chaos engineering](chaos.md)
- [Model testleri](model-testleri.md)
