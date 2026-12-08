# Métricas de resposta a incidentes (loja_01)

## Objetivo

Medir velocidade de detecção/resposta, cobertura de detecção e capacidade de aprendizado.

## Métricas principais

| Métrica | Fórmula | Fonte de dados | Meta (referência) |
|---|---|---|---|
| **MTTD** (Mean Time To Detect) | média(`detectado_utc - inicio_utc`) | registro incidente + logs/SIEM | S1/S2 < 15 min; S3 < 2 h |
| **MTTA** (Mean Time To Acknowledge) | média(`ack_utc - alerta_utc`) | pager/chat | S1 < 5 min |
| **MTTContain** (Mean Time To Contain) | média(`contencao_utc - detectado_utc`) | registro | S1 < 15 min; S2 < 30 min |
| **MTTR** (Mean Time To Recover) | média(`recuperado_utc - detectado_utc`) | registro + deploy logs | S1 < 4 h; S2 < 24 h |
| **Cobertura de detecção** | `cenários com alerta testado / cenários críticos` | catálogo de detecções + testes | >= 80% dos cenários críticos |
| **Taxa de recorrência** | `incidentes mesma causa raiz em 90 dias / total` | RCA | < 10% |
| **% exercícios tabletop** | `trimestres com tabletop / trimestres` | calendário | 100% (1 por trimestre) |

## Como medir MTTD

1. Defina `inicio_utc`: primeiro evento malicioso/erro confirmado na evidência (log).
2. Defina `detectado_utc`: momento em que alerta/analista registrou o incidente.
3. Calcule delta em minutos.
4. Se início desconhecido, use primeira evidência disponível e marque incerteza.

Exemplo (SQL/Postgres para relatório mensal):
```sql
SELECT
  date_trunc('month', detected_at) AS mes,
  count(*) AS incidentes,
  avg(extract(epoch from (detected_at - started_at))/60)::int AS mttd_min,
  avg(extract(epoch from (contained_at - detected_at))/60)::int AS mttcontain_min,
  avg(extract(epoch from (recovered_at - detected_at))/60)::int AS mttr_min
FROM incidents
WHERE severity IN ('S1','S2')
GROUP BY 1 ORDER BY 1 DESC;
```

## Como medir cobertura de detecção

1. Liste cenários críticos (ex.: exportação massiva, bucket público, chave vazada, login anômalo, IDOR).
2. Para cada cenário, defina: fonte de log, regra/alerta, dono, último teste.
3. Marque "coberto" apenas se o alerta foi testado e disparou.

```csv
cenario,fonte,regra,ultimo_teste,resultado,coberto
Exportação massiva de clientes,app audit log,SIEM-LOJA01-001,2026-12-01,disparou,sim
Bucket S3 público,Config/CloudTrail,CFG-LOJA01-002,2026-11-20,disparou,sim
Credencial AWS vazada,GuardDuty/CloudTrail,GD-LOJA01-003,2026-10-15,nao_testado,nao
```

Cobertura = 2/3 = 66,7% (abaixo da meta).

## Revisão

- Mensal: métricas S1/S2 em review operacional.
- Trimestral: cobertura de detecção + tabletop.
- Após S1: revisar métricas e causas no RCA.
