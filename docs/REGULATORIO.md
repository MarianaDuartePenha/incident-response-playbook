# Regulatório — LGPD, ANPD, GDPR e PCI DSS

Referência de apoio ao playbook de resposta a incidentes da `loja_01`. Não é parecer
jurídico: é um guia operacional para o time saber **o que fazer e quando**.

## 1. LGPD (Lei 13.709/2018)

### Definições que importam no incidente

| Termo | Definição | Exemplo na `loja_01` |
|---|---|---|
| Dado pessoal | informação relacionada a pessoa natural identificada ou identificável | e-mail, CPF, endereço, telefone |
| Dado pessoal sensível | origem racial/étnica, saúde, biometria, etc. | não tratado no e-commerce |
| Titular | pessoa natural a quem se referem os dados | cliente |
| Controlador | quem decide sobre o tratamento | `loja_01` |
| Operador | quem trata em nome do controlador | provedor de nuvem/e-mail |
| Incidente | evento que pode acarretar risco/dano aos titulares | vazamento da base |

### Base legal (art. 7º)

O e-commerce normalmente se apoia em **execução de contrato** (art. 7º, V) e
**cumprimento de obrigação legal** (art. 7º, II, ex.: fiscal). Marketing depende de
**consentimento** ou legítimo interesse, com opt-out. Isso define o que pode ser
retido e por quanto tempo.

### Segurança e boas práticas (arts. 46–47)

- Adotar medidas técnicas e administrativas de proteção (criptografia, controle de
  acesso, segregação, testes).
- Prevenir incidentes; em caso de falha, mitigar.
- Privacy by design e by default.

### Comunicação de incidente (art. 48)

O controlador deve comunicar **ANPD** e **titular** quando o incidente puder acarretar
**risco ou dano relevante**.

**Prazo:** a LGPD fala em "prazo razoável"; a Resolução CD/ANPD nº 15/2024 orienta
**até 3 dias úteis** contados do conhecimento do incidente.

**Conteúdo mínimo (art. 48, §1º):**

1. Descrição da natureza dos dados afetados.
2. Informações sobre os titulares envolvidos.
3. Medidas técnicas de segurança usadas (e falhas).
4. Riscos relacionados ao incidente.
5. Motivo da demora, se a comunicação não foi imediata.
6. Medidas adotadas para reverter/mitigar.

**Registro:** manter registro do incidente mesmo quando não houver obrigação de
comunicar, com justificativa da decisão.

**DPO (art. 41):** canal público; aqui `dpo@loja01.example` (fictício). O DPO orienta,
mas a decisão de comunicar é do controlador.

### Sanções (art. 52)

Advertência, multa de até 2% do faturamento (limitada a R$ 50 milhões por infração),
publicização, bloqueio/eliminação de dados. A cooperação e a resposta rápida pesam.

## 2. ANPD — o que a autoridade espera

- Comunicação objetiva, sem especulação, com cronologia.
- Medidas de contenção demonstráveis.
- Comunicação aos titulares em linguagem clara.
- Cooperação e registro de evidências.
- Ações de prevenção após o incidente.

Checklist operacional: `templates/registro-anpd.md`.

## 3. GDPR (referência internacional)

| Item | GDPR | LGPD |
|---|---|---|
| Prazo de notificação | 72 horas à autoridade | ~3 dias úteis (ANPD) |
| Notificação ao titular | se alto risco | se risco/dano relevante |
| Multa | até 4% do faturamento global ou €20 mi | até 2% (limite R$ 50 mi) |
| DPO | obrigatório em alguns casos | encarregado indicado |

Para clientes na UE, aplicar o prazo mais restritivo (**72h**) e avaliar o lead
supervisory authority.

## 4. PCI DSS (dados de cartão)

- PAN, CVV, validade e nome do portador **nunca** devem ser armazenados pela `loja_01`;
  a tokenização é do adquirente.
- Se houver armazenamento, o escopo PCI DSS completo se aplica (criptografia,
  segmentação, auditoria, scan trimestral).
- Incidente com dado de cartão exige notificação às bandeiras/adquirente além da ANPD.

## 5. Matriz "há obrigação de comunicar?"

| Situação | ANPD | Titulares | Observação |
|---|---|---|---|
| CPF + endereço + telefone expostos | Sim | Sim | risco de fraude/engenharia social |
| Somente e-mail de marketing | Avaliar | Avaliar | risco baixo, registrar decisão |
| Dados criptografados com chave não exposta | Avaliar | Avaliar | risco reduzido; documentar |
| Acesso indevido sem cópia confirmada | Avaliar | Avaliar | depende de risco |
| Dados de cartão (PAN/CVV) | Sim | Sim | + bandeiras/adquirente |

A decisão e a justificativa vão para o `templates/registro-incidente.md`.

## 6. Retenção e descarte

- Dados fiscais: guardar pelo prazo legal (5 anos, em regra).
- Dados de marketing: enquanto houver base legal; descartar após opt-out.
- Logs com PII: evitar; se inevitável, prazo curto e acesso restrito.
- Backups: criptografados, com política de expiração e teste de restauração.

## 7. Referências

- LGPD: Lei nº 13.709/2018, arts. 7º, 41, 46–48, 52.
- ANPD: Resolução CD/ANPD nº 15/2024 (comunicação de incidentes).
- GDPR: Regulamento (UE) 2016/679, arts. 33–34.
- PCI DSS: requisito 3 (proteção de dados armazenados) e 12 (resposta a incidentes).
