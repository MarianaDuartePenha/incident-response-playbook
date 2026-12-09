# Modelo de Segurança — incident-response-playbook

Este repositório é **documentação**. O ativo a proteger não é um banco de dados, e sim a
confiabilidade do próprio processo: um runbook errado, um template que vaze PII ou uma
orientação legal incorreta podem causar dano durante um incidente real.

## 1. Classificação dos dados

| Dado | Classificação | Controle |
|---|---|---|
| Textos de runbook e checklists | Público | revisão por PR, histórico no Git |
| Papéis (IC, DPO, jurídico) | Público | não identificam pessoa real |
| `security@loja01.example` | Público (fictício) | domínio de exemplo, sem caixa real |
| Exemplos de PII no tabletop | Sintético | nomes, e-mails e documentos fictícios |
| Relato real de incidente | Pessoal/sensível | **fora do repositório**, em sistema com acesso restrito |
| Credenciais e chaves | Segredo | não existem aqui; exemplos usam `AKIAEXAMPLE`/`<REDACTED>` |

Regra dura: o repositório **não** recebe dados de um incidente real. O registro vivo fica
no sistema da empresa, com controle de acesso, retenção e trilha de auditoria próprios.

## 2. Fronteira de confiança

```
Colaborador ──► PR/revisão ──► CI (estrutura, links, termos proibidos) ──► main
     │                                                                       │
     └──────────────► canal do incidente (privado, fora do Git) ◄────────────┘
```

- Entrada não confiável: qualquer texto, link ou comando enviado por PR.
- O CI só valida forma (estrutura, links, termos); a revisão humana valida conteúdo.
- O canal do incidente é privado e não usa este repositório como armazenamento.

## 3. Controles por arquivo

| Controle | Arquivo |
|---|---|
| Termos proibidos e PII sintética | `scripts/check_playbook.py` |
| Estrutura obrigatória e links relativos | `scripts/check_playbook.py` |
| Papéis e decisão (RACI) | `docs/MATRIZ-RACI.md` |
| Preservação de evidência antes da remediação | `runbooks/02-contencao.md`, `runbooks/04-evidencia-e-forense.md` |
| Notificação LGPD art. 48 | `runbooks/05-notificacao-lgpd.md`, `templates/registro-anpd.md` |
| Comunicação sem PII | `runbooks/06-comunicacao.md`, `templates/comunicado-titulares.md` |
| Registro e RCA versionados | `templates/registro-incidente.md`, `templates/rca.md` |
| CI sem credenciais e com permissão de leitura | `.github/workflows/ci.yml` |

## 4. Segredos

Não há segredo real no repositório. `.env.example` contém apenas placeholders de contato
(`security@loja01.example`, telefone fictício). `.env` está no `.gitignore`.

## 5. Ameaças residuais

- **Erro humano sob pressão**: o playbook reduz, mas não elimina decisões erradas; por
  isso há checklist e dupla aprovação para ações destrutivas.
- **Orientação legal desatualizada**: prazos e textos da LGPD precisam de validação do
  DPO/Jurídico; o repositório não substitui assessoria jurídica.
- **Comandos de cloud genéricos**: nomes de bucket, conta e região mudam por ambiente.
- **Tabletop fictício**: prova o processo em ensaio, não em produção sob estresse real.
- **Sem integração com SIEM/PagerDuty/DLP**: detecção depende da plataforma da empresa.

## 6. Não objetivo

- Não armazenar dados de incidentes reais.
- Não substituir jurídico, DPO ou ferramenta de gestão de incidentes.
- Não automatizar contenção em produção (as ações continuam manuais e auditadas).
