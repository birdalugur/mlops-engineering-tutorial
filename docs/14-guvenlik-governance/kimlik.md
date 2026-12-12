---
title: "Modül 14.3 — Kimlik ve erişim"
description: "Rol tabanlı erişim, iş yükü kimliği, en az yetki, sır kasası ve anahtar hizmetiyle kimlik sınırını kurar."
tags: [rbac, kimlik, sir]
level: ileri
duration: 25 dk
---

# Modül 14.3 — Kimlik ve erişim

!!! abstract "Bu bölümde"

- İşi yapan kimliği insandan ve paylaşılan anahtardan ayırırsınız.
- Rolü kaynak adına ve fiile kadar daraltırsınız.
- Sır kasası ile anahtar hizmetinin pod içine anahtar kopyalamadan çalıştığını görürsünüz.

## Neden

Skor imajının bir katmanında bulut erişim anahtarı duruyordu. Anahtarın süresi yoktu ve üç servis aynı çifti kullanıyordu. Cuma akşamı deponun bir çatallaması imajı çekti. Hafta sonu özellik kovası, o anahtarla okundu. Nöbetçi kaydı pazartesi açıldı. Skor servisinin kendi trafiği normaldi. Yetki, imajın içinde taşındığı için küme günlüğü tek başına olayı anlatmadı. Olay, paylaşılan uzun ömürlü anahtarın çatallanan depoda da geçerli kalmasıydı.

Kimlik kapısı her iş yüküne ayrı ve kısa ömürlü bir kimlik verir. İnsan rolü ile pod rolü aynı listede durmaz. En az yetki, talebin izin kümesinin içinde kalmasıdır. İzin, fiil ve kaynak adıyla yazılır. Anahtar, imaj katmanına ve git geçmişine girmez. Kasa ve anahtar hizmeti, çözme işini kendi sınırında tutar. Çözme günlüğü sırrın değerini yazmaz, çağıran kimliği yazar.

## Kavram

RBAC, rol tabanlı erişim denetimidir. Role, hangi fiilin hangi kaynakta geçerli olduğunu yazar. RoleBinding, rolü bir hizmet hesabına bağlar. Örnek rol, tek bir ConfigMap üzerinde get fiilini verir. Hizmet hesabının jetonu, ihtiyaç yoksa poda bağlanmaz. automountServiceAccountToken alanının kapalı olması bu tercihin nesnesidir. Listeleme fiili ve ad alanı geneli, ayrı bir tehdit satırı olmadan açılmaz.

Workload identity, iş yükü kimliğidir. Kümedeki hizmet hesabı, bulut rolüne kısa ömürlü bir belgeyle bağlanır. Pod, uzun ömürlü anahtarı dosya olarak taşımaz. Belge süresi dolunca kovaya giden çağrı da biter. Üç servis aynı rolü paylaşmaz. Skor okuma rolü, eğitim yazma rolünden ayrı durur. İnsan kullanıcısının günlük anahtarı bu rolle karışmaz. Rolün adı yayın notunda yazılır.

Vault, sır kasasıdır. External Secrets, kasadaki bir alanı Kubernetes sırrına bağlayan operatördür. Pod, sırrı birim olarak görür. Kasaya giden kimlik, iş yükü kimliğidir. KMS, anahtar yönetim hizmetidir. Veri anahtarı KMS içinde kalır. Uygulama şifreli gövdeyi çözerken ana anahtarı diske yazmaz. Çözme çağrısı denetim günlüğüne kim, hangi anahtar ve hangi zaman olarak düşer. Günlük, sırrın değerini taşımaz.

Yetki gözden geçirmesi her çeyrekte aynı tabloyla yapılır. Satırda rol, fiil, kaynak adı, hizmet hesabı ve son kullanım durur. Son kullanımı boş olan satır kalkar. Yeni bir fiil, tehdit sayfasındaki kontrol sütununa bağlanmadan eklenmez. Ekleyen kişinin adı denetim izine yazılır. Tablo, uyum dosyasının kimlik satırıdır.

```mermaid
sequenceDiagram
  participant Is as İş yükü
  participant Kume as Küme
  participant Kasa as Kasa
  participant Kms as Anahtar hizmeti
  Is->>Kume: hizmet hesabı
  Kume->>Kasa: kısa ömürlü kimlik
  Kasa->>Kms: çözme isteği
  Kms-->>Kasa: anahtar kullanımı
  Kasa-->>Is: sır birimi
```

