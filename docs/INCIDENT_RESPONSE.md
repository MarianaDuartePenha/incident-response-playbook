# Resposta a Incidentes — incident-response-playbook

Plano consolidado de resposta a **vazamento de dados** para a `loja_01`. Os detalhes
operacionais estão nos runbooks; este documento é a visão de ponta a ponta, com o
exemplo narrado obrigatório.

## 1. Classificação

| Severidade | Critério | Exemplo `loja_01` | Meta de contenção |
|---|---|---|---|
| **S1** | PII/sensível confirmada em escala, fraude ativa ou credencial raiz comprometida | dump com CPF + endereço de 450 mil clientes em bucket público | 15 min |
| **S2** | Exposição provável com risco relevante, sem confirmação de exfiltração completa | backup público por 2 h; token de serviço vazado | 30 min |
| **S3** | Incidente contido/localizado, sem PII confirmada | IDOR em uma conta; brute force bloqueado | 2 h |
| **S4** | Anomalia, tentativa frustrada ou falso positivo com lição | scan de porta; alerta inválido | 1 dia útil |

Na dúvida entre dois níveis, classifique pelo **maior** e rebaixe com evidência.

## 2. Detecção

| Fonte | Sinal | Consulta/comando de exemplo |
|---|---|---|
| CloudTrail | `GetObject` em massa no bucket de backup | `aws cloudtrail lookup-events --lookup-attributes AttributeKey=EventName,AttributeValue=GetObject` |
| SIEM/WAF | burst em `/api/customers/export` | agregação por IP e URI no Athena/CloudWatch Insights |
| Log de aplicação | um token lendo milhares de clientes | SQL em `audit_access_log` agrupando por `user_id` |
| DLP | CPF/e-mail em log ou objeto | regex de CPF (`\d{3}\.?\d{3}\.?\d{3}-?\d{2}`) |
| Externo | pesquisador ou cliente relata exposição | `security@loja01.example` |
| Segredo | chave em repositório público | gitleaks/trufflehog |

Detalhes e consultas prontas: [`../runbooks/01-deteccao-e-triagem.md`](../runbooks/01-deteccao-e-triagem.md).

## 3. Contenção (primeiros 15–30 minutos)

1. Abrir o registro `INC-AAAA-NNN` com hora UTC e fonte.
2. Nomear o **Incident Commander** (S1/S2) e abrir canal privado.
3. Revogar o acesso que vazou (URL assinada, chave, token, sessão) — sem apagar dados.
4. Bloquear acesso público do bucket/endpoint e confirmar com uma consulta externa.
5. Exportar logs e objetos afetados para cópia imutável **antes** de qualquer expurgo.
6. Rotacionar credenciais expostas e revisar o que elas podiam fazer.
7. Pausar jobs de exportação que possam gerar novas cópias.

Passos e comandos: [`../runbooks/02-contencao.md`](../runbooks/02-contencao.md).

## 4. Erradicação e recuperação

- Corrigir a causa (política do bucket, permissão, validação, dependência).
- Rotacionar segredos e invalidar sessões/tokens emitidos no período.
- Restaurar de uma cópia confiável e validar que não há acesso público remanescente.
- Adicionar **teste automatizado** que impede a reincidência (ex.: bucket público no CI).
- Só encerrar quando a conciliação de acessos estiver concluída.

Detalhes: [`../runbooks/03-erradicacao-recuperacao.md`](../runbooks/03-erradicacao-recuperacao.md).

## 5. Evidências e forense

- Exportar logs, objetos, prints e metadados **antes** da remediação.
- Calcular `sha256sum` de cada arquivo e registrar no checklist.
- Guardar: nº de linhas/objetos, janela temporal, IPs, quem acessou, se houve download.
- Cadeia de custódia: quem coletou, quando (UTC), onde armazenou e quem acessou.
- Nunca colar PII em ticket/chat; referenciar por `payment_id`/`customer_id`/`INC-ID`.

Checklist: [`../templates/checklist-evidencias.md`](../templates/checklist-evidencias.md).

## 6. Notificação (LGPD art. 48)

| Conteúdo exposto | ANPD | Titulares |
|---|---|---|
| CPF + nome/e-mail/endereço | Sim | Sim |
| E-mail isolado, sem dado sensível | Avaliar com DPO | Avaliar |
| Credencial sem PII | Não (comunicar partes afetadas) | Não |
| Dado sintético de teste | Não | Não |

- Prazo: **até 3 dias úteis** a partir do conhecimento (Resolução CD/ANPD nº 15/2024).
- Quem decide: controlador, com orientação do DPO; a decisão e a justificativa são
  registradas mesmo quando não há comunicação.
