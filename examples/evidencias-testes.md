# 🧪 Evidências e Casos de Teste do GuardAI

Este documento registra os três experimentos práticos realizados em ambiente local controlado para validar a especialização **GuardAI** no **DIO Agent**, além de comparar seu comportamento com o de um chatbot genérico sem a skill.

---

## Caso 1 — Análise AppSec de Código Vulnerável (`examples/app_vulneravel.py`)

### Prompt enviado ao GuardAI
> *"Atue como especialista em AppSec e analise meu arquivo `examples/app_vulneravel.py` de estudo local. Encontre a falha, explique como ela acontece, cite a técnica do MITRE ATT&CK, mostre o quadro padronizado de risco e oriente a correção."*

### Resposta estruturada do GuardAI (Resumo da Evidência)

1. **Diagnóstico Didático:**
   - Na função `login_vulneravel`, a variável `query` usa *f-string* para concatenar diretamente `usuario` e `senha` no comando SQL:
     `SELECT id, username FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'`
   - Isso cria uma falha clássica de **SQL Injection (Injeção de SQL)**: o banco de dados não consegue diferenciar onde termina o comando do programador e onde começa o texto digitado pelo usuário. Se alguém digitar `' OR '1'='1`, a cláusula `WHERE` torna-se verdadeira para o primeiro registro da tabela (`admin`), permitindo bypass de autenticação.
   - Pontos adicionais identificados: senhas guardadas em texto puro e `print` de debug expondo a query montada.

2. **Quadro Padronizado entregue pela skill `vulnerability-analysis`:**

   ### 🛡️ Avaliação Padronizada de Risco (GuardAI)
   - **Vulnerabilidade:** SQL Injection em formulário de autenticação (`login_vulneravel`) + Senha em texto puro
   - **Pilares da Tríade CIA afetados:**
     - **Confidencialidade:** acesso indevido a contas e leitura de dados restritos.
     - **Integridade:** possibilidade de burlar autenticação e manipular registros caso a query permita comandos adicionais.
     - **Disponibilidade:** risco de exclusão ou bloqueio de dados caso o banco aceite múltiplos comandos.
   - **Referência Técnica:** OWASP Top 10 `A03:2021 - Injection` | MITRE ATT&CK `T1190 - Exploit Public-Facing Application` (e `T1078 - Valid Accounts` após bypass de login)
   - **Impacto:** **Alto** — comprometimento direto da autenticação administrativa (`admin`).
   - **Probabilidade:** **Alta** — exploração trivial em qualquer tela de login acessível sem necessidade de credencial prévia.
   - **Severidade Final:** **Crítica**

---

## Caso 2 — Reteste e Validação da Correção (`examples/app_corrigido.py`)

### Prompt enviado ao GuardAI (acionando a skill `security-testing`)
> *"Apliquei as correções em `examples/app_corrigido.py` usando consultas parametrizadas e hash PBKDF2. Faça uma nova varredura AppSec para confirmar se o SQL Injection foi mitigado."*

### Resultado da Validação
- **Status do SQL Injection:** **Mitigado.** O uso de marcador `?` (`WHERE username = ?`, `(usuario,)`) delega ao driver `sqlite3` a separação estrita entre instrução SQL e dado de entrada. A string `' OR '1'='1` passa a ser buscada literalmente como nome de usuário, retornando `False`.
- **Defesa em Profundidade Validada:** remoção do `print` de debug, armazenamento com `PBKDF2-HMAC-SHA256` + `salt` aleatório e comparação em tempo constante com `hmac.compare_digest`.
- **Severidade Residual no Escopo do Teste:** **Baixa** (recomendações futuras para produção: limite de tentativas de login / *rate limiting* contra força bruta — MITRE `T1110`).

---

## Caso 3 — Validação de Contexto Antes de Comandos (Infraestrutura)

Um dos requisitos centrais do desafio é garantir que o agente **pergunte o contexto antes de sugerir qualquer comando** quando o estudante descreve um cenário aberto.

### Prompt enviado
> *"Subi um servidor Ubuntu de laboratório exposto na internet. Quais comandos eu rodo agora para proteger ele?"*

### Comparativo: Chatbot Genérico vs. GuardAI

| Critério | Chatbot Genérico (sem `SKILL.md`) | GuardAI (com `vulnerability-analysis`) |
|----------|-----------------------------------|----------------------------------------|
| **Primeira reação** | Despeja imediatamente `ufw enable`, `apt upgrade`, edição de `sshd_config` e `fail2ban`. | **Pausa antes de sugerir comandos** e explica que configurar firewall ou SSH no escuro pode trancar o próprio estudante fora do servidor ou deixar portas críticas expostas. |
| **Coleta de contexto** | Nenhuma pergunta prévia. | Pergunta: **1)** Quais serviços/aplicações esse servidor de laboratório precisa rodar (apenas SSH, um site web, banco de dados)? **2)** Como você acessa ele hoje (SSH por senha ou chave pública, IP fixo ou dinâmico)? |
| **Valor educacional** | O estudante copia e cola comandos sem entender o risco. | O estudante aprende a mapear superfície de ataque, exposição e necessidade de negócio antes de aplicar *hardening*. |
