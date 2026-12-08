# Checklist — Pré-incidente

**Responsável**: Segurança + SRE + Engenharia (revisão mensal/trimestral)

## Controles técnicos

- [ ] Backups testados (restore) nos últimos 30 dias; RPO/RTO definidos.
- [ ] MFA obrigatório para console cloud, e-mail, VPN e repositórios.
- [ ] Least privilege: IAM revisado; sem `*:*` em produção; chaves antigas desativadas.
- [ ] Logging habilitado: CloudTrail/Audit Logs, WAF, LB, app audit log, DB audit (quando aplicável).
- [ ] Retenção de logs definida (mín. 90 dias online ou conforme política).
- [ ] Alertas ativos: falha de login, acesso anômalo, erro 5xx, leitura massiva, mudança IAM.
- [ ] Segredos em cofre (não em git); rotação documentada.
- [ ] Criptografia em repouso e trânsito habilitada.
- [ ] S3/Storage com Block Public Access por padrão.
- [ ] Endpoint de exportação com auth, RBAC, rate limit e auditoria.

## Processo

- [ ] Runbooks revisados e conhecidos pelo on-call.
- [ ] Canal de incidente e pager definidos.
- [ ] Lista de contatos (IC, DPO, Jurídico, Comunicação) atualizada.
- [ ] Template de registro testado.
- [ ] Tabletop realizado no último trimestre.
- [ ] Política de retenção/anonimização de PII publicada.

## Verificação rápida

```bash
# AWS: access keys antigas
aws iam generate-credential-report && aws iam get-credential-report --output text | base64 -d | head

# AWS: buckets públicos
aws s3control get-public-access-block --account-id 123456789012

# K8s: secrets e acessos
kubectl get secrets -A | wc -l
kubectl auth can-i --list --as=system:serviceaccount:loja01:api -n loja01
```
