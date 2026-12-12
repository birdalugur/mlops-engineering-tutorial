---
title: "Modül 15.5 — Geliştirme ortamları"
description: "JupyterHub, Kubeflow not defteri, Codespaces ve uzak hızlandırıcıda oturumun durumunu kayda bağlar."
tags: [not-defteri, oturum, hızlandırıcı]
level: ileri
duration: 25 dk
---

# Modül 15.5 — Geliştirme ortamları

!!! abstract "Bu bölümde"

- Not defteri sunucusu, küme not defteri ve uzak geliştirme ortamını ayırırsınız.
- Oturumun boşta, açık, hızlandırıcılı ve kaydedilmiş hallerini izlersiniz.
- Hızlandırıcının kümede kaldığını, dizüstünün istemci olduğunu yazarsınız.

## Neden

Araştırmacı modeli dizüstünde eğitti. Aynı not defteri kümede açılınca çekirdek kütüphanesi farklıydı. Öğleden sonra oturum boş kaldığı için kapandı. Kaydedilmemiş hücre dizüstündeki kopyadaydı, kümedeki disk boştu. Ertesi gün eğitim yeniden başladı, rasgele tohum not edilmediği için skor tutmadı. Ortam, kişide kaldı. Platform, ortamı ürünün parçası yapmamıştı.

Geliştirme ortamı üç yüzeye ayrılır. JupyterHub, çok kullanıcılı not defteri sunucusudur. Her kişi için ayrı bir tek kullanıcı süreci açar. Kubeflow Notebooks, not defterini Kubernetes özel kaynağı olarak kümede çalıştırır. Codespaces, depoya bağlı uzak geliştirme ortamıdır. Tarayıcıdan veya yerel düzenleyiciden bağlanır. Üçünde de hızlandırıcı kümede veya uzak makinededir. Dizüstü istemcidir.

## Kavram

Oturumun durumu dörttür. Boşta, kimse çalıştırmıyordur. Oturum açık, profil seçilmiştir ve disk bağlıdır. Hızlandırıcı bağlı, kuyruk payı vermiştir. Kaydedildi, çalışma dizine yazılmıştır ve oturum kapanabilir. Boşta kalma süresi yazılmazsa hızlandırıcı akşama kadar dolu kalır. Süre yazılırsa kapanış önce kaydı ister. Kayıt, ev dizininin bir hacimde durması demektir.

İmaj, platformun onay listesinden gelir. Kişi imajın içine kalıcı paket kurarsa bir sonraki açılış o paketi unutur. Kalıcı araç, deponun kilit dosyasındadır. Kilit dosyası, sürüm tablosundaki pinlerle dolar. Bu sayfa pin numarası yazmaz. Onaylı imaj, güvenlik taramasından geçmiş tabandır. Kişisel taban, komşunun kümesine sürüklenmez.

Uzak hızlandırıcı bir kota nesnesidir. Not defteri bir hızlandırıcı istiyorsa kiracı tavanından düşer. İstemiyorsa işlemci profili açılır. Profil menüsü iki seçenekle başlar. Az seçenek, altın yolu korur. Gelişmiş profil, katalogda sapma olarak işaretlenir. Codespaces gibi depo bağlı ortamda da aynı kural geçerlidir. Depo yoksa oturum kişisel diskte kaybolur.

İlk saat deneyimi şunu gösterir. Kişi portaldan profili seçer, depo açılır, çekirdek hazırdır, deney dizini bağlıdır. Çekirdek gecikirse geliştirici deneyimi metriği bozulur. Bu süre, benimseme sayfasındaki ilk eğitim süresinin içindedir. Ortam sayfası o sürenin ön yarısını kısaltır. Profil adları katalogda sabit durur. Kişi serbest imaj adı yazmaz. Hacim dolunca oturum yeni dosya yazamaz. Doluluk, kota panosunda kiracı bazında görünür.

```mermaid
stateDiagram-v2
  state "Boşta" as Bosta
  state "Oturum açık" as Oturum
  state "GPU bağlı" as GpuBagli
  state "Kaydedildi" as Kayit
  [*] --> Bosta
  Bosta --> Oturum: profil seçildi
  Oturum --> GpuBagli: kuyruk verdi
  GpuBagli --> Oturum: iş bitti
  Oturum --> Kayit: çalışma yazıldı
  Kayit --> Bosta: oturum kapandı
```

Nasıl okunur? Durumlar boştadan oturuma, kuyruk verince hızlandırıcıya, iş bitince yine oturuma döner. Kayıt düğümü, kapanıştan önce çalışmanın diske yazıldığını söyler.

![Ortam olgunluğunun self-service ve belgeler eksenindeki yeri](../assets/svg/s15-3-platform-radar.svg)

*Şekil. Kendi kendine hizmet ve belgeler zayıfsa oturum kişiye özel kalır. Radar o ekseni görünür kılar.*

## Uygulama

Yerel fonksiyon kullanıcı, hızlandırıcı adedi ve süre için oturum isteğini doğrular. Kubernetes örneği not defteri özel kaynağına onaylı imaj ve tek hızlandırıcı sınırı koyar. Bulut örneği boş kalınca kapanan uzak ortamı tarif eder. Ürün sürümü ve saatlik fiyat yoktur.

=== "Yerel"

    ```python
    def oturum(kullanici: str, gpu: int, sure_dakika: int) -> dict[str, int | str]:
        if not kullanici:
            raise ValueError("kullanici zorunlu")
        if gpu < 0:
            raise ValueError("gpu negatif olamaz")
        if sure_dakika <= 0:
            raise ValueError("sure pozitif olmali")
        return {"kullanici": kullanici, "gpu": gpu, "sure_dakika": sure_dakika}
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: kubeflow.org/v1
    kind: Notebook
    metadata:
      name: risk-gelistirici
      namespace: skor-ekibi
    spec:
      template:
        spec:
          containers:
            - name: notebook
              image: registry.local/notebook:onayli
              resources:
                requests:
                  cpu: "1"
                  memory: 2Gi
                limits:
                  nvidia.com/gpu: "1"
    ```

=== "Bulut"

    ```yaml
    ortam: uzak-gelistirme
    gpu: false
    bos_kalinca: kapat
    imaj: onayli-liste
    depo: skor-servisi
    ```


!!! warning "Sık yapılan hata"

- Tek kopyası açık oturumda duran çalışmayı kaydetmeden hızlandırıcıyı boşta bırakmak.
- Onay listesi dışından imaj çekip o imajı komşu kiracının düğümünde çalıştırmak.

!!! tip "Bulutta yapmak"

Yönetilen not defteri ve uzak geliştirme hizmetinde imajı onay listesinden seçin. Boşta kalma süresini kiracı kotasıyla birlikte yazın. Ev dizinini kalıcı hacme bağlayın. Hızlandırıcı istemeyen profili varsayılan yapın.

## Kontrol

- [ ] Boşta, açık, hızlandırıcılı ve kaydedilmiş durumlarını sırayla yazdım.
- [ ] İmajın onay listesinden geldiğini ve paketin kilit dosyasında durduğunu ayırdım.
- [ ] Hızlandırıcı isteğini kiracı kotasından düşen bir kayıt olarak ekledim.

## Daha fazlası

- [JupyterHub belgesi](https://jupyterhub.readthedocs.io/en/stable/)
- [Kubeflow Notebooks](https://www.kubeflow.org/docs/components/notebooks/)
- [GitHub Codespaces](https://docs.github.com/en/codespaces/overview)
- [Platform API](platform-api.md)
