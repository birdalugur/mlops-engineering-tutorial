---
title: "Ek — Şekil dizini"
description: "tools/visuals ile üretilen tüm SVG şekillerinin listesi."
tags: [ek]
level: giris
duration: 20 dk
---

# Şekil dizini

Şekiller `python tools/visuals/build_all.py` ile üretilir. Elle düzenlenen SVG bir sonraki üretimde silinir. Bu sayfa, her dosyanın site içinde bir başvurusu olması için durur. Asıl anlatı, ilgili modüldedir.

!!! abstract "Bu bölümde"
    - Üretim komutu
    - Tema ile uyum
    - Dosya adının modül numarasıyla ilişkisi

## Neden

Yetim şekil, hangi dersin onu kullandığını unutturur. Dizin, ada bakarak modülü bulmanı sağlar. `s12` izleme modülüdür. `cs-` öneki cheat sheet posteridir.

## Kavram

SVG'ler açık bir kart üzerine çizilir. Sitede satır içine alınırlar ve koyu veya açık temanın renk değişkenlerini kullanırlar. `prefers-color-scheme` yalnızca dosya doğrudan açıldığında devreye girer. Böylece hem GitHub önizlemesi hem Pages teması okunur kalır.

```mermaid
flowchart LR
  A["build_all.py"] --> B["docs/assets/svg"]
  B --> C["Modül sayfasi"]
  B --> D["Bu dizin"]
```

Nasıl okunur? Kaynak betiktir. Sayfa tüketicidir. Dizin, tüketicisi olmayan dosyayı açık eder.

![Logo yerine kapak](../assets/svg/s00-banner.svg)

*Şekil. Modül şeritleri ortak yerleşim kullanır.*

## Dosyalar

![cs-airflow.svg](../assets/svg/cs-airflow.svg)

![cs-docker.svg](../assets/svg/cs-docker.svg)

![cs-dvc.svg](../assets/svg/cs-dvc.svg)

![cs-feast.svg](../assets/svg/cs-feast.svg)

![cs-git.svg](../assets/svg/cs-git.svg)

![cs-helm.svg](../assets/svg/cs-helm.svg)

![cs-kubectl.svg](../assets/svg/cs-kubectl.svg)

![cs-mlflow.svg](../assets/svg/cs-mlflow.svg)

![cs-terraform.svg](../assets/svg/cs-terraform.svg)

![cs-vllm.svg](../assets/svg/cs-vllm.svg)

![logo.svg](../assets/svg/logo.svg)

![s00-1-kurs-haritasi.svg](../assets/svg/s00-1-kurs-haritasi.svg)

![s00-2-kapak.svg](../assets/svg/s00-2-kapak.svg)

![s00-3-onkosullar.svg](../assets/svg/s00-3-onkosullar.svg)

![s00-banner.svg](../assets/svg/s00-banner.svg)

![s00-konum.svg](../assets/svg/s00-konum.svg)

![s01-1-sculley.svg](../assets/svg/s01-1-sculley.svg)

![s01-2-arac-manzarasi.svg](../assets/svg/s01-2-arac-manzarasi.svg)

![s01-3-olgunluk.svg](../assets/svg/s01-3-olgunluk.svg)

![s01-4-roller.svg](../assets/svg/s01-4-roller.svg)

![s01-banner.svg](../assets/svg/s01-banner.svg)

![s01-konum.svg](../assets/svg/s01-konum.svg)

![s02-1-docker-katman.svg](../assets/svg/s02-1-docker-katman.svg)

![s02-2-notebook-paket.svg](../assets/svg/s02-2-notebook-paket.svg)

![s02-3-lockfile.svg](../assets/svg/s02-3-lockfile.svg)

![s02-banner.svg](../assets/svg/s02-banner.svg)

![s02-konum.svg](../assets/svg/s02-konum.svg)

![s03-1-gecikme-butcesi.svg](../assets/svg/s03-1-gecikme-butcesi.svg)

![s03-2-metrik-hunisi.svg](../assets/svg/s03-2-metrik-hunisi.svg)

![s03-3-design-doc.svg](../assets/svg/s03-3-design-doc.svg)

![s03-banner.svg](../assets/svg/s03-banner.svg)

![s03-konum.svg](../assets/svg/s03-konum.svg)

![s04-1-leakage.svg](../assets/svg/s04-1-leakage.svg)

![s04-2-tablo-formatlari.svg](../assets/svg/s04-2-tablo-formatlari.svg)

