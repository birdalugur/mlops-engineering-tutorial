---
title: "Modül 02.5 — Linux ve ağ"
description: "Süreç, port, DNS ve günlük araçlarıyla eğitim işinin makineye nasıl bağlandığını gösterir."
tags: [linux, ag, systemd, shell]
level: temel
duration: "25 dk"
---

# Modül 02.5 — Linux ve ağ

!!! abstract "Bu bölümde"

    - Eğitim sürecinin ayakta görünüp nesne deposuna neden ulaşamadığını bir ağ sahnesinde izlersiniz.
    - Süreç, servis, port, ad çözümleme ve günlük okumanın birbirine nasıl bağlandığını öğrenirsiniz.
    - curl ve jq ile sağlık ucunu ve yapılandırma cevabını komut satırından doğrularsınız.

## Neden

Eğitim konteyneri çalışıyor görünür, skor yazılmaz. Günlükte `Temporary failure in name resolution` satırı vardır. Geliştirici kodu yeniden derler. Asıl kopukluk, işin DNS sunucusunu görmemesi ve nesne deposu uç noktasının yanlış porta bağlanmasıdır. Süreç yaşıyordur; bağımlı servis erişilebilir değildir.

Makine ve ağ okuryazarlığı, bu sınıf arızayı kod değiştirmeye gitmeden ayırır. Hangi sürecin hangi kullanıcıyla çalıştığı, hangi portun dinlendiği, adın hangi adrese çözüldüğü ve sağlık ucunun ne döndüğü birkaç komutla görülür. Eğitim işi ancak bu cevaplar yeşilken başlar.

## Kavram

Süreç, çalışan programın işletim sistemindeki kimliğidir. Her sürecin sahibi, çalışma dizini, ortam değişkenleri ve açık dosya uçları vardır. Eğitim işi bir süreç ağacıdır: üst süreç çocukları başlatır, çocuklar bitince çıkış kodu üst sürece döner. Çıkış kodu sıfırdan farklıysa iş başarısızdır; süreç listede bir süre daha görünse bile sonuç artefaktı yazılmamış sayılır.

Servis, sürecin kalıcı tanımıdır. Açılışta kalkması, çökünce yeniden denenmesi ve günlüklerinin toplanması bu tanıma yazılır. Elle açılan bir kabuk oturumu servis değildir. Oturum kapanınca süreç de gider. Eğitim sunucusu ve nesne deposu, makine yeniden açıldığında tanım üzerinden ayağa kalkar.

Ağ tarafında ad ve port ayrı sözleşmelerdir. Ad, bir uç noktanın kimliğidir ve bir adrese çözülür. Port, o adresteki hizmetin kapısıdır. Sağlık ucu, sürecin ayakta olduğunu ve bağımlılığının cevap verdiğini ayırır. Yalnız sürecin listede görünmesi, bağımlının erişilebilir olduğu anlamına gelmez.

Günlük, bu katmanların ortak kaydıdır. Yapılandırılmış bir satır, zaman, hizmet adı ve hata sınıfını taşır. Metin yığını tek başına filtrelenemez. Sorgu, hizmet adına ve hata sınıfına göre daraltılır. Uzak oturum, bu sorgunun makineye güvenli kanaldan gelmesini sağlar; parola, komut satırı tarihine düz yazılmaz.

```mermaid
flowchart LR
  A["Servis tanımı"] --> B["Süreç"]
  B --> C["Port dinleyicisi"]
  C --> D["Ad çözümleme"]
  D --> E["Sağlık ucu"]
  E --> F["Eğitim işi"]
```

**Nasıl okunur?** Ok, servis tanımının süreci başlattığını, sürecin bir portta dinlediğini ve ad çözümlemesi ile sağlık ucundan geçtikten sonra eğitim işine izin verdiğini gösterir. Sağlık ucu yeşil değilse eğitim başlamaz.

![Modülün kurstaki yeri](../assets/svg/s02-konum.svg)

*Şekil. Linux ve ağ, konteyner ile çok servisli ortamın hemen öncesinde duran işletim katmanıdır.*


Bu sayfadaki komutlar `systemctl`, `ss`, `curl` ve `jq` üzerinedir. Aynı sağlık ucu, [Docker Compose](compose.md) ile kalkan deney sunucusunda da sorulur. Servis kullanıcısının ayrıcalıksız olması, [12-Factor ve sırlar](oniki-faktor.md) sayfasındaki çalışma anı sırrı ile birleşir.

## Uygulama

Sağlık ucu, süreç ayakta olsa bile bağımlı depo cevap vermiyorsa 503 döner. Sorgu, gövdedeki hazır alanını okur.

=== "Yerel"

    ```python
    import json
    from http.server import BaseHTTPRequestHandler, HTTPServer


    class Saglik(BaseHTTPRequestHandler):
        hazir = True

        def do_GET(self) -> None:
            if self.path != "/healthz":
                self.send_response(404)
                self.end_headers()
                return
            kod = 200 if Saglik.hazir else 503
            govde = json.dumps({"hazir": Saglik.hazir}).encode()
            self.send_response(kod)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(govde)))
            self.end_headers()
            self.wfile.write(govde)

        def log_message(self, fmt: str, *args: object) -> None:
            return
    ```

=== "Komut"

    ```bash
    ss -ltnp | awk 'NR==1 || /:5000/'
    curl -fsS http://127.0.0.1:5000/healthz | jq -e '.hazir == true'
    getent hosts mlflow
    ```

`jq -e` sıfırdan farklı çıkarsa sağlık gövdesi hazır değildir ve eğitim komutu başlatılmaz. `getent` adın çözüldüğünü, `ss` ise sürecin doğru portta dinlediğini gösterir. Üçü birlikte yeşil olmadan skor üretmeye geçilmez.

!!! warning "Sık yapılan hata"

    Sürecin listede görünmesini sağlıklı sanmak, DNS veya port kopukken eğitimi başlatır. İş, saatler sonra boş artefaktla biter.

    Parolayı `ssh` komutunun içine yazmak, kabuk tarihine ve süreç listesine sırrı düşürür. Kimlik, ajan veya kısa ömürlü bir anahtar dosyasıyla taşınır.

!!! tip "Bulutta yapmak"

    Yönetilen kümede aynı sorular farklı adlarla sorulur: işin durumu, hazırlık uç noktası, servis adı ve ağ ilkesi. Yerelde `curl` ile gördüğünüz gövde, kümede hazırlık sondasının beklediği gövde ile aynı sözleşmeyi taşır. Ad çözülmüyorsa önce servis adını ve ağ ilkesini, sonra uygulama kodunu okuyun.

## Kontrol

Aşağıdaki maddeler, bu sayfanın tamamlandığını gösteren gözlemlerdir.

- [ ] Sağlık ucu, bağımlı depo cevap vermiyorsa 503 ve `hazir: false` dönüyor.
- [ ] Dinlenen port ve çözülen ad, eğitim başlamadan komutla doğrulanıyor.
- [ ] Uzak oturum parolayı komut satırına yazmadan açılıyor.

## Daha fazlası

- [systemd servis belgesi](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html)
- [curl kılavuzu](https://curl.se/docs/manpage.html)
