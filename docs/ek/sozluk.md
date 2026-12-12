---
title: "Ek-A — Sözlük"
description: "Türkçe açıklamalı MLOps ve LLMOps terimleri."
tags: [sozluk]
level: giris
duration: "sürekli"
---

# Sözlük

Terimler alfabetik değildir, öğrenme sırasına yakındır. İngilizce ad korunur. Açıklama, ilk karşılaştığında sayfadaki cümlenin kısa halidir. Hukuki terimler çerçevedir, tavsiye değildir.

!!! abstract "Bu bölümde"
    - Yüz elliye yakın terimin tek cümlelik karşılığı
    - Kısaltmaların açılımı
    - Aynı kavramın iki adla dağılmaması

## Neden

Aynı depoda bir sayfa "kayıt defteri", diğeri "model registry" deyince arama ikiye bölünür. Sözlük, yerleşik endüstri adını sabitler ve Türkçe açıklamayı yanına koyar. Yeni terim eklemek, sayfada serbest çağrışım yapmak değildir. Önce buraya bir satır gelir.

## Kavram

Kısa açıklama tanımın tamamı değildir. SLO'nun nasıl yazıldığı izleme modülündedir. Feature Store'un neden gerektiği beşinci modüldedir. Sözlük, o sayfaya girmeden terimi tanımanı sağlar.

```mermaid
flowchart LR
  A["Terim"] --> B["Turkce aciklama"]
  B --> C["Modül sayfasi"]
```

Nasıl okunur? Sözlük kapıdır. Uygulama, modül sayfasındadır.

![Kurs haritası](../assets/svg/s00-1-kurs-haritasi.svg)

*Şekil. Terimler bu hatlar üzerinde dağılır. Sözlük hepsini tek listede tutar.*

## Terimler