Nasıl okunur? İş yükü kümeye hizmet hesabıyla gelir. Kısa ömürlü kimlik kasaya gider, çözme anahtar hizmetinde kalır, poda yalnızca sır birimi döner.

![Yayın öncesi uyum dosyası](../assets/svg/s14-4-uyumluluk.svg)

*Şekil. Kimlik ve sır erişimi, yayın dosyasındaki imza ve gözetim satırlarıyla birlikte okunur.*

## Uygulama

Yerel betik, talep edilen fiiller izin kümesinin dışına taşınca durur. Kubernetes örneği tek ConfigMap için get fiili verir, jetonu poda bağlamaz ve rolü hizmet hesabına bağlar. Bulut örneği kasadaki bir özelliği Kubernetes sırrına yazar. Anahtarın değeri bu sayfada yoktur.

=== "Yerel"

    ```python
    def en_az_yetki(talep: set[str], izin: set[str]) -> set[str]:
        if not talep:
            raise ValueError("yetki talebi bos")
        if not talep <= izin:
            raise PermissionError("talep izin kumesinin disina tasiyor")
        return set(talep)


    if __name__ == "__main__":
        izin = {"configmap:get", "secret:get"}
        assert en_az_yetki({"configmap:get"}, izin) == {"configmap:get"}
        try:
            en_az_yetki({"secret:list"}, izin)
            raise SystemExit("genis talep gecmemeli")
        except PermissionError:
            pass
        print("tamam")
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: v1
    kind: ServiceAccount
    metadata:
      name: skor
      namespace: ml-skor
    automountServiceAccountToken: false
    ---
    apiVersion: rbac.authorization.k8s.io/v1
    kind: Role
    metadata:
      name: skor-okuyucu
      namespace: ml-skor
    rules:
      - apiGroups: [""]
        resources: ["configmaps"]
        resourceNames: ["skor-ayar"]
        verbs: ["get"]
    ---
    apiVersion: rbac.authorization.k8s.io/v1
    kind: RoleBinding
    metadata:
      name: skor-okuyucu
      namespace: ml-skor
    subjects:
      - kind: ServiceAccount
        name: skor
        namespace: ml-skor
    roleRef:
      apiGroup: rbac.authorization.k8s.io
      kind: Role
      name: skor-okuyucu
    ```

=== "Bulut"

    ```yaml
    apiVersion: external-secrets.io/v1
    kind: ExternalSecret
    metadata:
      name: skor-db
      namespace: ml-skor
    spec:
      refreshInterval: 1h
      secretStoreRef:
        name: kasa
        kind: SecretStore
      target:
        name: skor-db
        creationPolicy: Owner
      data:
        - secretKey: parola
          remoteRef:
            key: ml/skor
            property: parola
    ```


!!! warning "Sık yapılan hata"

- Üç servise aynı bulut anahtarını vermek. Çatallanan depo, anahtarın süresiz kopyasını taşır.
- Rolü ad alanındaki bütün sırlar için listeleme fiiliyle açmak. Fiil ve kaynak adı dar yazılır.

!!! tip "Bulutta yapmak"

Yönetilen kümede iş yükü kimliği, hizmet hesabı ile bulut rolünü kısa ömürlü belgeyle bağlar. Belgenin süresi bulutun kendi ayarıdır. Siz rolün adını, fiillerini ve hangi kovayı okuduğunu yayın notuna yazın. KMS çözme günlüğü, sırrın değerini yazmadan çağıran kimliği tutar. Anahtarı imaja veya depoya koymayın.

## Kontrol

- [ ] Talebin izin kümesi dışına taşınca betiğin durduğunu gördüm.
- [ ] Rolün tek ConfigMap ve get fiiliyle sınırlandığını yazdım.
- [ ] Jetonun poda bağlanmadığını ve sırrın kasadan geldiğini not ettim.

## Daha fazlası

- [Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/)
- [External Secrets](https://external-secrets.io/latest/)
- [Vault sırları](https://developer.hashicorp.com/vault/docs/secrets/kv)
- [Tedarik zinciri](tedarik-zinciri.md)
- [Ağ ve çalışma zamanı](ag-runtime.md)