![s04-3-veri-piramidi.svg](../assets/svg/s04-3-veri-piramidi.svg)

![s04-banner.svg](../assets/svg/s04-banner.svg)

![s04-konum.svg](../assets/svg/s04-konum.svg)

![s05-1-point-in-time.svg](../assets/svg/s05-1-point-in-time.svg)

![s05-2-skew.svg](../assets/svg/s05-2-skew.svg)

![s05-3-feature-yasam.svg](../assets/svg/s05-3-feature-yasam.svg)

![s05-banner.svg](../assets/svg/s05-banner.svg)

![s05-konum.svg](../assets/svg/s05-konum.svg)

![s06-1-paralel-koordinat.svg](../assets/svg/s06-1-paralel-koordinat.svg)

![s06-2-optuna.svg](../assets/svg/s06-2-optuna.svg)

![s06-3-tekrarlanabilirlik.svg](../assets/svg/s06-3-tekrarlanabilirlik.svg)

![s06-banner.svg](../assets/svg/s06-banner.svg)

![s06-konum.svg](../assets/svg/s06-konum.svg)

![s07-1-orkestrasyon-radar.svg](../assets/svg/s07-1-orkestrasyon-radar.svg)

![s07-2-asset-graph.svg](../assets/svg/s07-2-asset-graph.svg)

![s07-3-idempotency.svg](../assets/svg/s07-3-idempotency.svg)

![s07-banner.svg](../assets/svg/s07-banner.svg)

![s07-konum.svg](../assets/svg/s07-konum.svg)

![s08-1-format-karsilastirma.svg](../assets/svg/s08-1-format-karsilastirma.svg)

![s08-2-model-card.svg](../assets/svg/s08-2-model-card.svg)

![s08-3-pickle.svg](../assets/svg/s08-3-pickle.svg)

![s08-banner.svg](../assets/svg/s08-banner.svg)

![s08-konum.svg](../assets/svg/s08-konum.svg)

![s09-1-uc-tetikleyici.svg](../assets/svg/s09-1-uc-tetikleyici.svg)

![s09-2-cml-rapor.svg](../assets/svg/s09-2-cml-rapor.svg)

![s09-3-gitops-vs-push.svg](../assets/svg/s09-3-gitops-vs-push.svg)

![s09-banner.svg](../assets/svg/s09-banner.svg)

![s09-konum.svg](../assets/svg/s09-konum.svg)

![s10-1-deploy-stratejileri.svg](../assets/svg/s10-1-deploy-stratejileri.svg)

![s10-2-latency-throughput.svg](../assets/svg/s10-2-latency-throughput.svg)

![s10-3-serving-harita.svg](../assets/svg/s10-3-serving-harita.svg)

![s10-banner.svg](../assets/svg/s10-banner.svg)

![s10-konum.svg](../assets/svg/s10-konum.svg)

![s11-1-k8s-nesneleri.svg](../assets/svg/s11-1-k8s-nesneleri.svg)

![s11-2-bulut-matris.svg](../assets/svg/s11-2-bulut-matris.svg)

![s11-3-troubleshooting.svg](../assets/svg/s11-3-troubleshooting.svg)

![s11-banner.svg](../assets/svg/s11-banner.svg)

![s11-konum.svg](../assets/svg/s11-konum.svg)

![s12-1-drift-histogram.svg](../assets/svg/s12-1-drift-histogram.svg)

![s12-2-grafana.svg](../assets/svg/s12-2-grafana.svg)

![s12-3-psi.svg](../assets/svg/s12-3-psi.svg)

![s12-4-izleme-piramidi.svg](../assets/svg/s12-4-izleme-piramidi.svg)

![s12-banner.svg](../assets/svg/s12-banner.svg)

![s12-konum.svg](../assets/svg/s12-konum.svg)

![s13-1-heatmap.svg](../assets/svg/s13-1-heatmap.svg)

![s13-2-test-piramidi.svg](../assets/svg/s13-2-test-piramidi.svg)

![s13-3-ab-guc.svg](../assets/svg/s13-3-ab-guc.svg)

![s13-banner.svg](../assets/svg/s13-banner.svg)

![s13-konum.svg](../assets/svg/s13-konum.svg)

![s14-1-saldiri.svg](../assets/svg/s14-1-saldiri.svg)

![s14-2-eu-ai-act.svg](../assets/svg/s14-2-eu-ai-act.svg)

![s14-3-gdpr.svg](../assets/svg/s14-3-gdpr.svg)

