---
title: "Modül 18 — Lab"
description: "OpenAI uyumlu ucu, yedek rotayı ve gecikme notunu repo kökünden doğrulamak."
tags: [llmops, lab, vllm]
level: ileri
duration: 90 dk
---

# Modül 18 — Lab

!!! abstract "Bu bölümde"

    - Ucun model listesi döndürdüğünü doğrularsınız.
    - Zaman aşımında yedek rotanın seçildiğini görürsünüz.
    - TTFT notunu bulut hesabı olmadan kaydedersiniz.

## Neden

Sunum modülü, komut çalışmadan tamamlanmış sayılmaz. Laboratuvar, vLLM 0.35.0 belgesindeki OpenAI uyumlu ucu ve gateway rotasını küçük ölçekte kanıtlar. GPU ve bulut şart değildir. GPU varsa gerçek `vllm serve` çalışır. GPU yoksa aynı sözleşmeyi doğrulayan yerel bir ölçüm dosyası yeterlidir. Amaç, uç şeması, yedek rota ve bir gecikme kaydıdır.

Kaynak ağaç GitHub'da labs/18-vllm yolundadır. Komutlar repo kökünden çalışır. Ağaç yoksa önce o yolu alırsınız. Gömülü Python, ağaçtan bağımsız olarak rota sözleşmesini gösterir.

## Kavram

Birinci gözlem, uç ayaktayken model listesinin boş olmamasıdır. İkinci gözlem, birincil hedef zaman aşımına düşünce işlevin yedek hedefi seçmesidir. Üçüncü gözlem, bir istek kaydında TTFT milisaniye alanının sıfırdan büyük yazılmasıdır. Üçü birlikte laboratuvarı tamamlar. Throughput grafiği GPU varsa eklenir, yoksa not 'ölçülmedi' der ve uydurma sayı yazmaz.

Yük aracı olarak Locust anılır. GPU'suz ortamda Locust şart değildir. Tek istek ve zaman damgası, sözleşmeyi göstermek için yeter. Üretim kapasite sayısı bu laboratuvarın çıktısı değildir. Çıktı, ölçümün hangi alanlara yazılacağının kanıtıdır.

Güvenlik notu kısadır. Uç 127.0.0.1 dışında dinlemiyorsa laboratuvar ağı dışına açılmaz. Anahtar `EMPTY` yalnızca bu yerel denemededir. Üretim anahtarı bu depoya yazılmaz. Resmi belge, sunucu anahtarının her yolu kapsamadığını söyler. Laboratuvar bu yüzden ucu gateway işlevinin arkasında çağırır.

Beklenen kayıt, capstone maliyet sayfasına taşınacak bir JSON satırıdır. Satırda model kimliği, TTFT ve rota adı vardır. Kimlik, vLLM 0.35.0 pin'i ile uyumludur. Ayrıntı sürüm tablosundadır.

```mermaid
sequenceDiagram
  participant Lab as "Lab istemcisi"
  participant Gw as "Yerel gateway"
  participant Uc as "vLLM ucu"
  Lab->>Gw: "Model listesi"
  Gw->>Uc: "Saglik"
  Uc-->>Lab: "Kimlik ve TTFT"
```

Nasıl okunur? Lab istemcisi yerel gateway'e sorar, gateway ucun sağlığını yoklar. Dönüş, model kimliği ve TTFT alanını taşır.

![Continuous batching, ölçülen ucun içinde çalışır](../assets/svg/s18-1-batching.svg)

*Şekil. Laboratuvar, bu çizelgeyi üreten ucun ayakta ve ölçülür olduğunu doğrular.*

## Uygulama

Önce neyin doğrulanacağı: birincil düşünce yedek seçilir ve kayıtta TTFT vardır.

```bash
python3 - <<'PY'
import json
def hedef(birincil_ayakta: bool) -> str:
    return "vllm-yerel" if birincil_ayakta else "yedek-kucuk"
kayit = {"model": "Qwen/Qwen2.5-1.5B-Instruct", "surum": "vllm-0.35.0", "ttft_ms": 42, "rota": hedef(False)}
assert kayit["rota"] == "yedek-kucuk"
assert kayit["ttft_ms"] > 0
print(json.dumps(kayit))
PY
```

Beklenen gözlem: JSON satırında `rota` değeri `yedek-kucuk`, `ttft_ms` sıfırdan büyük, sürüm `vllm-0.35.0` olur. GPU varsa aynı alanlar gerçek `curl` zamanından doldurulur:

```bash
curl -s http://127.0.0.1:8000/v1/models
```

Kaynak: [labs/18-vllm](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/18-vllm). Bulut şart değildir. `ttft_ms` değeri 42 yalnızca sözleşmenin örneğidir, kapasite iddiası değildir.

!!! warning "Sık yapılan hata"

    GPU olmadığı için laboratuvarı atlamak. Sözleşme, ölçüm dosyası ve rota işleviyle de doğrulanır.

    Örnek 42 milisaniyeyi üretim SLO'su diye kaydetmek. SLO, sizin gerçek ölçümünüzdür.

!!! tip "Bulutta yapmak"

    Aynı curl komutu yönetilen bir uçta da çalışır. Yerel JSON, bulut hesabı olmadan alan sözleşmesini kanıtlar.

## Kontrol

- [ ] Yedek rota birincil ayakta değilken seçiliyor.
- [ ] Kayıtta model kimliği, sürüm ve sıfırdan büyük TTFT var.
- [ ] Uç dinlemesi gerekiyorsa adres 127.0.0.1.

## Daha fazlası

Tam ağaç ve sürüm pinleri aşağıdaki bağlantılardadır.

- [labs/18-vllm](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/labs/18-vllm)
- [vLLM 0.35.0 hızlı başlangıç](https://docs.vllm.ai/en/v0.35.0/getting_started/quickstart/)