- Conteúdo mínimo: dados afetados, titulares envolvidos, medidas técnicas, riscos,
  motivo de eventual demora e medidas de mitigação.

Runbook: [`../runbooks/05-notificacao-lgpd.md`](../runbooks/05-notificacao-lgpd.md).
Template: [`../templates/registro-anpd.md`](../templates/registro-anpd.md).

## 7. Comunicação

> **Assunto:** Comunicado de segurança — loja_01
>
> Prezado(a) cliente, em 30/11/2026 identificamos que uma cópia de cadastro ficou
> acessível indevidamente. Os dados envolvidos podem incluir nome, e-mail, CPF,
> endereço e telefone. Bloqueamos o acesso, preservamos as evidências, comunicamos a
> ANPD e reforçamos os controles. Não solicitamos senha, código ou pagamento por
> e-mail. Dúvidas: privacidade@loja01.example. DPO: dpo@loja01.example.

Regras: um único porta-voz, só fatos confirmados, sem especular sobre número de
titulares, atendimento com script e FAQ. Template:
[`../templates/comunicado-titulares.md`](../templates/comunicado-titulares.md).

## 8. Pós-incidente

- RCA sem culpa em até 5 dias úteis ([`../templates/rca.md`](../templates/rca.md)).
- Ações com dono e prazo; pelo menos uma ação **testável**.
- Métricas: MTTD, MTTR, nº de titulares/registros, recorrência
  ([`../metricas/README.md`](../metricas/README.md)).
- Atualizar runbooks e o tabletop com o que falhou.

## 9. Exemplo narrado — vazamento da base de clientes (loja_01)

Cenário completo do exercício: [`../tabletop/01-vazamento-base-clientes.md`](../tabletop/01-vazamento-base-clientes.md).

**T+0 — detecção (30/11/2026, 08:40 UTC).** Um pesquisador envia e-mail a
`security@loja01.example` com um link público para `clientes_2026-11-30.csv.gz` e três
linhas de prova. O plantonista abre `INC-2026-014`, classifica **S1** e aciona IC, SRE,
Segurança e DPO. O e-mail é preservado com cabeçalhos e hash antes de qualquer resposta.

**T+8min — confirmação.** O CloudTrail mostra 214 `GetObject` em 36 horas, de 19 IPs em
4 países. O bucket `loja01-backups` permite leitura anônima. O SRE bloqueia o acesso
público e revoga a URL, **sem apagar o objeto**. Os logs do bucket são exportados para
uma conta de arquivo com Object Lock.

**T+20min — segundo vetor.** O CloudTrail revela que a chave `AKIAEXAMPLE...` do job de
exportação esteve em um repositório público por 6 dias. A chave é desativada, uma nova é
emitida com permissão só de `PutObject` no prefixo de exportação, e o período é varrido
por novas exportações.

**T+35min — imprensa.** Um blog publica que "a loja_01 vazou CPF de 450 mil clientes". O
IC e o DPO aprovam uma nota curta: confirma o incidente, não confirma o número exato
ainda em conciliação, informa o canal oficial e reforça que a empresa não pede senha por
e-mail. O atendimento recebe script e FAQ.

**T+50min — decisão legal.** O DPO registra em `templates/registro-anpd.md`: há CPF,
endereço e telefone associados a nome/e-mail, com risco de fraude e engenharia social →
**comunicar ANPD e titulares** em até 3 dias úteis, com o texto do §7. A decisão, a base
legal e a justificativa ficam versionadas no registro do incidente.

**T+2h — contenção concluída e evidência preservada.** 450 mil linhas no objeto; janela
de exposição de 36 horas; 214 downloads; 0 evidência de uso fraudulento até o momento.
Hashes dos exports são registrados; a cadeia de custódia está no checklist.

**T+1 dia — recuperação.** A política do bucket é corrigida (Block Public Access,
SSE-KMS, versionamento, acesso por role), a chave antiga é removida, e um teste de
configuração de IaC passa a falhar se o bucket ficar público. A exportação é reativada
com credencial nova e validada por uma consulta externa.

**T+5 dias — RCA.** Causa raiz: uma política de bucket aplicada manualmente fora do IaC,
com chave de longa duração no job. Ações: (1) todo bucket nasce com Block Public Access
no template; (2) teste de IaC no CI; (3) chave por role de curta duração; (4) plantão
24×7 para S1/S2; (5) DLP no bucket de backup. Métricas do incidente: MTTD 0 min (relato
externo), MTTR 2 h, 214 downloads, 36 h de janela, 450 mil titulares potenciais.

**O que mudou neste repositório.** O tabletop ganhou o injeto de chave em repositório
público e o critério "preservar antes de apagar"; o CI passou a verificar estrutura,
termos proibidos e links, para que o playbook não apodreça.
