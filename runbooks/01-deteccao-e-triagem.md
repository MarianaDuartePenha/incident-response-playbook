# 01 — Detecção e triagem

**Objetivo**: confirmar se há incidente, limitar incerteza, classificar severidade, abrir registro e acionar pessoas certas.  
**Tempo alvo**: triagem inicial em até 10 minutos após alerta.  
**Responsável principal**: Analista de plantão (Segurança/SRE) → escala para Incident Commander (IC).

## Fontes de sinal

| Fonte | Exemplo de sinal | Onde olhar | Responsável |
|---|---|---|---|
| SIEM/alertas | pico de 5xx/401, acesso anômalo, regra WAF | SIEM, dashboard `loja01-api` | SRE/Segurança |
| Logs de app | leitura massiva de `customers` por um único token | CloudWatch/Stackdriver/ELK | SRE |
| WAF/CDN | burst de requests em `/api/customers/export` | Console WAF / logs | SRE |
| Cloud audit | `GetObject` em massa no bucket `loja01-backups` | CloudTrail / Audit Logs | Segurança |
| Suporte/cliente | "recebi e-mail com meus dados" / "minha conta vazou" | Zendesk/Jira | Atendimento |
| Externo | pesquisador, CERT, mídia | e-mail `security@loja01.example` | Segurança |
| Detecção de segredo | chave exposta em repo/log | gitleaks/trufflehog/alerta GitHub | Engenharia |

## Passo a passo (triagem)

### 1) Registrar e assumir (T+0 a T+2 min)
- Responsável: Plantonista.
- Ação: abrir `templates/registro-incidente.md` com ID `INC-AAAA-NNN`, hora UTC, fonte do alerta.
- Comando (criar pasta de evidência local segura):
  ```bash
  export INC=INC-2026-001
  mkdir -p /evidencias/$INC/{logs,prints,hashes,db}
  echo "aberto_utc=$(date -u +%FT%TZ) fonte=alerta-siem" > /evidencias/$INC/metadados.txt
  ```

### 2) Confirmar o sinal (T+2 a T+5 min)
- Responsável: SRE/Segurança.
- Objetivo: distinguir falso positivo de incidente real.

Consultas de exemplo (ajustar ao ambiente):

```sql
-- Leitura massiva de clientes (Postgres)
SELECT user_id, count(*) AS leituras, min(created_at), max(created_at)
FROM audit_access_log
WHERE resource = 'customers' AND created_at > now() - interval '30 minutes'
GROUP BY user_id
HAVING count(*) > 500
ORDER BY leituras DESC;
```

```bash
# AWS CloudTrail: acessos S3 suspeitos (exemplo)
aws cloudtrail lookup-events \
  --lookup-attributes AttributeKey=EventName,AttributeValue=GetObject \
  --max-results 50 \
  --query 'Events[].CloudTrailEvent' --output text | jq '. | {time:eventTime,user:userIdentity.arn,request:requestParameters}'

# WAF (AWS WAFv2) - top IPs bloqueados/permitidos (via logs no Athena/CloudWatch)
# Exemplo CloudWatch Insights:
# fields @timestamp, httpRequest.clientIp, httpRequest.uri, action
# | filter httpRequest.uri like /customers/
# | stats count() as hits by httpRequest.clientIp
# | sort hits desc | limit 20
```

```bash
# Kubernetes: quem acessou o pod/secret recentemente (audit log do cluster)
kubectl -n loja01 auth can-i --list --as=system:serviceaccount:loja01:api
kubectl -n loja01 get events --sort-by=.lastTimestamp | tail -n 50
```

### 3) Classificar severidade (T+5 a T+10 min)

| Severidade | Critério objetivo | Exemplos loja_01 | Meta contenção | Meta comunicação |
|---|---|---|---|---|
| **S1 — Crítica** | Vazamento confirmado de PII/sensível em escala, fraude ativa, credencial raiz comprometida | Dump de base de clientes (CPF/e-mail/endereço) exposto; chave AWS com uso malicioso | 15 min | IC + DPO imediato; titulares/ANPD conforme avaliação em horas |
| **S2 — Alta** | Exposição provável com risco relevante, sem confirmação de exfiltração completa | Bucket de backup público por 2h; token de serviço vazado | 30 min | IC + DPO no mesmo dia |
| **S3 — Média** | Incidente contido/localizado, sem PII confirmada | IDOR explorado em 1 conta; brute force bloqueado | 2 h | Time técnico + gestor |
| **S4 — Baixa** | Anomalia, tentativa frustrada, falso positivo com lição | Scan de porta; alerta inválido | 1 dia útil | Registro apenas |

**Regra**: na dúvida entre dois níveis, classifique pelo maior e rebaixe com evidência.

### 4) Acionar

| Severidade | Quem acionar (imediato) | Canal |
|---|---|---|
| S1 | IC, Segurança, SRE, Engenharia dona do serviço, DPO/Jurídico, Comunicação, Atendimento | PagerDuty/telefone + canal de incidente |
| S2 | IC, Segurança, SRE, Engenharia | PagerDuty + chat incidente |
| S3 | Segurança/SRE, Engenharia | Ticket + chat do time |
| S4 | Plantonista | Ticket |

### 5) Abrir canal e registrar

```text
Canal: #inc-2026-001 (privado, necessidade de saber)
Pauta fixa da primeira mensagem:
- ID / Severidade / Status
- O que sabemos (fatos)
- O que não sabemos
- Próxima ação + responsável + hora
- Link do registro
```

### 6) Critério de saída da triagem

- [ ] Registro criado com hora UTC.
- [ ] Severidade definida e justificada.
- [ ] IC nomeado (S1/S2).
- [ ] Contenção iniciada (runbook 02).
- [ ] Evidências iniciais preservadas (runbook 04).
