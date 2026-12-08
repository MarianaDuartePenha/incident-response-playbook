# 07 — Pós-incidente

**Objetivo**: aprender com o incidente, corrigir causas sistêmicas e reduzir recorrência, sem busca por culpados.  
**Responsável principal**: IC + dono do serviço. **Apoio**: Segurança, SRE, Engenharia, DPO.

## 1. RCA sem culpa (blameless)

Prazo: rascunho em até 5 dias úteis (S1/S2), 10 dias úteis (S3).

Regras:
- Foco em sistema, processo e controles (não em indivíduo).
- Basear em evidências (logs, timeline, mudanças).
- Separar fato, hipótese e decisão.

Perguntas:
- O que aconteceu (timeline factual)?
- Por que o controle não detectou/preveniu?
- Por que o impacto foi desse tamanho?
- O que funcionou bem na resposta?
- O que precisamos mudar (técnico/processo)?

## 2. Ações corretivas

Cada ação deve ter: dono, prazo, prioridade, critério de aceite.

| Ação | Dono | Prazo | Prioridade | Critério de aceite |
|---|---|---|---|---|
| Corrigir ACL para whitelist | Eng. Payments | D+2 | P0 | Teste de regressão passa no CI |
| Alerta de divergência customer_id | SRE | D+3 | P0 | Alerta dispara em simulação |
| Revisar acessos ao bucket de logs | Segurança | D+5 | P1 | Access review concluído |
| Treinar on-call no playbook | IC | D+10 | P1 | Tabletop realizado e registrado |

## 3. Métricas (obrigatórias)

Calcular e registrar no incidente:

| Métrica | Definição | Como medir |
|---|---|---|
| MTTD | Tempo entre início do incidente e detecção | `detectado_utc - inicio_utc` |
| MTTA | Tempo entre alerta e acionamento humano | `ack_utc - alerta_utc` |
| MTTContain | Tempo até contenção efetiva | `contencao_utc - detectado_utc` |
| MTTR | Tempo até recuperação/serviço seguro | `recuperado_utc - detectado_utc` |
| % com runbook seguido | Passos críticos executados | checklist concluído / checklist total |
| Recorrência | Incidentes mesma causa em 90 dias | contagem por categoria de causa |

Metas de referência (loja_01): ver `metricas/README.md`.

## 4. Revisões obrigatórias

- [ ] Atualizar runbook afetado.
- [ ] Atualizar detecção/alerta (regra SIEM, query).
- [ ] Atualizar testes automatizados.
- [ ] Revisar acessos/segredos expostos.
- [ ] Revisar contratos de terceiros (se aplicável).
- [ ] Registrar lições aprendidas.

## 5. Fechamento do incidente

Fechar apenas quando:
- [ ] Contenção e recuperação concluídas.
- [ ] Notificações decididas/executadas (se aplicável).
- [ ] Evidências armazenadas com hash/custódia.
- [ ] RCA escrito e aprovado.
- [ ] Ações corretivas criadas com dono e prazo.
- [ ] Métricas preenchidas.

## 6. Template de resumo executivo

```text
Incidente: INC-AAAA-NNN (Sx)
Período: início UTC -> recuperação UTC
Impacto: [sistemas/dados/titulares]
Causa raiz: [resumo]
Contenção: [o que foi feito]
Notificação: [ANPD/titulares/não aplicável + motivo]
Ações: [3 principais ações com dono/prazo]
Métricas: MTTD=..., MTTR=...
```
