# 06 — Comunicação

**Objetivo**: comunicar com clareza, consistência e responsabilidade durante o incidente.  
**Responsável principal**: Comunicação/PR + DPO/Jurídico (aprovação). **Apoio**: IC.

## Princípios

- Falar só o que foi confirmado.
- Não expor PII, segredos ou detalhes exploráveis (payload, endpoint vulnerável).
- Dar ação prática ao titular.
- Uma fonte de verdade: registro do incidente.

## Matriz de comunicação

| Público | Quando | Canal | Responsável | Aprovação |
|---|---|---|---|---|
| Time de resposta | Imediato | Canal privado de incidente | IC | IC |
| Diretoria | S1/S2 em até 30 min | E-mail/mensagem executiva | IC | IC |
| Titulares afetados | Após decisão LGPD | E-mail/app/site | Comunicação | DPO + Jurídico |
| Atendimento | Antes do envio aos titulares | Briefing + FAQ + script | Comunicação | IC + DPO |
| ANPD | Conforme decisão | Canal oficial | DPO/Jurídico | Jurídico |
| Público/imprensa | Se houver exposição pública | Nota oficial | Comunicação | Jurídico + Diretoria |

## Template — e-mail a titulares

```text
Assunto: Aviso de segurança sobre seus dados na loja_01

Olá, [NOME],

Estamos entrando em contato para informar um incidente de segurança identificado em [DATA/HORA UTC], que pode ter envolvido dados associados à sua conta na loja_01.

Quais dados podem ter sido envolvidos:
- [ex.: nome, e-mail, CPF, endereço]

O que aconteceu:
- [descrição objetiva em 2-3 linhas, sem detalhes técnicos exploráveis]

O que fizemos:
- Contivemos o acesso indevido em [DATA/HORA UTC].
- Revogamos credenciais e reforçamos controles de segurança.
- Iniciamos investigação interna e registro do incidente.

O que você pode fazer:
- Desconfie de mensagens que solicitem seus dados, senhas ou códigos.
- Não clique em links suspeitos que mencionem a loja_01.
- Atualize sua senha da loja_01 e ative verificação em duas etapas (se disponível).
- Em caso de tentativa de fraude, registre boletim e contate nosso suporte.

Canal de contato do encarregado (DPO):
- privacidade@loja01.example (fictício)
- Assunto: "Incidente de segurança - [ID]"

Lamentamos o ocorrido e seguiremos atualizando pelos canais oficiais da loja_01.

Equipe loja_01
```

## Template — nota pública

```text
A loja_01 identificou um incidente de segurança em [DATA], envolvendo [categorias de dados] de parte de seus clientes.

Assim que identificado, o acesso indevido foi contido e medidas técnicas adicionais foram adotadas. A investigação está em andamento.

Os titulares potencialmente afetados receberão orientação pelos canais oficiais. A loja_01 também está adotando as medidas regulatórias aplicáveis.

Não solicitamos senha ou código por telefone, e-mail ou mensagem. Informações oficiais serão publicadas neste canal.

Contato: privacidade@loja01.example
```

## FAQ (atendimento)

**P: Meus dados vazaram?**  
R: Estamos comunicando os titulares potencialmente afetados com base na investigação confirmada até o momento. Verifique o e-mail oficial da loja_01.

**P: Meu cartão foi vazado?**  
R: [Se aplicável] Não armazenamos dados completos de cartão na loja_01. O incidente envolveu [categorias confirmadas].

**P: O que devo fazer agora?**  
R: Troque sua senha, ative 2FA, desconfie de phishing e use o canal oficial de suporte.

**P: Vocês vão pagar prejuízos?**  
R: Cada caso será analisado pelo canal oficial. Não fazemos promessas individuais por este atendimento.

**P: Posso ver quais dados meus foram afetados?**  
R: Registre sua solicitação pelo canal do encarregado (privacidade@loja01.example) com o assunto "Incidente de segurança - [ID]".

## Script para atendimento (voz/chat)

```text
"Entendo sua preocupação. Posso confirmar que a loja_01 identificou um incidente em [DATA] e publicou orientação oficial em [CANAL].
Neste momento, não posso confirmar detalhes individuais por este canal por segurança.
Se você recebeu o e-mail oficial, siga as orientações. Para solicitação formal sobre seus dados, use privacidade@loja01.example."
```

## O que não prometer

- "Garantimos que não houve vazamento."
- "O problema nunca mais vai acontecer."
- "Seus dados não foram usados."
- "Vamos reembolsar qualquer prejuízo" (sem avaliação jurídica).

## Checklist

- [ ] Mensagem aprovada por DPO/Jurídico.
- [ ] FAQ e atendimento alinhados antes do envio.
- [ ] Canais oficiais atualizados.
- [ ] Registro de envio (data/hora, público, versão do texto).
