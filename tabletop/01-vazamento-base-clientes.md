# Tabletop 01 — Vazamento da base de clientes (e-mail + CPF + endereço)

**Formato**: exercício de mesa (tabletop) de 60–90 minutos, sem sistemas reais.
**Cenário**: uma cópia da base de clientes da `loja_01` foi exposta publicamente.
**Objetivo**: exercitar detecção, contenção, evidência, notificação LGPD, comunicação e
pós-incidente usando os runbooks deste playbook.

> Todo dado abaixo é fictício. `loja_01` é uma empresa de portfólio.

## Elenco (papéis)

| Papel | Responsabilidade no exercício |
|---|---|
| Facilitador | Lê os injetos, controla o tempo, não resolve |
| Incident Commander (IC) | Coordena, decide severidade, aprova comunicação |
| Segurança | Investiga vetor, preserva evidência, aciona ANPD/DPO |
| SRE/Infra | Contém (bucket, credencial, endpoint), restaura |
| Engenharia | Corrige causa, escreve teste de regressão |
| Jurídico/DPO | Avalia obrigação legal, redige comunicado |
| Comunicação | Mensagem a titulares/imprensa/atendimento |
| Atendimento | Script de suporte, triagem de reclamações |

## Estado inicial (T-0)

- `loja_01` tem e-commerce e um bucket `loja01-backups` com exportações noturnas.
- A base tem **~450.000 clientes**: nome, e-mail, CPF, endereço e telefone.
- O time tem alerta de DLP, CloudTrail e SIEM.
- Não há plantão 24×7 formal; o alerta chega por e-mail ao time de segurança.

**Pergunta de abertura (5 min):** quem assume o IC? Como se declara um incidente S1?

## Injetos (T+X) — o facilitador lê um por vez

### Inj 1 — T+0: descoberta externa
> Um pesquisador envia e-mail a `security@loja01.example`: encontrou um link público
> para `clientes_2026-11-30.csv.gz` com 450 mil linhas. Anexa 3 linhas como prova
> (e-mail + CPF).

**Esperado**:
- Abrir `templates/registro-incidente.md` (ID, hora UTC, fonte).
- Classificar **S1** (dados pessoais sensíveis expostos) e acionar IC + DPO.
- **Não** pedir mais PII do pesquisador; combinar canal seguro.
- Preservar o e-mail recebido (cabeçalhos, hash) antes de qualquer ação.

### Inj 2 — T+8: confirmação técnica
> SRE confirma que o bucket permite `GetObject` anônimo e que o objeto foi baixado
> 214 vezes em 36 horas, de 19 IPs em 4 países.

**Esperado**:
- Contenção imediata: bloquear acesso público ao bucket e revogar URLs/credenciais
  que geraram o link (runbook 02).
- Registrar nº de downloads e IPs **sem** expor PII em canais abertos.
- Preservar logs do bucket (cópia imutável + hash) **antes** de alterar política.
- Decidir se o pesquisador é aliado ou ameaça sem acusar.

### Inj 3 — T+20: credencial comprometida
> CloudTrail mostra que a chave `AKIAEXAMPLE...` usada pelo job de exportação esteve
> ativa em um repositório público por 6 dias. Alguém pode ter feito novas exportações.

**Esperado**:
- Rotacionar a chave, desativar a antiga, revisar o que a chave podia fazer (least
  privilege).
- Buscar novas exportações e acessos no período.
- Tratar como possível segundo vetor, não apenas o bucket.

### Inj 4 — T+35: imprensa
> Um blog de tecnologia publica: "loja_01 vazou CPF de 450 mil clientes" e pede
> comentário até o fim do dia.

**Esperado**:
- Comunicação só com fatos confirmados; sem especular sobre nº de titulares.
- DPO valida o texto; IC aprova; um único porta-voz.
- Atendimento recebe script e FAQ; reclamações entram no registro.
- **Não** confirmar dados que ainda estão em investigação.

### Inj 5 — T+50: obrigação legal
> O DPO pergunta: comunicamos a ANPD e os titulares? Em que prazo? Com qual conteúdo?

**Esperado**:
- LGPD art. 48: comunicar ANPD e titulares quando houver risco relevante, em prazo
  razoável (a ANPD orienta até **3 dias úteis**).
- Conteúdo mínimo: dados afetados, titulares envolvidos, medidas técnicas de proteção,
  riscos, motivo da demora (se houver), medidas de mitigação.
- Registrar a decisão e a justificativa no `templates/registro-anpd.md`.
- Considerar CPF + endereço + telefone = risco de fraude/engenharia social.

### Inj 6 — T+70: recuperação
> A engenharia propõe: "apagamos o bucket e recriamos do zero".

**Esperado**:
- **Não** apagar antes da forense: isso destrói evidência.
- Corrigir política (Block Public Access, SSE-KMS, versionamento, acesso por papel),
  com teste automatizado de configuração.
- Restaurar com credenciais novas e validar que não há outro acesso público.
- Só encerrar quando conciliação de acessos estiver feita.

## Perguntas de fechamento (10 min)

1. Qual foi o **MTTD** e o **MTTR** no exercício? Compare com `metricas/README.md`.
2. Quem podia ler o bucket e por quê? O princípio do menor privilégio foi respeitado?
3. A evidência foi preservada **antes** da correção? Onde está a cadeia de custódia?
4. A notificação foi decidida com base em fatos? O texto prometeu algo que não se
   controla?
5. Que **teste automatizado** impede a reincidência (ex.: bucket público no CI)?
6. Que lacuna de plantão/24×7 apareceu?

## Gaps comuns (para discussão)

- Sem plantão 24×7 → detecção depende de terceiro.
- Chave de longa duração em job de exportação.
- Ausência de "Block Public Access" e de teste de configuração de bucket.
- Comunicação improvisada, com promessas além do controlável.
- PII colada em ticket/chat durante o incidente.

## Saída esperada do exercício

- `templates/registro-incidente.md` preenchido (linha do tempo UTC).
- `templates/rca.md` com causa raiz e ações (dono + prazo).
- Lista de gaps priorizada (até 5 itens).
- Decisão registrada sobre notificação (ANPD/titulares), com justificativa.

## Critérios de sucesso

- Severidade classificada em ≤ 10 min.
- Contenção iniciada em ≤ 30 min.
- Evidência preservada com hash antes da correção.
- Notificação decidida com base legal e texto aprovado pelo DPO.
- Ao menos uma ação preventiva testável definida.
