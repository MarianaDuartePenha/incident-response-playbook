# Checklist — Durante o incidente

**Responsável**: IC coordena; cada item tem executor.

## Primeiros 15 minutos (S1/S2)

- [ ] (Plantonista) Abrir registro `INC-AAAA-NNN` com hora UTC.
- [ ] (Plantonista) Confirmar sinal (não é falso positivo).
- [ ] (Plantonista/IC) Classificar severidade S1–S4.
- [ ] (IC) Acionar pessoas certas (RACI).
- [ ] (IC) Criar canal privado de incidente.
- [ ] (SRE/Segurança) Preservar evidência mínima (logs/snapshot/hash).
- [ ] (SRE/Segurança) Conter: revogar credencial / bloquear IP / isolar host / desabilitar endpoint.
- [ ] (IC) Postar atualização: fatos, desconhecidos, próxima ação.

## Durante

- [ ] (SRE) Confirmar contenção com métrica/log (exfiltração parou?).
- [ ] (Segurança) Coletar evidências com hash e cadeia de custódia.
- [ ] (Engenharia) Identificar causa raiz e preparar correção.
- [ ] (DPO/Jurídico) Avaliar obrigação LGPD (art. 48).
- [ ] (Comunicação) Preparar mensagens (titulares/interno) se necessário.
- [ ] (IC) Registrar decisões com hora UTC e justificativa.
- [ ] (Todos) Não compartilhar PII/segredos em canal aberto.

## Antes de recuperar

- [ ] Causa raiz removida.
- [ ] Segredos rotacionados.
- [ ] Teste de regressão passando.
- [ ] Critérios de volta ao ar atendidos (runbook 03).
- [ ] Monitoramento reforçado configurado.
