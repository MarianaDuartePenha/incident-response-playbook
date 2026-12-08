# 04 — Evidência e forense

**Objetivo**: preservar evidências confiáveis para análise técnica, auditoria e eventual medida legal, sem contaminar prova.  
**Responsável principal**: Segurança (custódia) + SRE (coleta técnica).

## Princípios

- **Preservar antes de alterar**: snapshot/log antes de restart, patch ou delete.
- **Registrar tudo**: quem coletou, quando (UTC), de onde, como, hash.
- **Mínimo privilégio**: acesso à evidência restrito; pasta com controle de acesso.
- **Integridade**: SHA-256 de todo artefato; cópia de trabalho separada do original.
- **Sem PII em canal aberto**: evidência com dados pessoais fica em storage restrito.

## O que preservar

| Tipo | Exemplos | Prioridade |
|---|---|---|
| Logs de aplicação | access log, audit log, erro | Alta |
| Logs de infraestrutura | CloudTrail/Audit Logs, VPC Flow, WAF, LB | Alta |
| Estado do sistema | `describe` pod, processos, conexões, env (sem segredos) | Alta |
| Dados afetados | amostra/contagem de registros expostos, query usada | Alta |
| Artefatos de deploy | image digest, commit SHA, IaC aplicado | Alta |
| Memória/disco (quando aplicável) | snapshot EBS, dump memória | Média/Alta |
| Comunicação do incidente | timeline, decisões, tickets | Média |

## Ordem de coleta (volatilidade)

1. Conexões/processos em execução (se host comprometido).
2. Logs de app/container (antes de restart).
3. Logs cloud (CloudTrail/WAF/LB) exportados.
4. Snapshots de disco/DB.
5. Imagens/artefatos de deploy e config.
6. Registros de comunicação.

## Comandos de coleta (exemplos)

```bash
export INC=INC-2026-001
export EVDIR=/evidencias/$INC
mkdir -p $EVDIR/{logs,prints,hashes,db,cloud}

# 1) Metadados
date -u +%FT%TZ | tee $EVDIR/coleta_inicio_utc.txt
whoami | tee $EVDIR/coletor.txt

# 2) Kubernetes
kubectl -n loja01 get pods -o wide > $EVDIR/logs/pods.txt
kubectl -n loja01 describe pod api-7d9f8c-abc123 > $EVDIR/logs/pod-describe.txt
kubectl -n loja01 logs api-7d9f8c-abc123 --all-containers --timestamps > $EVDIR/logs/api.log
kubectl -n loja01 get events --sort-by=.lastTimestamp > $EVDIR/logs/events.txt

# 3) AWS CloudTrail (janela do incidente)
aws cloudtrail lookup-events --start-time 2026-12-07T13:00:00Z --end-time 2026-12-07T15:00:00Z \
  --max-results 50 > $EVDIR/cloud/cloudtrail.json

# 4) WAF/ALB logs: copiar do S3 para pasta de evidência (bucket de logs)
aws s3 cp s3://loja01-logs/waf/2026/12/07/ $EVDIR/cloud/waf/ --recursive

# 5) DB: contagem/escopo (sem extrair PII desnecessária)
psql "$DB_RO_URL" -c "COPY (
  SELECT date_trunc('minute', accessed_at) m, count(*) FROM audit_access_log
  WHERE accessed_at BETWEEN '2026-12-07 13:00+00' AND '2026-12-07 15:00+00'
  GROUP BY 1 ORDER BY 1
) TO STDOUT WITH CSV HEADER" > $EVDIR/db/acessos_por_minuto.csv

# 6) Snapshot (EBS)
aws ec2 create-snapshot --volume-id vol-0abc123def4567890 \
  --description "$INC evidencia" \
  --tag-specifications "ResourceType=snapshot,Tags=[{Key=inc,Value=$INC}]"
```

## Hash e integridade

```bash
# Gerar SHA-256 para todos os arquivos coletados
cd $EVDIR
find . -type f ! -name '*.sha256' -print0 | sort -z | xargs -0 sha256sum > hashes/SHA256SUMS.txt
# Verificar depois
sha256sum -c hashes/SHA256SUMS.txt

# Opcional: assinar o manifesto (GPG/KMS)
# gpg --armor --detach-sign hashes/SHA256SUMS.txt
```

## Cadeia de custódia

Para cada item, registrar em `templates/checklist-evidencias.md`:

| Campo | Valor |
|---|---|
| ID da evidência | EVD-001 |
| Descrição | Log do pod api em 2026-12-07 |
| Origem | cluster prod, namespace loja01 |
| Coletado por | nome/usuário |
| Data/hora UTC | 2026-12-07T14:15:00Z |
| Método | `kubectl logs ...` |
| Local armazenado | `s3://loja01-evidencias/INC-2026-001/` |
| SHA-256 | `<hash>` |
| Acesso concedido a | IC, Segurança, Jurídico |

## O que NÃO fazer

- Não editar arquivos originais (trabalhe em cópia).
- Não executar "limpeza" (apagar logs, rotacionar antes de coletar) sem registrar.
- Não copiar evidência com PII para laptop pessoal/canal público.
- Não confiar só em relógio local; registre UTC e fonte de tempo.
- Não compartilhar segredo encontrado em evidência; trate como comprometido.

## Armazenamento

- Local: bucket restrito `loja01-evidencias` (Block Public Access, versionamento, SSE-KMS, Object Lock quando disponível).
- Acesso: somente papéis autorizados (RACI). Log de acesso habilitado.
- Retenção: conforme política jurídica/compliance (mínimo até encerramento do incidente + prazo legal aplicável).

## Entrega

- [ ] Manifesto `SHA256SUMS.txt` gerado.
- [ ] Cadeia de custódia preenchida.
- [ ] Evidências copiadas para storage restrito.
- [ ] Acesso revisado.
