# Política de Segurança — incident-response-playbook

## Versões suportadas

| Versão | Suporte |
|--------|---------|
| 1.0.x  | ✅       |

## Como reportar uma vulnerabilidade

Este repositório é documentação (runbooks, templates e um tabletop). Uma
"vulnerabilidade" aqui é, por exemplo: um comando destrutivo recomendado sem aviso,
um template que induza a vazar PII, ou uma orientação legal incorreta.

- Canal: `security@loja01.example` (fictício, deste portfólio).
- Confirmação de recebimento em até **2 dias úteis**.
- Correção de orientação crítica em até **7 dias**; demais em até **30 dias**.
- Disclosure coordenada em **90 dias** ou antes, por acordo.
- Não abra issue pública com detalhe explorável ou com dado pessoal real.

## Modelo de ameaças (STRIDE)

| Ameaça | Cenário neste playbook | Controle | Onde está |
|---|---|---|---|
| Spoofing | Alguém se passa por IC ou DPO no canal do incidente | papéis e canais definidos na matriz RACI | `docs/MATRIZ-RACI.md` |
| Tampering | Runbook editado durante o incidente para esconder erro | histórico do Git + revisão obrigatória | `.github/workflows/ci.yml` |
| Repudiation | "Não fui eu que autorizei o comunicado" | registro com hora UTC, responsável e motivo | `templates/registro-incidente.md` |
| Information disclosure | PII colada em ticket/chat público | regra "sem PII em canal aberto"; referência por ID | `README.md`, `runbooks/06-comunicacao.md` |
| Information disclosure | Template com CPF/e-mail de exemplo real | exemplos sintéticos e verificação no CI | `scripts/check_playbook.py` |
| Denial of service | Ordem errada de contenção destrói evidência | "preservar antes de remediar" nos runbooks 02/04 | `runbooks/02-contencao.md`, `runbooks/04-evidencia-e-forense.md` |
| Elevation of privilege | Acesso amplo ao canal/registro do incidente | necessidade de saber + canal privado | `runbooks/01-deteccao-e-triagem.md` |
| Erro humano | Comando `rm`/`delete` sem snapshot | avisos explícitos e checklist de evidências | `checklists/durante.md` |

## Controles implementados

- [x] Nenhum dado real, segredo real ou nome de empresa real no repositório — `scripts/check_playbook.py`
- [x] Exemplos usam domínio `loja_01` e credenciais fictícias (`AKIAEXAMPLE`) — `tabletop/`
- [x] Estrutura e links relativos verificados no CI — `scripts/check_playbook.py`
- [x] Templates de registro, RCA, comunicado e ANPD versionados — `templates/`
- [x] Regra de não colar PII em canais abertos — `README.md`, `runbooks/06-comunicacao.md`
- [x] Preservação de evidência antes da remediação — `runbooks/04-evidencia-e-forense.md`
- [x] Notificação LGPD art. 48 com prazo e decisão registrada — `runbooks/05-notificacao-lgpd.md`
- [x] Matriz RACI e critérios objetivos de severidade S1–S4 — `docs/MATRIZ-RACI.md`, `runbooks/01-deteccao-e-triagem.md`
- [x] `.env.example` documenta apenas placeholders de contato — `.env.example`
- [x] CI sem credenciais, com permissão só de leitura — `.github/workflows/ci.yml`

## Dados tratados

| Dado | Classificação | Onde | Observação |
|---|---|---|---|
| Nome de papéis (IC, DPO…) | Público | docs | não identifica pessoa real |
| `security@loja01.example` | Público (fictício) | docs | domínio de exemplo |
| Exemplos de PII no tabletop | Sintético | `tabletop/` | não corresponde a pessoa real |
| Relatos de incidente reais | Pessoal/sensível | **fora do repositório** | ficam no sistema de registro com acesso restrito |
| Chaves/credenciais | Segredo | **não existem aqui** | exemplos são `AKIAEXAMPLE`/`<REDACTED>` |

O repositório **não** deve receber dados de um incidente real. O registro real vive no
sistema da empresa, com controle de acesso, retenção e trilha de auditoria próprios.

## Limites conhecidos

- O playbook não substitui assessoria jurídica; prazos e textos precisam de validação do
  DPO/Jurídico na empresa.
- Comandos de cloud são exemplos; nomes de bucket, conta e região mudam por ambiente.
- O tabletop é fictício e não prova que a empresa executa o processo sob pressão.
- Não há integração com PagerDuty, SIEM ou DLP; a detecção depende da plataforma real.
- Métricas (MTTD/MTTR) são metas, não medições de produção.

## Verificação local

```bash
python scripts/check_playbook.py
```

O script confere arquivos obrigatórios, termos proibidos e links relativos. O CI roda a
mesma verificação e não usa segredos.
