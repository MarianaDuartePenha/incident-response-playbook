# Matriz RACI — Resposta a incidentes (loja_01)

**R** = Responsible (executa) | **A** = Accountable (decide/dono final) | **C** = Consulted | **I** = Informed

| Atividade | IC | Segurança | SRE/Infra | Engenharia | DPO/Jurídico | Comunicação | Atendimento | Diretoria |
|---|---|---|---|---|---|---|---|---|
| Declarar incidente / severidade | A | R | C | C | C | I | I | I |
| Abrir registro e timeline | R | C | C | C | I | I | I | I |
| Contenção técnica (host/credencial/rede) | A | C | R | R | I | I | I | I |
| Preservação de evidências | A | R | R | C | C | I | I | I |
| Erradicação/correção | A | C | R | R | I | I | I | I |
| Recuperação/volta ao ar | A | C | R | R | I | I | I | I |
| Avaliação de risco LGPD | C | C | I | I | A/R | C | I | I |
| Decisão de notificar ANPD/titulares | C | C | I | I | A | C | I | I |
| Envio comunicação a titulares | C | C | I | I | A | R | C | I |
| Resposta a imprensa/público | C | C | I | I | C | R | I | A |
| Script de atendimento | C | C | I | I | C | A | R | I |
| RCA e ações corretivas | A | R | R | R | C | I | I | I |
| Métricas e fechamento | A | R | C | C | C | I | I | I |

## Contatos (fictícios)

| Papel | Contato | Escalonamento |
|---|---|---|
| Plantão Segurança/SRE | oncall@loja01.example | PagerDuty |
| Incident Commander | ic@loja01.example | telefone de plantão |
| DPO/Encarregado | privacidade@loja01.example | +55 11 0000-0000 (fictício) |
| Jurídico | juridico@loja01.example | e-mail + telefone |
| Comunicação | comunicacao@loja01.example | chat corporativo |