![s14-4-uyumluluk.svg](../assets/svg/s14-4-uyumluluk.svg)

![s14-banner.svg](../assets/svg/s14-banner.svg)

![s14-konum.svg](../assets/svg/s14-konum.svg)

![s15-1-platform-katman.svg](../assets/svg/s15-1-platform-katman.svg)

![s15-2-build-buy.svg](../assets/svg/s15-2-build-buy.svg)

![s15-3-platform-radar.svg](../assets/svg/s15-3-platform-radar.svg)

![s15-banner.svg](../assets/svg/s15-banner.svg)

![s15-konum.svg](../assets/svg/s15-konum.svg)

![s16-1-gpu-bellek.svg](../assets/svg/s16-1-gpu-bellek.svg)

![s16-2-paralellik.svg](../assets/svg/s16-2-paralellik.svg)

![s16-3-spot-maliyet.svg](../assets/svg/s16-3-spot-maliyet.svg)

![s16-4-gpu-isi.svg](../assets/svg/s16-4-gpu-isi.svg)

![s16-banner.svg](../assets/svg/s16-banner.svg)

![s16-konum.svg](../assets/svg/s16-konum.svg)

![s17-1-rag.svg](../assets/svg/s17-1-rag.svg)

![s17-2-mlops-llmops.svg](../assets/svg/s17-2-mlops-llmops.svg)

![s17-3-eval-radar.svg](../assets/svg/s17-3-eval-radar.svg)

![s17-4-owasp.svg](../assets/svg/s17-4-owasp.svg)

![s17-5-maliyet-token.svg](../assets/svg/s17-5-maliyet-token.svg)

![s17-banner.svg](../assets/svg/s17-banner.svg)

![s17-konum.svg](../assets/svg/s17-konum.svg)

![s18-1-batching.svg](../assets/svg/s18-1-batching.svg)

![s18-2-kv-cache.svg](../assets/svg/s18-2-kv-cache.svg)

![s18-3-quantization.svg](../assets/svg/s18-3-quantization.svg)

![s18-4-breakeven.svg](../assets/svg/s18-4-breakeven.svg)

![s18-5-lora.svg](../assets/svg/s18-5-lora.svg)

![s18-banner.svg](../assets/svg/s18-banner.svg)

![s18-konum.svg](../assets/svg/s18-konum.svg)

![s19-1-workflow-agent.svg](../assets/svg/s19-1-workflow-agent.svg)

![s19-2-tehdit.svg](../assets/svg/s19-2-tehdit.svg)

![s19-3-trajectory.svg](../assets/svg/s19-3-trajectory.svg)

![s19-banner.svg](../assets/svg/s19-banner.svg)

![s19-konum.svg](../assets/svg/s19-konum.svg)

![s20-1-radar.svg](../assets/svg/s20-1-radar.svg)

![s20-2-plan.svg](../assets/svg/s20-2-plan.svg)

![s20-3-arac-talebi.svg](../assets/svg/s20-3-arac-talebi.svg)

![s20-banner.svg](../assets/svg/s20-banner.svg)

![s20-konum.svg](../assets/svg/s20-konum.svg)

![s21-1-referans-mimari.svg](../assets/svg/s21-1-referans-mimari.svg)

![s21-2-milestone.svg](../assets/svg/s21-2-milestone.svg)

![s21-3-rubrik.svg](../assets/svg/s21-3-rubrik.svg)

![s21-4-dashboard.svg](../assets/svg/s21-4-dashboard.svg)

![s21-banner.svg](../assets/svg/s21-banner.svg)

![s21-konum.svg](../assets/svg/s21-konum.svg)


## Uygulama

```bash
python tools/visuals/build_all.py
python tools/check_svg.py
```

!!! warning "Sık yapılan hata"
    Şekli tasarım aracında değiştirip betiği güncellememek. İkinci hata, metin rengini sabit siyah yapmak ve koyu temada kaybetmektir.

!!! tip "Bulutta yapmak"
    CI, şekilleri her belgede yeniden üretir. Yerelde üretip commit etmek, incelemede farkı gösterir.

## Kontrol

- [ ] Üretim komutunu biliyorum
- [ ] `sNN` ile modül numarasını eşliyorum
- [ ] Betik olmadan SVG yamayacağım

## Daha fazlası

- [Görsel betikler](https://github.com/birdalugur/mlops-engineering-tutorial/tree/main/tools/visuals)
- [Sürüm tablosu](surum-tablosu.md)
- [Ana sayfa](../index.md)
