---
title: "Modül 16 — GPU ve FinOps"
description: "GPU kümesini kuyruk, dağıtık eğitim, checkpoint ve maliyet disipliniyle işletmenin çerçevesini kurar."
tags: [gpu, finops, egitim]
level: ileri
duration: 35 dk
---

# Modül 16 — GPU ve FinOps

!!! abstract "Bu bölümde"

- Kart saatini kuyruk, paylaşım ve ara kayıt disipliniyle bağlarsınız.
- Dağıtık eğitimin bellek ve iletişim seçeneklerini ayırırsınız.
- Boşta kart, kesinti ve maliyet raporunu aynı operasyon diline oturtursunuz.

## Neden

Bir sıralama modeli ekibi sekiz kartlık düğümü haftalık pencereyle adına ayırttı. Eğitim betiği ikinci gece yeni parça dosyasını beklerken durdu. Pod ayakta kaldı, kart ayrılmış göründü, akış çok işlemcisi ise boşta oturdu. Sabah panosu yeşildi. Finans kaydı, düğümün açık kaldığı bütün pencereyi bu projeye yazdı. Ekip, duran adımın numarasını, kartı tutan etiketi ve kaydın hangi depoda durduğunu aynı bakışta gösteremedi.

Aynı gün ikinci ekip iki kart istedi. Kuyruk olmadığı için istek düğümde bekledi. Birinci iş elle silinince ara kayıt da gitti ve yeni koşu sıfırıncı adımdan açıldı. Modül bu sahneyi üç gözleme bağlar. İş, kuyruk kapısından geçince kaynağa oturur. Kesilen iş, son tutarlı ara kayıttan devam eder. Maliyet raporu kart saatini ekip ve proje etiketine böler. Üç gözlem bir arada durunca küme için kapasite planı tamamdır.

## Kavram

GPU, grafik işlemci birimidir. Bu modülde ekran sürmek için durmaz. Eğitimde büyük matris çarpımını üstlenen hızlandırıcıdır. Belleği kartın üzerindedir ve CPU belleğinden ayrı bir havuzdur. İş, kartı süreç boyunca kendine ayırır. Ayrılmış kart o an hesap yapmasa da kapasiteyi tutar. FinOps, harcamayı sahiplik, bütçe ve iyileştirme döngüsüyle yöneten disiplindir. Fatura satırı ile pod etiketi aynı ekip kimliğini taşıyınca harcama okunur.

Sıra kasıtlıdır. Önce sürücü, CUDA çalışma zamanı, bellek hiyerarşisi, MIG ve zaman dilimleme gelir. CUDA, NVIDIA kartında genel hesaplama platformudur. MIG, Multi-Instance GPU kısaltmasıdır ve tek kartı donanım düzeyinde yalıtılmış örneklere böler. Zaman dilimleme, kartı süreçler arasında sırayla paylaştırır. Ardından Kubernetes kartı düğümde ilan eder. Leke ve düğüm seçici, hangi işin o düğüme oturacağını sınırlar. Kuyruk, ekiplerin aynı kotayı çete halinde, öncelikle ve adil payla kullanmasını düzenler.

Dağıtık eğitim, modeli kartlara bölmenin yollarını ayırır. Veri paraleli aynı modeli kopyalar. FSDP ve ZeRO eğitim durumunu parçalar. Tensor paraleli katmanı böler. Boru hattı paraleli katmanları aşamalara dizer. Checkpoint, kesilen işin kaldığı adımı dayanıklı depoya yazar. Verimlilik sayfası boş bekleyişi kısaltır. İzleme, kullanım ile boşta kalmayı ayırır. FinOps sayfası etiket, alarm, rezervasyon, kesilebilir spot ve ölçeği sıfıra indirmeyi işler. Sürdürülebilirlik enerji kaydını ve bölge seçimini ekler. Son sayfa genel bulut, özel GPU bulutu ve kendi veri merkezi arasında nitel bir rehberdir. Tutar, sağlayıcının tarifesinde kalır. Karar, talep deseni, verinin durduğu yer ve işletme yeteneği üzerinden kurulur.

Laboratuvar bulut hesabı istemez. Küçük bir Kubernetes kümesinde Kueue manifestosu kuyruğu simüle eder. PyTorch varsa CPU üzerinde gloo arka ucuyla iki süreçlik bir adım ve checkpoint devamı koşar. PyTorch yoksa depodaki ortalama fonksiyonu aynı azaltma sözleşmesini tek süreçte gösterir. OpenCost raporu isteğe bağlıdır. Kontrol listesi, işin kuyruktan çıktığını, kesilen işin kayıttan sürdüğünü ve maliyet raporunun üretildiğini arar.

