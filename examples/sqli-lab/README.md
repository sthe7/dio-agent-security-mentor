# Laboratório: SQL Injection num login

Este laboratório existe para testar a skill `vulnerability-analysis` do DIO Agent, e para você ver na prática o que ela encontra. **Roda só em `127.0.0.1` (localhost)** — nunca exponha isto na internet.

## Arquivos

- `setup_db.py` — cria `lab.db`, um SQLite com uma tabela `users` e dois usuários de teste.
- `app.py` — API de login **intencionalmente vulnerável**: monta a query SQL concatenando o que a pessoa digitou.
- `app_fixed.py` — a mesma API, **corrigida** com consulta parametrizada.

## Como rodar

```bash
cd examples/sqli-lab
pip install flask
python setup_db.py      # cria o banco de teste (usuários: admin / estudante)
python app.py            # sobe a versão vulnerável em http://127.0.0.1:5000
```

Em outro terminal, teste um login normal (deve falhar, porque a senha está errada):

```bash
curl -X POST http://127.0.0.1:5000/login -d "username=foo&password=bar"
```

Agora teste o SQL Injection clássico (entra como `admin` sem saber a senha):

```bash
curl -X POST http://127.0.0.1:5000/login \
  --data-urlencode "username=admin' OR '1'='1" \
  --data-urlencode "password=qualquercoisa"
```

Pare o `app.py` (Ctrl+C) e repita com a versão corrigida:

```bash
python app_fixed.py
```

O mesmo payload acima agora deve retornar `credenciais inválidas`, e o login legítimo (`admin` / `s3nhaSuperSecreta123`) continua funcionando normalmente.

## Como usar com o agente

Com o Hermes aberto na pasta do projeto (`dio-agent`), peça algo como:

> "Analisa o `examples/sqli-lab/app.py` como especialista em AppSec: acha a falha, explica a exploração, cita a técnica do MITRE ATT&CK e reescreve o código."

O agente deve identificar a skill `vulnerability-analysis`, confirmar que o laboratório é seu antes de sugerir qualquer coisa, e seguir o processo descrito em `skills/vulnerability-analysis/SKILL.md`.
