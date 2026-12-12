---
title: "Modül 14.4 — Ağ ve çalışma zamanı"
description: "Ağ politikası, pod güvenlik standardı ve Kyverno ile çalışma zamanı kapısını ve imza şartını kurar."
tags: [ag, kyverno, politika]
level: ileri
duration: 25 dk
---

# Modül 14.4 — Ağ ve çalışma zamanı

!!! abstract "Bu bölümde"

- Skor poduna kimlerin bağlanacağını izin listesiyle yazarsınız.
- Kısıtlı pod standardının kök ve ayrıcalık kapılarını görürsünüz.
- Kyverno ile imza işareti taşımayan podun reddini okursunuz.

## Neden

Deneme podu, skor poduyla aynı ad alanındaydı. Ad alanında NetworkPolicy yoktu. Deneme podu, skorun hata ayıklama kapısına bağlandı ve o kapı küme içinden herkese açıktı. Kapıda ikinci bir kimlik sorusu da yoktu. Nöbetçi, bağlantıyı uygulama günlüğünde gördü. Skorun kendi istek hataları normaldi. Olay, ad alanını güven sınırı sanmaktan çıktı. Ad alanı bir klasördür. İzin, ağ nesnesinde yazılır.

Çalışma zamanı kapısı üç nesneyle kurulur. Ağ politikası gelen ve gideni listeler. Pod güvenlik standardı ayrıcalıklı süreci ve konak ağını keser. Kyverno, imza işareti olmayan podu kabulden döndürür. İşaret, boru hattı cosign doğrulamasını geçtikten sonra yazılır. Kriptografik alan adları kurulu Kyverno sürümünün belgesindedir. Bu sayfa sürüm numarası ve alan adı uydurmaz. Güncel şema kyverno.io belgesindedir.

## Kavram

NetworkPolicy, podlar arası izin listesidir. Pod seçicisi bir grubu seçer. policyTypes altında Ingress ve Egress yazar. İzin, from ve ports alanlarında durur. Tür Ingress yazılıp gelen kural boşsa gelen trafik durur. DNS çıkışı ayrıca yazılır. Kümenin DNS etiketi kurulumdan kurulumuna değişir. Örnek, sık görülen kube-dns etiketini kullanır. Etiket uyuşmazsa pod ad çözemez. Bu, gözlemlenebilir bir hatalıdır. Etiket, kümenin gerçek DNS poduna göre düzeltilir.

Pod Security, pod güvenlik standartlarıdır. restricted profili ayrıcalıklı konteyneri, yetki yükseltmeyi, konak ağını ve konak pidini keser. Bütün yeteneklerin bırakılması ve seccomp profili bu profilin parçasıdır. Namespace etiketindeki enforce alanı, uymayan podu kabul etmez. İmaj kök kullanıcıyla geliyorsa pod açılmaz. İmajın kullanıcı alanı önce düzeltilir. restricted etiket yerinde kalır. Profilin ayrıntısı Kubernetes belgesindedir.

OPA, açık politika aracısıdır. Gatekeeper, OPA'yı Kubernetes kabulüne bağlayan denetleyicidir. Kyverno, politika nesnelerini Kubernetes kaynağı olarak yazan motordur. Laboratuvarın politikası ClusterPolicy türündedir. validationFailureAction alanı Enforce durur. Kural, podda mlops.dev/signed işaretini arar. İşaret yoksa kabul mesajı imza şartını söyler. Üretimde kurulu sürümün imza doğrulama alanları da açılır. Alan adını bu sayfa üretmez. Şema, Kyverno belgesinden kopyalanır.

Üç kapı aynı ad alanında birlikte durur. Ağ politikası komşuyu keser. Pod standardı süreci keser. Kyverno imzasız podu keser. Deneme ad alanı da aynı üçlüyü taşır. Üretim ad alanına politika koyup deneme ad alanını boş bırakmak, deneme podunun yolunu açık bırakır. Her ad alanının sahibi tabloya yazılır.

```mermaid
flowchart LR
  A["İstek"] --> B["Ağ politikası"]
  B --> C["Pod güvenlik"]
  C --> D["Kyverno"]
  D --> E["Konteyner"]
```

Nasıl okunur? İstek önce ağ listesinden, sonra pod standardından, sonra imza politikasından geçer. Konteyner ancak üç kapı da geçilince çalışır.

![İmzasız imajın durduğu saldırı yüzeyi](../assets/svg/s14-1-saldiri.svg)