```mermaid
flowchart LR
  A["Kart ve sürücü"] --> B["Küme ilanı"]
  B --> C["İş kuyruğu"]
  C --> D["Dağıtık eğitim"]
  D --> E["Ara kayıt"]
  E --> F["Verimlilik"]
  F --> G["İzleme"]
  G --> H["Maliyet ve bölge"]
```

Nasıl okunur? Soldan sağa ok, kartın önce kümede ilan edildiğini, sonra kuyruktan eğitime çıktığını ve ara kaydın maliyet halkasına bağlandığını gösterir. Halkanın son adımı, boşta kalan kapasitenin de bir operasyon sinyali olduğunu hatırlatır.

![Modül 16 GPU ve FinOps kapak görseli](../assets/svg/s16-banner.svg)

*Şekil. Modül, kuyruk, paralel eğitim ve maliyet kaydını aynı işletme dilinde toplar.*

![Modül 16'nın kurs haritasındaki yeri](../assets/svg/s16-konum.svg)

*Şekil. GPU ve FinOps, platform modüllerinden sonra gelen ileri işletme halkasıdır.*

![Eğitim adımında GPU bellek payları](../assets/svg/s16-1-gpu-bellek.svg)

*Şekil. Parametre, gradyan, optimizer ve aktivasyon kavramsal paylarla durur. Pay modele göre kayar.*

## Uygulama

Aşağıdaki iskelet, eğitim işinin kart isteğini, ekip etiketini ve kayıt niyetini aynı yerde tutar. Yerel örnek, düğümde nvidia-smi varsa kartı, yoksa CPU yolunu yazar. Kubernetes örneği limiti ve etiketi ilan eder. Bulut örneği aynı etiketi maliyet aracına taşır ve birimi kart-saat olarak bırakır. Tutar, kümenin fiyat modelinden okunur. Sürüm pinlerini kursun sürüm tablosundan alın.

=== "Yerel"

    ```python
    import shutil
    import subprocess


    def kart_var() -> bool:
        if shutil.which("nvidia-smi") is None:
            return False
        result = subprocess.run(
            ["nvidia-smi", "-L"],
            capture_output=True,
            text=True,
            check=False,
        )
        return result.returncode == 0 and bool(result.stdout.strip())


    print("gpu" if kart_var() else "cpu")
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: Pod
    metadata:
      name: siralama-egitim
      labels:
        team: siralama
        project: ranker
        env: prod
    spec:
      restartPolicy: Never
      containers:
        - name: train
          image: egitim:local
          resources:
            limits:
              nvidia.com/gpu: "1"
    ```

=== "Bulut"

    ```yaml
    allocation:
      group_by:
        - team
        - project
        - queue
      unit: gpu_hour
      tariff: external
    ```


!!! warning "Sık yapılan hata"

- Kartı düğüme takıp kuyruk kurmamak. Her iş düğümü doğrudan isterse öncelik ve adil pay bozulur.
- Podun yeşil olmasını eğitimin ilerlediği anlamına almak. Boşta akış çok işlemcisi ve duran adım sayacı ayrı sinyallerdir.

!!! tip "Bulutta yapmak"

Yönetilen GPU düğüm havuzunda leke, etiket ve isim şablonunu yereldeki küme ile aynı tutun. Bütçe alarmını ekip etiketine bağlayın. Birim bedeli sağlayıcının güncel tarifesinden okuyun ve bu depoya kopyalamayın. Sürücü ile CUDA eşlemesini sürüm tablosundan doğrulayın.

## Kontrol

- [ ] Üç tamamlanma gözlemini kendi cümlemle yazdım.
- [ ] Boşta kart ile dolu kartı aynı maliyet cümlesinde eritmiyorum.
- [ ] Laboratuvar ağacını ve kontrol listesini modülün geri kalanıyla eşledim.

## Daha fazlası

- [NVIDIA CUDA belgesi](https://docs.nvidia.com/cuda/)
- [FinOps çerçevesi](https://www.finops.org/framework/)
- [GPU temelleri](gpu-temeller.md)
- [Lab ağacı](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/16-gpu)
