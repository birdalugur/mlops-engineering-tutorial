---
title: "Modül 14.1 — Tehdit modeli"
description: "Veri zehirleme, model hırsızlığı, üyelik çıkarımı, hasmane girdi, tedarik ve istem enjeksiyonunu etki ve kontrolle yazar."
tags: [tehdit, model, guvenlik]
level: ileri
duration: 25 dk
---

# Modül 14.1 — Tehdit modeli

!!! abstract "Bu bölümde"

- Tehdit satırını varlık, etki ve kontrol olarak kurarsınız.
- Zehirleme, hırsızlık, üyelik çıkarımı ve hasmane girdinin iş sonucunu ayırırsınız.
- Tedarik ile istem enjeksiyonunu sonraki kapılara etki cümlesiyle bağlarsınız.

## Neden

Bir sağlık demosu, gelen kaydın ham güven skorunu ekrana basıyordu. Bir kişi, kendi eski raporuna çok benzeyen metinle yüksek skor görünce kaydının eğitim kümesinde olduğunu düşündü ve yazılı şikayet bıraktı. Ekip o hafta hesabın içini çözmedi. Gördüğü şey, yayımlanan çıktının bir kişiyi işaret edecek kadar dar olduğuydu. Aynı çeyrekte bir tüccar grubunun onay oranı, tedarikçinin gönderdiği etiket dosyasından sonra sistematik kaydı. İki olay da üretimde kırıldı. Biri gizlilik şikayetiydi, diğeri kararın bozulmasıydı.

Tehdit modeli bu olayları satıra çevirir. Satırda varlık, etki ve kontrol durur. Etki, kimin zarar gördüğünü ve hangi kararın bozulduğunu söyler. Kontrol, o etkiyi daraltan kapının adıdır. Kapı erişim, çıktının sadeleştirilmesi, veri kaynağı kaydı, imza veya insan incelemesi olabilir. Kanıtı yazılmamış satır bir başlık olarak kalır. Satır, kapının sahibini ve kanıtın yolunu taşır.

## Kavram

Veri zehirleme, eğitim kümesine veya etiketlere sonradan müdahale edilmesidir. Etki, modelin belirli bir koşulda sistematik olarak yanlış öğrenmesidir. Tüccar kayması bu etkinin iş sonucudur. Kontrol, kümenin kaynağını, etiketleyeni ve içerik özetini kayıt altına almaktır. Eğitim işi, sahibi ve özeti yazılmamış bir kümeyle başlamaz. Satır, kapının adını ve kanıtın yerini taşır. Kaynak kaydı tedarik sayfasındaki imzayla birleşir.

Model hırsızlığı, çok sayıda sorguyla karar yüzeyinin dışarıda yeniden kurulmasıdır. Etki, erişim kontrolünün ve emeğin kopya modelde erimesidir. Hız sınırı, kimlik doğrulama ve sorgu bütçesi bu yüzeyi daraltır. Bütçe, hizmet hesabına ve modele ayrı yazılır. Üyelik çıkarımı, bir kaydın eğitim kümesinde durup durmadığını model cevaplarından kestirme girişimidir. Etki, sağlık ve kredi gibi kayıtlarda gizlilik şikayetidir. Ham güven skorunun açık ekrana basılması bu yüzeyi büyütür. İlk kontrol, çıktıyı iş kararının gerektirdiği kadar sadeleştirmek ve demo ucunu kimlik arkasına almaktır.

Hasmane girdi, modele meşru görünen ve kararı değiştiren bir girdidir. Etki, dolandırıcılık veya güvenlik kararının ters dönmesidir. Girdi sınırları, düşük güvenli skorların kuyruğu ve sınırdaki insan incelemesi operasyon kontrolüdür. Kuyruğun sahibi ve süresi yazılır. Tedarik zinciri, bağımlılığın, imajın veya model dosyasının kümeden önce değiştirilmesidir. Etki, servisin başkasının kodu veya başkasının ağırlığıyla açılmasıdır. İstem enjeksiyonu, güvenilmeyen metnin model talimatının önüne geçmeye çalışmasıdır. Etki, istenmeyen araç çağrısı, başka bir kullanıcının verisinin cevaba karışması veya hatalı bir işlemdir. Kontrol, güvenilmeyen metni talimattan ayrı tutmak, araç listesini daraltmak ve hassas eylemde insan onayıdır. Ayrıntı dil modeli operasyonunun koruma katmanında sürer.