| Terim | Açıklama |
| --- | --- |
| A/B test | Trafiği iki sürüme bölüp iş metriğini istatistikle karşılaştırma. |
| ADR | Architecture Decision Record. Bir mimari kararın bağlamı, seçimi ve sonucu. |
| Alias | Model Registry'de champion veya challenger gibi hareket eden sürüm adı. |
| Airflow | DAG tabanlı iş orkestratörü. Bu kursta birincil zamanlayıcı. |
| Argo CD | Kümenin istenen durumunu Git'ten çekerek uygulayan GitOps denetleyicisi. |
| Artifact | Eğitim veya hat sonunda saklanan dosya: model, metrik, rapor. |
| Autoscaling | Yüke göre replika veya düğüm sayısını değiştirme. |
| Backfill | Geçmiş bir tarih aralığını aynı hatla yeniden işlemek. |
| Baseline | Karşılaştırmanın başladığı basit model veya kural. |
| Batch inference | Tahminlerin toplu iş olarak üretilip depoya yazılması. |
| Blue-green | İki tam ortam arasında trafiği keserek yayınlama. |
| Canary Deployment | Trafiğin küçük bir payını yeni sürüme verip metrik bozulursa geri alma. |
| CDC | Change Data Capture. Kaynaktaki satır değişikliğini olay olarak taşıma. |
| Champion | Üretimde kabul edilen model alias'ı. |
| Challenger | Champion ile yarışan, henüz tam trafiği almayan aday. |
| CI | Continuous Integration. Kod, veri veya duman eğitiminin birleşmeden önce test edilmesi. |
| CD | Continuous Delivery veya Deployment. Kabul edilen sürümün servise alınması. |
| CT | Continuous Training. Veri veya sinyal gelince modelin yeniden eğitilmesi. |
| CM | Continuous Monitoring. Servis ve model sağlığının sürekli izlenmesi. |
| Circuit breaker | Hata birikince çağrıyı kesip yedek yola düşüren koruma. |
| Concept drift | Girdi ile etiket ilişkisinin zamanla değişmesi. |
| Data drift | Girdi dağılımının eğitim penceresinden kayması. |
| Label drift | Etiket dağılımının değişmesi. |
| Prediction drift | Model çıktı dağılımının kayması. |
| Cosign | Sigstore ailesinden imaj ve artefakt imzalama aracı. |
| DAG | Directed Acyclic Graph. Döngüsüz görev grafı. |
| Dagster | Yazılım tanımlı varlıklar üzerine kurulu orkestratör. |
| Data contract | Üretici ve tüketici arasında şema, tazelik ve sahiplik sözleşmesi. |
| DVC | Data Version Control. Veri ve hat sürümünü Git ile birlikte tutan araç. |
| Devcontainer | Geliştirme ortamını konteyner tanımıyla sabitleyen düzen. |
| DPIA | Data Protection Impact Assessment. Yüksek riskli kişisel veri işi için etki değerlendirmesi. |
| Drift | Veri, kavram veya tahmin dağılımının referanstan ayrılması. |
| Embedding | Nesneyi yoğun bir vektöre çeviren temsil. |
| Eval | LLM veya RAG sisteminde sabit bir sette ölçülen kalite kapısı. |
| Evidently | Veri kalitesi, drift ve model raporu üreten açık kütüphane. |
| Feature Store | Özelliğin offline eğitimi ve online servisi için tek tanım ve mağaza. |
| Feast | Açık kaynak Feature Store. Bu kurstaki birincil uygulama. |
| FinOps | Bulut ve GPU maliyetini sahiplik, bütçe ve kullanım ile yönetme. |
| FSDP | Fully Sharded Data Parallel. Model durumunu GPU'lara bölen eğitim yöntemi. |
| Gateway API | Kubernetes'te trafiği yönetmek için Ingress'in ardılı olan API. |
| GDPR | Avrupa Birliği Genel Veri Koruma Tüzüğü. |
| GitOps | Kümenin istenen durumunun Git'te durması ve kümenin onu çekmesi. |
| Golden set | Regresyon için saklanan, sürümlenen değerlendirme örnekleri. |
| Guardrails | LLM girdi ve çıktısını politika, şema ve güvenlik kurallarıyla sınırlama. |
| GPU | Grafik işlemcisi. Eğitim ve LLM çıkarımında kullanılan hızlandırıcı. |
| HPA | Horizontal Pod Autoscaler. CPU veya özel metrikle pod sayısını artırma. |
| Helm | Kubernetes paket yöneticisi. |
| Idempotency | Aynı işi iki kez çalıştırınca sonucun değişmemesi. |
| Inference | Eğitilmiş modelle tahmin üretme. |
| IRSA | IAM Roles for Service Accounts. AWS'te pod'a kısa ömürlü kimlik verme. |
| KEDA | Olay ve kuyruk metrikleriyle Kubernetes ölçekleme. |
| kind | Kubernetes in Docker. Yerel küme aracı. |
| KServe | Kubernetes üzerinde model servis etme platformu. |
| Kueue | Kubernetes iş kuyruğu ve kota sistemi. |
| KV cache | LLM çözümünde anahtar ve değer tensörlerinin yeniden hesaplanmaması için tutulan bellek. |
| KVKK | Türkiye Kişisel Verilerin Korunması Kanunu. |
| Kyverno | Kubernetes politika motoru. |
| Lineage | Veri, kod, özellik ve model arasındaki izlenebilir bağ. |
| LLM | Large Language Model. Geniş dil modeli. |
| LLMOps | LLM uygulamalarının sürüm, eval, maliyet ve servis disiplini. |
| LoRA | Low-Rank Adaptation. Taban ağırlığı dondurup küçük matrislerle uyarlama. |
| MLflow | Deney, model kaydı ve iz için açık platform. |
| Model Card | Modelin amacı, verisi, metriği, sınırı ve sahibini anlatan belge. |
| Model Registry | Model sürümlerinin alias, onay ve artefaktla durduğu kayıt. |
| MTTR | Mean Time To Restore. Bozulmadan geri almaya kadar geçen süre. |
| Namespace | Kubernetes'te ad ve kota yalıtımı. |
| ONNX | Modelleri çalışma zamanları arasında taşımak için açık format. |
| Online store | Feature Store'un düşük gecikmeli okuma tarafı. |
| Offline store | Feature Store'un eğitim ve geçmiş birleşim tarafı. |
| OPA | Open Policy Agent. Politika kararlarını kod olarak çalıştırma. |
| OpenTelemetry | Metrik, log ve iz için satıcıdan bağımsız telemetri standardı. |
| Orchestration | Görevlerin sırası, yeniden denemesi ve zamanlaması. |
| p95 | İsteklerin yüzde doksan beşinin altında kaldığı gecikme. |
| PDB | Pod Disruption Budget. Gönüllü kesintide ayakta kalacak pod sayısı. |
| PII | Personally Identifiable Information. Kişiyi belirleyen veri. |
| PIPEDA | Kanada federal kişisel veri yasası. |
| Point-in-time | Özelliğin, olay anında bilinebilir haliyle birleştirilmesi. |
| Prefect | Python fonksiyonlarını akışa çeviren orkestratör. |
| Prompt | LLM'e verilen yönerge. Bu kursta sürümlenen bir artefakttır. |
| PSI | Population Stability Index. İki dağılım arasındaki kaymanın özet sayısı. |
| QLoRA | Nicemlenmiş taban model üzerinde LoRA ile ince ayar. |
| RAG | Retrieval-Augmented Generation. Getirilen bağlama dayanarak cevap üretme. |
| RBAC | Role-Based Access Control. Rol tabanlı yetki. |
| RED | Rate, Errors, Duration. Servis metriklerinin üçlüsü. |
| Rollback | Önceki bilinen iyi sürüme dönme. |
| Runbook | Alarm veya olayda izlenecek adımların yazıldığı belge. |
| SBOM | Software Bill of Materials. Yazılımın bileşen listesi. |
| Shadow deployment | Yeni sürümün trafiği izleyip kullanıcıya cevap vermemesi. |
| SLI | Service Level Indicator. Ölçülen gösterge. |
| SLO | Service Level Objective. SLI için hedef. |
| SLA | Service Level Agreement. SLO'nun sözleşmeye bağlanmış hali. |
| SLSA | Tedarik zinciri olgunluğu için seviye çerçevesi. |
| Spot | Geri alınabilir, ucuz bulut kapasitesi. |
| Training-serving skew | Eğitimde kullanılan özelliğin serviste farklı hesaplanması. |
| Triton | NVIDIA Triton Inference Server. Yüksek performanslı model sunucusu. |
| TTL | Time To Live. Özellik veya önbellek kaydının geçerlilik süresi. |
| USE | Utilization, Saturation, Errors. Kaynak metriklerinin üçlüsü. |
| vLLM | PagedAttention ve continuous batching ile LLM servis eden sunucu. |
| Vector database | Gömü vektörlerini benzerlikle arayan depo. |
| W&B | Weights and Biases. Deney izi için yönetilen alternatif. |
| ZeRO | DeepSpeed'te optimizer ve parametre durumunu parçalama ailesi. |
| AgentOps | Araç kullanan agent'ların bütçe, izin, iz ve eval ile işletilmesi. |
| Annotation | İnsan etiketçinin veriye sınıf veya span yazması. |
| Ablation | Bir bileşeni çıkarıp etkisini ölçen deney. |
| Calibration | Model skorunun gerçek olasılığa yakınlığı. |
| Chunking | Belgeyi geri getirme için parçalara bölme. |
| Cold start | Ölçek sıfırdan veya boş önbellekten ilk isteğin yavaş gelmesi. |
| Continuous batching | LLM isteklerinin adım sınırında aynı gruba katılıp ayrılması. |
| Data residency | Verinin hangi ülkede veya bölgede duracağının kuralı. |
| Dead letter | İşlenemeyen olayın düştüğü kuyruk. |
| Deprecation | Bir platform yolunun kapanacağının tarihli ilanı. |
| Differential privacy | Tek bir kaydın sorgu sonucuna etkisini sınırlayan gizlilik tanımı. |
| Ensemble | Birden çok modelin çıktısını birleştirme. |
| Fairness | Tanımlı gruplar arasında hata veya oran farkının ölçülmesi. |
| Feature view | Feast'te bir özelliğin kaynağı, varlığı ve şeması. |
| Gang scheduling | Dağıtık işin tüm pod'ları birlikte başlayana kadar bekletilmesi. |
| Golden path | Platformun desteklediği, belgelenmiş varsayılan yol. |
| Hallucination | LLM'in bağlamda olmayan bir ifadeyi güvenle üretmesi. |
| Human-in-the-loop | Riskli adımda insanın onayının araya girmesi. |
| Hydra | Hiyerarşik yapılandırma kütüphanesi. |
| IaC | Infrastructure as Code. Altyapının kodla kurulması. |
| Incident | SLO'yu veya kullanıcıyı bozan, kayda geçen olay. |
| Interleaving | İki sıralama modelini aynı listede karıştırarak karşılaştırma. |
| Jailbreak | Modelin güvenlik yönergesini atlatmaya çalışan girdi. Bu kurs tarif vermez. |
| Karpenter | Düğümleri işe göre açan Kubernetes ölçekleyici. |
| Lakehouse | Göl depolama üzerinde tablo formatıyla sorgu. |
| Materialization | Özelliğin offline kaynaktan online mağazaya yazılması. |
| Membership inference | Bir kaydın eğitim kümesinde olup olmadığını yoklamaya çalışan saldırı ailesi. |
| MIG | Multi-Instance GPU. Tek GPU'yu dilimlere bölme. |
| Model mesh | Çok sayıda modeli bir servis katmanında yönlendirme. |
| Multi-tenancy | Aynı platformda ekiplerin yalıtım ve kota ile durması. |
| NannyML | Etiket gecikirken performansı tahmin etmeye yarayan kütüphane. |
| NVLink | GPU'lar arası hızlı bağlantı. |
| OIDC | OpenID Connect. CI'nın buluta kısa ömürlü kimlikle çıkması için kullanılan protokol. |
| Optuna | Hiperparametre arama kütüphanesi. |
| PagedAttention | KV cache'i sayfalar halinde yöneten dikkat uygulaması. |
| Pipeline | Veriden modele giden sıralı veya graf iş. |
| Post-mortem | Olaydan sonra suçlamadan yazılan kök neden ve aksiyon kaydı. |
| Prefill | LLM isteğinde prompt'un ilk geçişte işlendiği aşama. |
| Decode | LLM'in token token cevap ürettiği aşama. |
| Prompt injection | Modelin yönergesini veri içinden değiştirmeye çalışan girdi sınıfı. |
| Quantization | Ağırlıkları daha az bitle temsil ederek bellek ve maliyeti düşürme. |
| Reranker | Getirilen adayları yeniden sıralayan ikinci model. |
| Retry | Geçici hatada aynı işi sınırlı kez yeniden deneme. |
| Safetensors | Kod çalıştırmayan tensör dosya formatı. |
| Schema | Alan adı, tip ve boşluk kurallarının bütünü. |
| Seed | Rastgeleliğin tekrarlanabilir başlangıç değeri. |
| Sensor | Bir koşul gerçekleşene kadar bekleyen orkestrasyon görevi. |
| Serving | Modeli istek veya toplu iş için çalışır halde tutma. |
| Slice | Metriğin bir alt kümeye, örneğin kanala, indirgenmesi. |
| Speculative decoding | Küçük modelin taslağını büyük modelin doğruladığı çıkarım tekniği. |
| TTFT | Time To First Token. İlk token'a kadar geçen süre. |
| TPOT | Time Per Output Token. Sonraki token başına süre. |
| Throughput | Birim zamanda tamamlanan istek veya token. |
| Topology spread | Pod'ların bölge ve düğümlere yayılma kuralı. |
| Tracing | Bir isteğin servis ve model adımları boyunca izi. |
| Trunk-based | Kısa ömürlü dallarla ana dala sık birleşme. |
| uv | Python paketlerini kilitleyen ve kuran hızlı araç. |
| Workload identity | Pod veya işe bulut kimliğini anahtarsız bağlama. |
| Feature Service | Feast'te birlikte okunan özelliklerin paketi. |
| Entity | Özelliğin bağlandığı iş kimliği, örneğin kullanıcı veya talep. |
| Iceberg | Anlık görüntü ve zaman yolculuğu sunan açık tablo formatı. |
| Delta Lake | İşlem günlüğü olan tablo formatı. |
| Parquet | Sütun yönelimli, değişmez dosya formatı. |
| Pandera | DataFrame şema doğrulama kütüphanesi. |
| Pydantic | Python verisini tip ve kuralla doğrulayan kütüphane. |
| Pytest | Python test çalıştırıcısı. |
| Ruff | Python linter ve biçimlendirici. |
| Terraform | Bildirimsel altyapı aracı. OpenTofu açık çatallanmadır. |
| OpenTofu | Terraform'un açık kaynak çatallanması. |
| Flux | GitOps denetleyicisi, Argo CD alternatifi. |
| Kustomize | Kubernetes YAML'ini şablonsuz yamalayan araç. |
| Locust | Python ile yazılan yük testi aracı. |
| BentoML | Modeli paketleyip servis eden araç. |
| MLServer | Açık çıkarım protokolü sunan model sunucusu. |
| LiteLLM | Birçok LLM sağlayıcısını tek API arkasında toplayan gateway. |
| Langfuse | LLM iz, prompt ve eval için açık araç. |
| Ragas | RAG metriklerini hesaplayan kütüphane. |
| pgvector | PostgreSQL içinde vektör benzerliği. |
| Qdrant | Açık kaynak vektör veritabanı. |
| Temporal | Uzun süren işler için dayanıklı yürütme motoru. |
| MCP | Model Context Protocol. Araç ve bağlam sunucularını modele bağlayan protokol. |
| EU AI Act | Avrupa Birliği yapay zeka tüzüğü. Bu kurs hukuki tavsiye vermez. |
| NIST AI RMF | NIST yapay zeka risk yönetim çerçevesi. |
| ISO 42001 | Yapay zeka yönetim sistemi için ISO standardı. |
| Fairlearn | Adalet metrikleri ve azaltma yöntemleri için kütüphane. |
| SHAP | Tahmin üzerindeki özellik katkısını açıklayan yöntem. |
| Great Expectations | Veri kalitesi beklentilerini test eden kütüphane. |
| Soda | Veri kalitesi kontrolleri için araç. |
| lakeFS | Veri gölünde Git benzeri dal ve commit. |
| MinIO | S3 uyumlu nesne deposu. |
| Prometheus | Metrik toplama ve sorgulama sistemi. |
| Grafana | Metrik, log ve iz panoları. |
| Loki | Etiket tabanlı log deposu. |
| Tempo | Dağıtık iz deposu. |
| Alertmanager | Prometheus uyarılarını yönlendiren bileşen. |
| Trivy | İmaj ve bağımlılık açığı tarayıcısı. |
| pip-audit | Python bağımlılıklarındaki bilinen açıkları tarayan araç. |
| SLI/SLO | Gösterge ve hedef çifti. Ayrı satırlara da bak. |
| Chargeback | Maliyetin kullanan ekibe fatura edilmesi. |
| Showback | Maliyetin ekibe gösterilip faturalanmaması. |
| Scale-to-zero | Trafik yokken replikanın sıfıra inmesi. |
| Tensor parallel | Bir katmanın ağırlığını birden çok GPU'ya bölme. |
| Pipeline parallel | Katman gruplarını farklı GPU'larda sırayla çalıştırma. |
| Data parallel | Aynı modeli farklı veri parçalarında eğitip gradyanı birleştirme. |
| Mixed precision | bf16 veya fp16 ile eğitip sayısal kararlılığı koruma. |
| Checkpoint | Eğitimin yeniden başlayabilmesi için yazılan durum. |
| Preemption | Düşük öncelikli işin yüksek öncelik için kesilmesi. |
| CodeCarbon | İşin enerji ve karbon tahminini kaydeden kütüphane. |
| Backstage | İç geliştirici portalı. |
| Copier | Proje şablonu üreten araç. |
| Cookiecutter | Proje iskeleti üreten araç. |
| CML | Continuous Machine Learning. PR üzerine metrik yorumu bırakan araç. |
| OIDC federation | Uzun ömürlü bulut anahtarı olmadan CI kimliği. |
| NetworkPolicy | Pod'lar arası trafiği sınırlayan Kubernetes nesnesi. |
| Pod Security | Pod'un yetkisini sınırlayan standart. |
| External Secrets | Dış sır deposunu Kubernetes Secret'ına eşleyen operatör. |
| Vault | Sır ve anahtar yönetimi. |
| KMS | Key Management Service. Anahtar yönetim hizmeti. |
| SemVer | MAJOR.MINOR.PATCH sürüm düzeni. |
| Smoke test | Sistemin nefes aldığını anlamak için küçük ve hızlı test. |
| Invariance test | İlgisiz değişiklikte çıktının durması gereken davranış testi. |
| Directional expectation | Bir girdi artınca skorun beklenen yöne gitmesi. |
| OOD | Out of distribution. Eğitim desteğinin dışındaki girdi. |
| Kill switch | Modeli veya aracı trafikten anında kesen anahtar. |
| Human oversight | Yüksek riskli kararda insanın son sözü. |
| Grounding | Cevabı getirilen kaynağa dayandırma. |
| Semantic cache | Benzer prompt'ların cevabını yeniden kullanma. |
| Prefix caching | Ortak prompt önekinin KV cache'ini paylaşma. |
| AWQ | Ağırlıkları aktivasyona göre nicemleyen yöntem. |
| GPTQ | Eğitim sonrası nicemleme yöntemi. |
| GGUF | llama.cpp ailesinde kullanılan model dosya formatı. |
| Multi-LoRA | Tek taban modelde birden çok adaptörü servis etme. |
| Trajectory | Agent'ın araç çağrıları ve ara adımlarının dizisi. |
| ReAct | Düşünce ve araç çağrısını sırayla yapan agent deseni. |
| A2A | Agent'lar arası iletişim için anılan protokol ailesi. |
| Sandbox | Araç çağrısının yan etkisini sınırlayan ortam. |
| Rate limit | Birim zamanda kabul edilen istek üst sınırı. |
| Token | Modelin işlediği alt sözcük birimi ve maliyet birimi. |
| Faithfulness | Cevabın getirilen bağlama sadık kalması. |
| Context precision | Getirilen parçaların ne kadarının gerekli olduğu. |
| Context recall | Gerekli parçaların ne kadarının getirildiği. |
| Answer relevancy | Cevabın soruyla ilgisi. |
| TTFT/TPOT | İlk token gecikmesi ve token başına süre. Ayrı satırlara bak. |
| Break-even | API maliyetinin kendi GPU'sunu geçtiği trafik noktası. |
| Sovereign cloud | Veri egemenliği iddiası taşıyan bulut bölgesi veya sağlayıcı. |
| Hetzner | Avrupa merkezli barındırma sağlayıcısı. Örnek, tavsiye değildir. |
| OVHcloud | Avrupa merkezli bulut sağlayıcısı. Örnek, tavsiye değildir. |
| Scaleway | Avrupa merkezli bulut sağlayıcısı. Örnek, tavsiye değildir. |
| On-prem | Kuruluşun kendi veri merkezinde çalışan sistem. |
| Hybrid | Kendi veri merkezi ile bulutun birlikte kullanılması. |
| Workload | Kümede çalışan eğitim, servis veya toplu iş. |
| Taint | Düğüme, tolere etmeyen pod'u uzak tutan işaret. |
| Toleration | Pod'un bir taint'i kabul etmesi. |
| Device plugin | Kubernetes'e GPU gibi özel kaynağı tanıtan eklenti. |
| DCGM | NVIDIA veri merkezi GPU yönetim ve metrik kütüphanesi. |
| Node pool | Aynı profile sahip düğüm grubu. |
| PriorityClass | Kubernetes'te iş önceliği. |
| CronJob | Zamanlanmış Kubernetes işi. |
| Job | Tamamlanınca biten Kubernetes işi. |
| Deployment | Sürekli çalışan pod'ları yöneten Kubernetes nesnesi. |
| ConfigMap | Hassas olmayan yapılandırmanın kümedeki nesnesi. |
| Secret | Hassas yapılandırmanın kümedeki nesnesi. Asıl sır dış kasada durabilir. |
| PVC | Persistent Volume Claim. Kalıcı disk isteği. |
| CSI | Container Storage Interface. Depolama sürücüsü arayüzü. |
| Ingress | HTTP trafiğini servise alan eski Kubernetes API'si. |
| Readiness | Pod'un trafik almaya hazır olduğunu söyleyen yoklama. |
| Liveness | Pod'un yeniden başlatılması gerekip gerekmediğini söyleyen yoklama. |
| OOMKilled | Bellek limitini aşıp çekirdek tarafından durdurulan konteyner. |
| ImagePullBackOff | İmajın çekilememesi yüzünden bekleyen pod. |
| Pending | Zamanlayıcının yerleştiremediği pod durumu. |

## Uygulama

Yeni bir sayfa yazarken terimi önce bu tabloda ara. Yoksa ekle ve sayfada ilk geçtiği cümlede açıkla.

```text
Feature Store: ozelligin egitim ve servis icin tek tanimi
```

!!! warning "Sık yapılan hata"
    Her sayfada yeni Türkçe karşılık üretmek. İkinci hata, kısaltmayı açmadan bırakmaktır. CI ve CD ilk sayfada açılır.

!!! tip "Bulutta yapmak"
    Şirket sözlüğü bu tabloyu iç wikiye kopyalayabilir. CC BY-SA 4.0 atıf ister. Kaynak bu depodur.

## Kontrol

- [ ] Feature Store, Drift ve SLO'yu birer cümleyle ayırabiliyorum
- [ ] CT ile CD'nin farkını söylüyorum
- [ ] Yeni terimi önce buraya yazacağımı biliyorum

## Daha fazlası

- [Sürüm tablosu](surum-tablosu.md)
- [Karşılaştırma](karsilastirma/index.md)
- [Modül 01](../01-giris/index.md)
