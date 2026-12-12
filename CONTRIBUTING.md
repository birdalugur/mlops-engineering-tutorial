# Katkı

Küçük düzeltmeler pull request ile gelir. Yeni modül, lisans değişikliği ve hukuki iddia önce sorun kaydıdır.

## Geliştirme

```bash
uv sync --extra dev
make visuals
make build
python -m pytest -q labs capstone
```

`mkdocs build --strict` kırık iç bağlantıda durur. SVG dosyasını elle yamamak yetmez. `tools/visuals/build_all.py` değişir.

## Dil

Kullanıcıya görünen metin Türkçedir. Feature Store, Drift, Model Registry, CI/CD/CT, Canary Deployment ve Guardrails gibi yerleşik terimler İngilizce kalır ve ilk geçtiği yerde açıklanır. Yeni terim önce sözlüğe eklenir.

## Commit

Conventional commit kullan: `docs:`, `fix:`, `feat:`. Gizli anahtar, gerçek kişisel veri ve üretim kubeconfig'i commit edilmez.

İçerik katkısı CC BY-SA 4.0, kod katkısı MIT kapsamında kabul edilir.