*Şekil. İmaj kutusu, çalışma zamanında politika ile kapanan sınırdır.*

## Uygulama

Yerel betik ayrıcalıklı, konak ağı açık veya yetenek bırakmayan podu reddeder. Kubernetes örneği skor poduna yalnızca api podundan 8080 ve DNS çıkışı verir. Bulut örneği laboratuvarın Kyverno politikasını gösterir. Politika dosyası depoda labs/14-guvenlik/require-signature.yaml yolundadır.

=== "Yerel"

    ```python
    def pod_kabul(spec: dict) -> None:
        if spec.get("hostNetwork") or spec.get("hostPID") or spec.get("hostIPC"):
            raise ValueError("host agi, pid ve ipc kapali olmali")
        for container in spec.get("containers", []):
            sec = container.get("securityContext") or {}
            if sec.get("privileged"):
                raise ValueError("ayricalikli konteyner reddedildi")
            if sec.get("allowPrivilegeEscalation", True):
                raise ValueError("yetki yukseltme kapali olmali")
            caps = (sec.get("capabilities") or {}).get("drop") or []
            if "ALL" not in caps:
                raise ValueError("tum yetenekler birakilmali")


    if __name__ == "__main__":
        iyi = {
            "containers": [
                {
                    "name": "skor",
                    "securityContext": {
                        "privileged": False,
                        "allowPrivilegeEscalation": False,
                        "capabilities": {"drop": ["ALL"]},
                    },
                }
            ]
        }
        pod_kabul(iyi)
        try:
            pod_kabul({"hostNetwork": True, "containers": []})
            raise SystemExit("host agi gecmemeli")
        except ValueError as exc:
            assert "host" in str(exc)
        print("tamam")
    ```

=== "Kubernetes"

    ```yaml
    apiVersion: networking.k8s.io/v1
    kind: NetworkPolicy
    metadata:
      name: skor-sinir
      namespace: ml-skor
    spec:
      podSelector:
        matchLabels:
          app: skor
      policyTypes:
        - Ingress
        - Egress
      ingress:
        - from:
            - podSelector:
                matchLabels:
                  app: api
          ports:
            - protocol: TCP
              port: 8080
      egress:
        - to:
            - namespaceSelector:
                matchLabels:
                  kubernetes.io/metadata.name: kube-system
              podSelector:
                matchLabels:
                  k8s-app: kube-dns
          ports:
            - protocol: UDP
              port: 53
            - protocol: TCP
              port: 53
    ```

=== "Bulut"

    ```yaml
    apiVersion: kyverno.io/v1
    kind: ClusterPolicy
    metadata:
      name: require-signed-images
    spec:
      validationFailureAction: Enforce
      background: false
      rules:
        - name: check-image-signature-annotation
          match:
            any:
              - resources:
                  kinds: ["Pod"]
          validate:
            message: İmaj cosign imzası olmadan kabul edilmez.
            pattern:
              metadata:
                annotations:
                  mlops.dev/signed: "true"
    ```


!!! warning "Sık yapılan hata"

- DNS çıkışını kapatıp ad çözemeyen podu saldırı sanmak. Çıkış satırındaki etiket kümeye göre düzeltilir.
- Politikayı yalnızca üretim ad alanına koyup deneme ad alanını boş bırakmak. Deneme podu aynı kümede yaşar.

!!! tip "Bulutta yapmak"

Yönetilen Kubernetes aynı NetworkPolicy ve aynı Pod Security etiketini kabul eder. Bulut güvenlik grubu, küme dışındaki yük dengeleyiciyi sınırlar. Küme içi komşu trafiği NetworkPolicy ile yazılır. Kyverno imza alanının adı kurulu sürüme bağlıdır. Alanı kopyalamadan önce Kyverno belgesindeki güncel örneği açın. Sürüm numarasını bu sayfadan almayın.

## Kontrol

- [ ] Ayrıcalıklı ve konak ağı açık podun betikte reddedildiğini gördüm.
- [ ] Skor poduna yalnızca api ve DNS çıkışı yazdım.
- [ ] İmza işaretinin cosign doğrulamasından sonra yazıldığını not ettim.

## Daha fazlası

- [Kyverno belgeleri](https://kyverno.io/docs/)
- [NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [Pod güvenlik standartları](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [OPA belgeleri](https://www.openpolicyagent.org/docs/latest/)
- [Kimlik ve erişim](kimlik.md)
- [Lab](lab.md)
