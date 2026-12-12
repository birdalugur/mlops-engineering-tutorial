---
title: "Modül 06.5 — Hiperparametre arama"
description: "Optuna ile aramayı çalıştırma kaydına bağlar, erken durdurmayı ve sabit kesimi korur."
tags: [optuna, hpo, pruning]
level: orta
duration: "30 dk"
---

# Modül 06.5 — Hiperparametre arama

!!! abstract "Bu bölümde"

    - Elli denemenin liderlik tablosunda neden kaybolduğunu görürsünüz.
    - Arama uzayını, yönü ve erken durdurmayı ilan edilmiş bir çalışmaya bağlarsınız.
    - En iyi denemeyi, sabit veri kesiminde birincil metrik ile seçersiniz.

## Neden

Bir tarama elli ağaç derinliği dener. Sonuçlar bir döngünün içinde ekrana basılır ve süreç bitince uçar. Ertesi gün en iyi derinlik hatırlanır, o derinliğin hangi kesimde ölçüldüğü hatırlanmaz. Erken duran denemeler hiç yazılmamıştır. Arama, tekrar edilemeyen bir şans olur.

Hiperparametre araması da bir deneydir. Her deneme bir çalıştırma açar. Optuna, uzayı ve erken durdurmayı yönetir. Kayıt sunucusu, denemenin parametre ve metriğini saklar. Ray Tune aynı işin dağıtık alternatifidir. Bu sayfa laboratuvarda Optuna kullanır. Sürüm pin'i [sürüm tablosundadır](../ek/surum-tablosu.md), burada uydurulmaz.

## Kavram

Arama uzayı, denemeden önce yazılır. Derinlik, öğrenme hızı, yaprak sayısı bir aralıktır. Aralık, kodun içine gömülü sihirli sayılar olarak kalmaz, çalışmanın yapılandırmasıdır. Yön, birincil metriğin maksimize mi minimize mi edileceğidir. Yön ile koruma metriği karıştırılmaz. Koruma, eşik altı denemeyi eler.

Erken durdurma, umutsuz denemeyi tamamlamadan keser. Median pruner, o ana kadarki denemelerin ortanca eğrisinin altında kalanı durdurabilir. Durdurulan deneme de kayda girer ve durumu 'budandı' olur. Yalnız biten denemeleri yazmak, aramanın neyi elediğini gizler.

Kesim sabittir. Arama sırasında test kesimini yeniden örneklemek, şanslı bir bölmeyi hiperparametre başarısı gibi gösterir. Kesim kimliği her denemenin parametresidir. Yeni kesim, yeni bir arama çalışmasıdır.

En iyi deneme, arama metriğinin birincisidir. O deneme, ayrı bir doğrulama veya ilan edilen tolerans ile bir kez daha ölçülmeden 'kazanan model' ilan edilmez. Arama kümesi üzerinde seçilen şampiyon, aynı kümenin skorunu şişirir. Son ölçüm, aramaya katılmamış bir dilimde veya önceden ayrılmış son pencerede yapılır.

```mermaid
flowchart LR
  A["Uzay"] --> B["Deneme"]
  B --> C["Erken durdurma"]
  C --> D["Çalıştırma kaydı"]
  D --> E["En iyi aday"]
  E --> F["Ayrılmış pencere"]
```

**Nasıl okunur?** Uzay denemeyi üretir. Erken durdurma denemeyi kesebilir. Kesilen de kesilmeyen de kayda yazılır. En iyi aday, aramaya katılmamış pencerede bir kez daha ölçülür.

![Optuna arama geçmişi](../assets/svg/s06-2-optuna.svg)

*Şekil. Denemeler ilerledikçe en iyi değer birikir; budanan denemeler de aynı geçmişin parçasıdır.*


Kaydın yazıldığı sunucu [Tracking](mlflow-tracking.md) sayfasındadır. Ayrılmış pencere [bölme](../04-veri/bolme.md) kaydındaki kesim tarihidir. Elli denemelik laboratuvar [lab](lab.md) dosyasındadır.

## Uygulama

Çalışma, maksimize yönde ve ortanca budama ile açılır. Her deneme, kesim kimliğini parametre diye görür.

=== "Yerel"

    ```python
    import optuna


    def uzay(trial: optuna.Trial) -> dict[str, int]:
        return {"derinlik": trial.suggest_int("derinlik", 2, 8)}


    def calisma_ac() -> optuna.Study:
        return optuna.create_study(
            direction="maximize",
            study_name="dolandiricilik-derinlik",
            pruner=optuna.pruners.MedianPruner(n_warmup_steps=5),
        )
    ```

=== "Kayıt"

    ```yaml
    arama:
      ad: dolandiricilik-derinlik
      deneme: 50
      yon: maximize
      kesim: "2026-10-01"
      birincil: f1
    ```

`n_trials` laboratuvarda 50'dir. Kesim dizesi her denemenin MLflow parametresine yazılır. Budanan denemenin durumu kayıttan silinmez. Şampiyon, bu elli denemenin skoruyla değil, kesimden sonraki pencerede doğrulanır.

!!! warning "Sık yapılan hata"

    Arama skorunu şampiyonun nihai skoru ilan etmek, seçimin gördüğü kümenin üstünde ölçüm yapar.

    Budanan denemeleri kayda yazmamak, neden o bölgenin terk edildiğini siler.

!!! tip "Bulutta yapmak"

    Dağıtık bir arama, aynı çalışma adını ve aynı kesim kimliğini taşır. Ray Tune kullanılıyorsa her işçinin kaydı aynı sunucuya gider. İşçi başına ayrı bir yerel klasör, ekip kaydı değildir.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Her deneme bir çalıştırma kimliği ve kesim parametresi taşıyor.
- [ ] Budanan denemeler kayıtta duruyor.
- [ ] Şampiyon, arama penceresinin dışında bir kez daha ölçülüyor.

## Daha fazlası

- [Optuna belgesi](https://optuna.readthedocs.io/)
- [Ray Tune belgesi](https://docs.ray.io/en/latest/tune/index.html)
