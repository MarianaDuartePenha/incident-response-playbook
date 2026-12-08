# Arquitetura do playbook

Este repositório não é um serviço: é um **sistema de documentação operacional**. A
"arquitetura" é a organização dos artefatos e o caminho que uma pessoa percorre durante
um incidente.

## Estrutura

```text
README.md                     porta de entrada: quando usar, índice, princípios
SECURITY.md                   política de segurança do próprio playbook
docs/
  ARCHITECTURE.md             este documento
  INCIDENT_RESPONSE.md        plano consolidado + exemplo narrado
  MATRIZ-RACI.md              papéis, decisões e escalonamento
  REGULATORIO.md              LGPD/GDPR/PCI DSS e prazos
runbooks/
  01-deteccao-e-triagem.md    confirmar, classificar S1–S4, abrir registro
  02-contencao.md             parar o sangramento
  03-erradicacao-recuperacao.md  remover causa, rotacionar, restaurar
  04-evidencia-e-forense.md   preservar prova e cadeia de custódia
  05-notificacao-lgpd.md      decidir e registrar ANPD/titulares
  06-comunicacao.md           mensagens para titulares, imprensa, atendimento
  07-pos-incidente.md         RCA sem culpa, ações, métricas
templates/                    registro, RCA, comunicado, ANPD, evidências
checklists/                   pré, durante e depois
metricas/                     MTTD, MTTR, cobertura, definições
tabletop/                     exercício de mesa com injetos e critérios
scripts/check_playbook.py     verificação de estrutura, termos e links
```

## Fluxo de uso

```text
Sinal (SIEM, cliente, pesquisador, DLP)
        │
        ▼
runbooks/01 detecção e triagem ──► registro do incidente (ID, UTC, severidade)
        │                                   │
        ▼                                   │
runbooks/02 contenção ◄─────────────────────┤ (S1/S2: IC nomeado)
        │                                   │
        ▼                                   │
runbooks/04 evidência ──► hash + cópia imutável
        │
        ▼
runbooks/03 erradicação e recuperação ──► credenciais novas, testes
        │
        ▼
runbooks/05 notificação ──► decisão ANPD/titulares (LGPD art. 48)
        │
        ▼
runbooks/06 comunicação ──► titulares, imprensa, atendimento
        │
        ▼
runbooks/07 pós-incidente ──► RCA + ações com dono/prazo + métricas
```

Regra de ouro: **conter antes de entender tudo; preservar evidência antes de remediar.**
O fluxo não é estritamente linear — contenção e evidência podem ocorrer em paralelo, mas
nenhuma remediação destrutiva acontece antes da cópia forense.

## Dependências entre artefatos

| Artefato | Depende de | Produz |
|---|---|---|
| Runbooks 01–07 | `docs/MATRIZ-RACI.md` | decisões e registro |
| `templates/registro-incidente.md` | runbook 01 | linha do tempo auditável |
| `templates/checklist-evidencias.md` | runbook 04 | hashes e cadeia de custódia |
| `templates/registro-anpd.md` | runbooks 05, `docs/REGULATORIO.md` | decisão de notificação |
| `templates/comunicado-titulares.md` | runbook 06 | texto aprovado pelo DPO |
| `templates/rca.md` | runbook 07 | ações preventivas |
| `tabletop/` | todos os anteriores | lacunas e treino do time |

## Princípios de desenho

- **Acionável, não ensaístico**: cada passo tem responsável, tempo-alvo e artefato.
- **Severidade objetiva**: S1–S4 com critérios e metas de contenção, para evitar
  discussão sob pressão.
- **Rastreabilidade**: hora UTC, responsável e motivo em toda decisão.
- **Privacidade por padrão**: nenhum dado real no repositório; PII só em sistema com
  acesso restrito.
- **Verificável**: estrutura, termos proibidos e links são checados no CI.

## Como o CI valida

`scripts/check_playbook.py`:

1. confere a existência dos arquivos obrigatórios (README, SECURITY, docs, runbooks,
   templates, checklists, tabletop, métricas);
2. falha se encontrar o nome da empresa real ou um CPF/e-mail de exemplo com formato real
   nos arquivos versionados;
3. percorre todos os links relativos em Markdown e falha se o destino não existir.

O workflow `.github/workflows/ci.yml` roda esse script com permissão de leitura. Não há
segredo, deploy nem acesso à rede além do checkout.
