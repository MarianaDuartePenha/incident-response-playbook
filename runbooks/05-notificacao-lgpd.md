# 05 — Notificação (LGPD art. 48)

**Objetivo**: avaliar obrigação/necessidade de comunicar ANPD e titulares, preparar conteúdo mínimo e registrar a decisão.  
**Responsável principal**: DPO/Encarregado + Jurídico. **Apoio**: Segurança, IC.

> Este runbook é operacional e não substitui parecer jurídico. A decisão final é documentada.

## 1. Gatilho de avaliação

Avaliar notificação quando houver incidente envolvendo dados pessoais com possibilidade de risco ou dano relevante aos titulares (LGPD art. 48).

Exemplos (loja_01):
- Exposição de e-mail + CPF + endereço de clientes (alto).
- Vazamento de credenciais com acesso a dados pessoais.
- Acesso não autorizado a backup com base de clientes.

## 2. Prazo e decisões

| Item | Orientação |
|---|---|
| Quando avaliar | Imediatamente após confirmação (S1/S2: mesma hora) |
| Prazo ANPD | Prazo razoável; referência operacional da loja_01: **até 2 dias úteis** após confirmação de risco/dano relevante |
| Prazo titulares | Sem demora indevida quando houver risco ou dano relevante |
| Quem decide | DPO/Encarregado + Jurídico (com IC e Segurança) |
| Como registrar | `templates/registro-anpd.md` + registro do incidente |

## 3. Fluxo de decisão

1. Segurança confirma: o que foi acessado/exfiltrado, quais categorias, volume, período.
2. Jurídico/DPO avaliam risco ao titular (fraude, discriminação, identidade, financeiro, reputacional).
3. Decidir: notificar ANPD? notificar titulares? ambos? apenas registrar internamente?
4. Registrar justificativa, mesmo quando decidir não notificar.
5. Aprovar texto (runbook 06) antes de envio.

## 4. Conteúdo mínimo (art. 48, §1º)

- Natureza dos dados pessoais afetados.
- Informações sobre os titulares envolvidos (categorias/volume, sem expor mais dados).
- Medidas técnicas e de segurança utilizadas para proteção (geral, sem detalhe explorável).
- Riscos relacionados ao incidente.
- Motivos da demora, se a comunicação não for imediata.
- Medidas adotadas para reverter ou mitigar os efeitos.
- Contato do encarregado (DPO).

## 5. Canais

| Destinatário | Canal | Responsável | Observação |
|---|---|---|---|
| ANPD | Canal oficial da ANPD (Peticionamento Eletrônico/SEI conforme orientação vigente) | DPO/Jurídico | Anexar registro; não incluir dados pessoais desnecessários |
| Titulares | E-mail transacional, aviso no app/site, comunicado | Comunicação + DPO | Linguagem clara; ver template |
| Interno | Diretoria/Conselho | IC | Resumo executivo |

## 6. Modelo de registro (resumo)

Usar `templates/registro-anpd.md`. Campos essenciais:
- Data/hora da detecção e confirmação (UTC).
- Categoria e volume de dados.
- Base legal de tratamento afetada.
- Medidas de contenção.
- Avaliação de risco.
- Decisão de notificação (sim/não) + justificativa.
- Data/hora do envio.
- Protocolo/recibo.

## 7. O que não fazer

- Não enviar lista de CPFs/e-mails de titulares para a ANPD sem necessidade.
- Não comunicar antes de validar fatos mínimos (risco de informação falsa).
- Não omitir incidente com risco relevante por receio reputacional.
- Não prometer "risco zero" ou "nenhum dado vazou" sem evidência.

## 8. Consulta rápida de risco (apoio à decisão)

| Fator | Maior risco | Menor risco |
|---|---|---|
| Tipo de dado | CPF, endereço, documento, financeiro, saúde | dado público |
| Volume | grande massa | caso isolado |
| Exfiltração | confirmada | apenas exposição potencial curta |
| Proteção | texto puro | criptografado com chave não exposta |
| Abuso esperado | fraude de identidade, phishing direcionado | baixo |

## 9. Checklist

- [ ] Fatos mínimos confirmados (o quê, quando, quais dados, quantos).
- [ ] DPO/Jurídico acionados.
- [ ] Risco avaliado e documentado.
- [ ] Decisão de notificar ANPD/titulares registrada.
- [ ] Texto revisado (runbook 06).
- [ ] Envio realizado e protocolo guardado (se aplicável).
