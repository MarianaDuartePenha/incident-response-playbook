# Incident Response Playbook — loja_01

Playbook operacional de **resposta a incidentes de segurança e vazamento de dados** para
a empresa fictícia `loja_01` (e-commerce/fintech): runbooks acionáveis, templates LGPD,
checklists, métricas e um tabletop completo com linha do tempo.

[![CI](https://github.com/MarianaDuartePenha/incident-response-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/MarianaDuartePenha/incident-response-playbook/actions/workflows/ci.yml)
![Markdown](https://img.shields.io/badge/docs-markdown-blue)
![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-green)

> **Aviso**: conteúdo de portfólio. Não contém dados reais, segredos reais nem referência
> a empresas reais. Credenciais de exemplo usam `AKIAEXAMPLE` / `<REDACTED>`.

## O problema

Vazamento de dados não se resolve com um parágrafo de "boas práticas". Sob pressão, o
time precisa saber **quem decide**, **o que preservar antes de apagar**, **em quanto tempo
conter**, **quando a LGPD obriga a notificar** e **o que dizer ao cliente** — sem vazar
ainda mais PII no chat do incidente.

## A solução

Um playbook em camadas, na ordem em que o incidente acontece: triagem e severidade
S1–S4, contenção, evidência e cadeia de custódia, erradicação, notificação (LGPD art.
48), comunicação e pós-incidente. Cada runbook tem responsável, tempo-alvo, comandos de
exemplo e artefato esperado; o tabletop exercita o processo de ponta a ponta com dados
sintéticos.

## Arquitetura

```text
Sinal (SIEM, DLP, cliente, pesquisador)
        │
        ▼
runbooks/01 detecção e triagem ──► registro (ID, UTC, severidade)
        │
        ▼
runbooks/02 contenção ───────────► parar o sangramento
        │
        ▼
runbooks/04 evidência ───────────► hash + cópia imutável
        │
        ▼
runbooks/03 erradicação/recuperação ──► credenciais novas, testes
        │
        ▼
runbooks/05 notificação ─────────► decisão ANPD/titulares
        │
        ▼
runbooks/06 comunicação ─────────► titulares, imprensa, atendimento
        │
        ▼
runbooks/07 pós-incidente ───────► RCA + ações + métricas
```

Regra de ouro: **conter antes de entender tudo; preservar evidência antes de remediar.**
A ordem dos artefatos e as dependências estão em
[`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Quando usar

- Suspeita ou confirmação de vazamento de dados pessoais (LGPD).
- Comprometimento de credencial, host, container ou conta cloud.
- Exposição acidental de API, bucket, backup ou log.
- Fraude/abuso com impacto a clientes da `loja_01`.

## Como usar em simulação (tabletop)

1. Escolha o cenário: [`tabletop/01-vazamento-base-clientes.md`](tabletop/01-vazamento-base-clientes.md).
2. Nomeie papéis (ver [Matriz RACI](docs/MATRIZ-RACI.md)): IC (Incident Commander), Segurança, SRE/Infra, Engenharia, Jurídico/DPO, Comunicação, Atendimento.
3. Execute em rodada: facilitador lê o próximo evento (T+X), cada papel declara ação, registra decisão e tempo.
4. Use os checklists durante o exercício: [`checklists/durante.md`](checklists/durante.md).
5. Ao final, preencha [`templates/rca.md`](templates/rca.md) e [`templates/registro-incidente.md`](templates/registro-incidente.md).
6. Compare tempos com metas de [`metricas/README.md`](metricas/README.md).

Tempo sugerido: 60–90 minutos. Evidências do exercício: registro preenchido + decisões + gaps.

## Índice

### Runbooks (ordem de execução)
| # | Runbook | Objetivo |
|---|---|---|
| 01 | [Detecção e triagem](runbooks/01-deteccao-e-triagem.md) | Confirmar incidente, classificar severidade S1–S4, abrir registro |
| 02 | [Contenção](runbooks/02-contencao.md) | Parar o sangramento (host, credencial, rede, endpoint) |
| 03 | [Erradicação e recuperação](runbooks/03-erradicacao-recuperacao.md) | Remover causa, rotacionar segredos, restaurar com segurança |
| 04 | [Evidência e forense](runbooks/04-evidencia-e-forense.md) | Preservar prova com hash e cadeia de custódia |
| 05 | [Notificação LGPD](runbooks/05-notificacao-lgpd.md) | Avaliar/comunicar ANPD e titulares (art. 48) |
| 06 | [Comunicação](runbooks/06-comunicacao.md) | Mensagens para titulares, imprensa e atendimento |
| 07 | [Pós-incidente](runbooks/07-pos-incidente.md) | RCA sem culpa, ações, métricas |

### Templates
- [Registro de incidente](templates/registro-incidente.md)
- [RCA (análise de causa raiz)](templates/rca.md)
- [Comunicado a titulares](templates/comunicado-titulares.md)
- [Registro/Comunicação à ANPD](templates/registro-anpd.md)
- [Checklist de evidências](templates/checklist-evidencias.md)

### Checklists
- [Pré-incidente](checklists/pre-incidente.md) — controles que reduzem probabilidade/impacto
- [Durante](checklists/durante.md) — execução rápida sob pressão
- [Depois](checklists/depois.md) — fechamento e aprendizado

### Tabletop
- [01 — Vazamento da base de clientes (e-mail + CPF + endereço)](tabletop/01-vazamento-base-clientes.md)

### Documentação de apoio
- [Arquitetura do playbook](docs/ARCHITECTURE.md)
- [Plano de resposta + exemplo narrado](docs/INCIDENT_RESPONSE.md)
- [Matriz RACI](docs/MATRIZ-RACI.md)
- [Regulatório (LGPD/GDPR/PCI DSS)](docs/REGULATORIO.md)
- [Métricas (MTTD/MTTR/cobertura)](metricas/README.md)

## Como rodar / verificar

Não há serviço nem Docker: é documentação. A verificação roda só com Python 3.12.

```bash
git clone https://github.com/MarianaDuartePenha/incident-response-playbook.git
cd incident-response-playbook
python scripts/check_playbook.py
```

Saída esperada:

```text
arquivos markdown: 23
links relativos verificados: 41
estrutura, termos e links: ok
```

O script confere arquivos obrigatórios, termos proibidos (empresa real e CPF com formato
real) e todos os links relativos. O CI roda exatamente esse comando.

## Decisões técnicas

- **Runbook > ensaio**: cada passo tem responsável, tempo-alvo e artefato, para uso sob
  pressão, não para leitura em momento calmo.
- **Severidade objetiva (S1–S4)**: critérios e metas de contenção reduzem discussão e
  permitem escalar sem depender de julgamento subjetivo.
- **Evidência antes da remediação**: o runbook de contenção proíbe apagar antes da cópia
  forense; sem isso, a investigação e a defesa legal ficam sem prova.
- **LGPD traduzida em decisão**: o template da ANPD força registrar dados afetados,
  titulares, mitigação e justificativa, inclusive quando a decisão é não notificar.
- **Dados sintéticos e CI**: nenhum dado real no repositório; estrutura, termos e links
  são verificados automaticamente para o playbook não apodrecer.

## Segurança

- [`SECURITY.md`](SECURITY.md) — versões, canal de reporte, STRIDE, controles e limites.
- [`docs/INCIDENT_RESPONSE.md`](docs/INCIDENT_RESPONSE.md) — classificação, detecção,
  contenção, notificação e **exemplo narrado** do vazamento da base de clientes.
- Nenhum segredo ou PII real versionado; contatos nos templates são fictícios
  (`*.example`).
- Preservação de evidência com hash e cadeia de custódia em
  [`runbooks/04-evidencia-e-forense.md`](runbooks/04-evidencia-e-forense.md).

## English summary

Incident response playbook for the fictional `loja_01` company. It provides seven
actionable runbooks (detection/triage, containment, evidence, eradication, LGPD
notification, communication, post-incident), LGPD/ANPD templates, RACI, metrics and a
full tabletop exercise with synthetic data. The guiding rule is to contain fast while
preserving evidence before remediation. A dependency-free Python script verifies 23
Markdown files, 41 relative links, required artifacts and forbidden terms in CI.
