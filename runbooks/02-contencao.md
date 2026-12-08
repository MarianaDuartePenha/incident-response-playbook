# 02 — Contenção

**Objetivo**: parar a exposição/exfiltração e limitar blast radius, sem destruir evidências.  
**Tempo alvo**: S1 ≤ 15 min, S2 ≤ 30 min.  
**Responsável principal**: SRE/Infra (execução) sob coordenação do IC.

> Regra: antes de reiniciar/destruir, capture evidência mínima (runbook 04). Se houver risco ativo de exfiltração, contenha primeiro e registre o que foi perdido.

## A. Isolar host/container comprometido

```bash
# Kubernetes: isolar pod (remove do Service mas mantém rodando para forense)
kubectl -n loja01 label pod api-7d9f8c-abc123 quarantine=true --overwrite
kubectl -n loja01 patch service api -p '{"spec":{"selector":{"app":"api","quarantine":"not-true"}}}'
# Capturar estado antes de matar
kubectl -n loja01 describe pod api-7d9f8c-abc123 > /evidencias/$INC/logs/pod-describe.txt
kubectl -n loja01 logs api-7d9f8c-abc123 --all-containers > /evidencias/$INC/logs/pod.log

# AWS EC2: isolar via security group de quarentena (sem inbound/outbound)
aws ec2 modify-instance-attribute --instance-id i-0abc123def4567890 \
  --groups sg-QUARANTINE_NO_TRAFFIC
# Snapshot do disco antes de qualquer ação
aws ec2 create-snapshot --volume-id vol-0abc123def4567890 \
  --description "INC-2026-001 evidencia" \
  --tag-specifications 'ResourceType=snapshot,Tags=[{Key=inc,Value=INC-2026-001}]'
```

## B. Revogar credenciais

```bash
# AWS: desativar access key comprometida
aws iam update-access-key --user-name loja01-ci --access-key-id AKIAEXAMPLE --status Inactive
# Listar e invalidar sessões de role assumida (força re-assume)
aws iam attach-role-policy --role-name loja01-api-role \
  --policy-arn arn:aws:iam::aws:policy/AWSDenyAll  # contenção extrema; reverter depois

# Rotacionar segredo no Secrets Manager
aws secretsmanager rotate-secret --secret-id loja01/prod/db-password
# Ou atualizar valor (quando rotação automática não existe)
aws secretsmanager put-secret-value --secret-id loja01/prod/api-key \
  --secret-string '<REDACTED_NEW_VALUE>'

# GCP: desativar chave de service account
gcloud iam service-accounts keys disable KEY_ID \
  --iam-account=loja01-api@projeto-loja01.iam.gserviceaccount.com

# Kubernetes: remover secret e forçar rollout
kubectl -n loja01 delete secret api-db-credentials
kubectl -n loja01 create secret generic api-db-credentials --from-literal=password='<REDACTED>'
kubectl -n loja01 rollout restart deploy/api
```

## C. Bloquear rede / WAF / IP

```bash
# AWS WAFv2: bloquear IP em IP set (exemplo via CLI)
aws wafv2 update-ip-set --name loja01-blocklist --scope REGIONAL \
  --id 1234abcd-0000-0000-0000-000000000000 \
  --lock-token "$(aws wafv2 get-ip-set --name loja01-blocklist --scope REGIONAL --id 1234abcd-0000-0000-0000-000000000000 --query LockToken --output text)" \
  --addresses 198.51.100.10/32

# AWS Security Group: remover regra de exposição pública
aws ec2 revoke-security-group-ingress --group-id sg-0abc123 \
  --protocol tcp --port 5432 --cidr 0.0.0.0/0

# Nginx/edge: bloqueio emergencial (temporário)
# location /api/customers/export { deny all; return 403; }
# depois: nginx -t && nginx -s reload
```

## D. Desativar endpoint/feature comprometida

```bash
# Feature flag (exemplo via API interna/config)
curl -X PUT https://config.loja01.internal/flags/customers-export \
  -H "Authorization: Bearer $ADMIN_TOKEN" \
  -d '{"enabled":false,"reason":"INC-2026-001"}'

# Kubernetes: escalar deployment suspeito para zero (após coletar logs)
kubectl -n loja01 scale deploy/export-worker --replicas=0

# API Gateway: desabilitar rota/stage (AWS)
aws apigatewayv2 update-route --api-id a1b2c3d4 --route-id r1t2y3 \
  --route-key "GET /customers/export" --no-api-key-required
# Ou desabilitar stage inteiro (mais drástico)
aws apigatewayv2 update-stage --api-id a1b2c3d4 --stage-name prod \
  --description "Desabilitado INC-2026-001"
```

## E. Conter vazamento de dados (específico)

| Cenário | Ação imediata | Responsável |
|---|---|---|
| Bucket S3 público | Bloquear acesso público + remover policy pública | SRE |
| Banco exposto | Remover SG público, rotacionar senha, revogar usuários | DBA/SRE |
| Token/chave em git | Revogar token no provedor, invalidar sessões, remover do histórico só após evidência | Engenharia |
| Export endpoint abusado | Desabilitar endpoint, revogar tokens usados, bloquear IPs | SRE/Segurança |

```bash
# S3: bloquear acesso público na conta/bucket
aws s3control put-public-access-block --account-id 123456789012 \
  --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
aws s3api put-bucket-policy --bucket loja01-backups --policy file://policy-deny-all.json

# Invalidar tokens JWT (estratégia: bump de versão de chave / blacklist)
# Exemplo: rotacionar signing key e forçar re-login
kubectl -n loja01 rollout restart deploy/auth
```

## Checklist de saída da contenção

- [ ] Exfiltração/exposição interrompida (confirmar com métrica/log).
- [ ] Credenciais comprometidas desativadas/rotacionadas.
- [ ] Evidência preservada antes de destruir recurso.
- [ ] Ações registradas com hora UTC e executor.
- [ ] IC comunicou status: "contido" / "parcialmente contido" / "não contido".
- [ ] Próximo passo: runbook 03 (erradicação) e 04 (evidência) em paralelo.
