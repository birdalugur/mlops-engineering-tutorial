# Lablar

Her lab, ilgili modülün komutlarını yerelde çalıştırmak için küçük ve sözdizimi doğrulanmış bir başlangıçtır.
Ağır servisler (kind, GPU, tam MLflow) isteğe bağlıdır. `make doctor` hangi aracın bulunduğunu söyler.

Ortak kurallar:

- Sürüm pinleri `docs/ek/surum-tablosu.md` ile aynı ailede tutulur.
- Gizli anahtar yazılmaz. Örnekler `changeme` gibi bariz yer tutucular kullanır ve gerçek ortama kopyalanmaz.
- Python dosyaları `python -m compileall labs capstone` ile doğrulanır.