Kayıt, ekip toplantısında tek tablo olarak durur. Sütunlar varlık, etki, kontrol, sahip ve kanıt yoludur. Araç adı ancak kontrol sütununa düşünce yazılır. Tablo, sonraki sayfalardaki imza, rol, ağ ve gizlilik kapılarının giriş fihristidir. Fihrist dolmadan laboratuvar politikası bir araç gösterisine döner. Her satırın gözden geçirme tarihi tabloya yazılır, bu ders o tarihi uydurmaz.

```mermaid
flowchart TD
  A["Veri"] --> B["Zehirleme etkisi"]
  C["Model"] --> D["Hırsızlık ve üyelik"]
  E["Servis"] --> F["Tedarik etkisi"]
  G["Çıktı"] --> H["Hasmane girdi ve istem"]
  B --> I["Kontrol kaydı"]
  D --> I
  F --> I
  H --> I
```

Nasıl okunur? Dikey ok, dört yüzeyi kendi etki cümlesine indirir ve hepsini tek kontrol kaydında toplar. Kayıt, kapının adını ve kanıtın yerini taşır.

![Veriden çıktıya saldırı yüzeyi](../assets/svg/s14-1-saldiri.svg)

*Şekil. Veri, artefakt, imaj, araç ve çıkış ayrı güven sınırlarıdır. Her sınırın etkisi bu sayfada satır olur.*

## Uygulama

Aşağıdaki fonksiyon bir tehdit satırını ancak yüzey, etki ve kontrol doluyken kabul eder. Yerel betik küme istemez. Kubernetes örneği demo ucunu yalnızca api podundan açar. Bulut örneği sorgu bütçesini ve ham skorun kapalı olduğunu etiket olarak taşır. Betik bir kayıt doğrular.

=== "Yerel"

    ```python
    YUZ = {"veri", "model", "servis", "cikti"}


    def etki_kaydi(yuzey: str, etki: str, kontrol: str) -> dict:
        if yuzey not in YUZ:
            raise ValueError("yuzey veri, model, servis veya cikti olmali")
        if len(etki.strip()) < 12 or len(kontrol.strip()) < 12:
            raise ValueError("etki ve kontrol acik yazilmali")
        return {"yuzey": yuzey, "etki": etki.strip(), "kontrol": kontrol.strip()}


    if __name__ == "__main__":
        kayit = etki_kaydi(
            "cikti",
            "ham skor kisiyi isaret ediyor",
            "ciktiyi sadelestir ve ucu kimlige al",
        )
        assert kayit["yuzey"] == "cikti"
        print(kayit["yuzey"])
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: networking.k8s.io/v1
    kind: NetworkPolicy
    metadata:
      name: demo-yalnizca-api
      namespace: ml-skor
    spec:
      podSelector:
        matchLabels:
          app: demo
      policyTypes: ["Ingress"]
      ingress:
        - from:
            - podSelector:
                matchLabels:
                  app: api
          ports:
            - protocol: TCP
              port: 8080
    ```

=== "Bulut"

    ```yaml
    model: skor
    auth: required
    raw_score_public: false
    query_budget_per_identity: limited
    owner: risk
    ```


!!! warning "Sık yapılan hata"

- Araç adlarını alt alta dizip etki cümlesini boş bırakmak. Satır, kimin zarar gördüğünü söylemeden kapanmaz.
- Demo ucunda ham güven skorunu kimliksiz yayımlamak. Dar çıktı, üyelik şikayetinin ham maddesidir.

!!! tip "Bulutta yapmak"

Yönetilen ağ geçidi hız sınırını ve kimliği hazır verir. Tehdit satırındaki sahip, bütçe ve kanıt yolu yine sizin kaydınızdadır. Güvenilmeyen kullanıcı metnini talimat alanından ayrı bir alanda tutun. Hassas araç çağrısını insan onayına bağlayın. Kayıt tablosunun adresi koşum notunda durur.

## Kontrol

- [ ] Dört yüzey için etki ve kontrol cümlesi yazdım.
- [ ] Ham skorun açık demo ucunda durmayacağını not ettim.
- [ ] İstem enjeksiyonunu etki, dar araç listesi ve insan onayı olarak yazdım.

## Daha fazlası

- [OWASP makine öğrenmesi güvenliği](https://owasp.org/www-project-machine-learning-security-top-10/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [Tedarik zinciri](tedarik-zinciri.md)
- [Ağ ve çalışma zamanı](ag-runtime.md)
