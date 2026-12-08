# 03 — Erradicação e recuperação

**Objetivo**: remover a causa raiz, fechar vetor, restaurar operação segura e validar.  
**Responsável principal**: Engenharia (fix) + SRE (deploy/restore) + Segurança (validação).

## 1. Erradicação

### 1.1 Identificar causa raiz técnica

- Responsável: Engenharia + Segurança.
- Artefatos: logs preservados, diff de config, timeline.
- Perguntas:
  - Qual controle falhou? (auth, ACL, config, segredo, patch)
  - O problema existe em outros serviços? (buscar padrão)
  - O dado foi só exposto ou também alterado?

```bash
# Buscar padrão semelhante no código (ex.: endpoint sem auth)
grep -R "customers/export" src/
grep -R "BlockPublicAcls" infra/

# Verificar outros buckets públicos
aws s3api list-buckets --query 'Buckets[].Name' --output text | tr '\t' '\n' | while read b; do
  echo "== $b ==";
  aws s3api get-public-access-block --bucket "$b" 2>&1 | tail -n 5;
done

# Verificar segredos expostos no git (gitleaks)
gitleaks detect --source . --report-path /evidencias/$INC/logs/gitleaks.json
```

### 1.2 Corrigir

| Causa | Correção | Validação |
|---|---|---|
| Endpoint sem auth | Exigir auth + RBAC + rate limit | Teste automatizado 401/403 |
| Bucket público | Block Public Access + policy least privilege | `get-public-access-block` + scan |
| Credencial vazada | Rotação + revogação + redução de escopo | Key antiga falha; nova funciona |
| Falta de validação/ACL | Whitelist de campos + teste de regressão | Teste de vazamento/cruzamento |
| Dependência vulnerável | Atualizar versão + lockfile | `pip-audit`/SCA limpo |

### 1.3 Rotação de segredos (obrigatório em S1/S2 com credencial)

```bash
# Inventariar segredos potencialmente afetados
# - DB password, API keys, JWT signing key, SMTP, webhook secrets, cloud keys

# Rotacionar DB (padrão: criar novo usuário/senha, atualizar app, remover antigo)
# 1. Criar credencial nova no cofre
# 2. Aplicar no Secret/Config
# 3. Reiniciar app
# 4. Confirmar conexão
# 5. Revogar credencial antiga

# Exemplo: rotação de chave JWT (invalida sessões)
# - gerar nova chave no KMS/cofre
# - publicar JWKS com chave nova
# - manter chave antiga só para validação por janela curta (se necessário)
# - remover chave antiga

# Confirmar que chave antiga não funciona
aws iam simulate-principal-policy --policy-source-arn arn:aws:iam::123456789012:user/loja01-ci \
  --action-names s3:GetObject --resource-arns arn:aws:s3:::loja01-backups/*
```

## 2. Recuperação

### 2.1 Restaurar serviço

```bash
# Deploy da correção
kubectl -n loja01 set image deploy/api api=ghcr.io/loja01/api:1.2.3@sha256:<DIGEST>
kubectl -n loja01 rollout status deploy/api --timeout=120s

# Reabilitar endpoint após validação
# (feature flag OFF -> ON somente após teste)
```

### 2.2 Restaurar dados (se houve alteração/corrupção)

```bash
# Postgres: restaurar para banco novo e comparar antes de promover
pg_restore --dbname=loja01_restore --clean --if-exists /backups/loja01-2026-12-07.dump
# Validar contagens/integridade
psql -d loja01_restore -c "select count(*) from customers;"
psql -d loja01_restore -c "select count(*) from orders;"

# S3: restaurar versão de objeto
aws s3api list-object-versions --bucket loja01-backups --prefix customers/
aws s3api restore-object --bucket loja01-backups --key customers/export.csv --version-id <VERSION_ID>
```

### 2.3 Critérios para voltar ao ar

- [ ] Causa raiz removida (patch/config aplicada).
- [ ] Segredos afetados rotacionados e antigos revogados.
- [ ] Teste de regressão automatizado adicionado e passando.
- [ ] Scan/SCA/secret scan sem achado crítico aberto.
- [ ] Logs/alertas mostram ausência do vetor explorado.
- [ ] Monitoramento reforçado por 72h (regra/alerta ativo).
- [ ] Aprovação: Segurança + dono do serviço + IC.

## 3. Validação pós-recuperação

```bash
# Verificar endpoint não expõe mais dados sem auth
curl -i https://api.loja01.example/api/customers/export
# esperado: 401 ou 403

# Verificar bucket não público
aws s3api get-public-access-block --bucket loja01-backups

# Verificar chave antiga inativa
aws iam list-access-keys --user-name loja01-ci

# Smoke tests
pytest -q tests/security/test_access_control.py
```

## 4. Registro

- Atualizar `templates/registro-incidente.md` com: causa raiz, correção, horário de restauração, validações.
- Vincular commit/PR, imagem, ticket, evidências.
- Iniciar runbook 07 (pós-incidente) em até 24h (S1/S2).
