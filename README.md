# 🛡️ GuardAI — DIO Agent Especializado em Cibersegurança e Análise de Vulnerabilidades

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) transformando-o em um **mentor de Cibersegurança e AppSec** que investiga o contexto antes de agir, avalia riscos de forma padronizada e orienta correções éticas e defensivas.

Projeto desenvolvido para o desafio **"GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades"** do **Bootcamp Santander — Cibersegurança do Zero à Prática** na [DIO](https://dio.me).

---

## 🎯 1. Qual especialização foi dada ao agente e por quê?

Quando estudantes iniciantes usam IA genérica para tirar dúvidas de segurança (como *"como protejo meu servidor Linux?"* ou *"meu login está seguro?"*), os chatbots comuns costumam despejar listas prontas de comandos sem conhecer o ambiente. Na prática profissional, aplicar comandos de segurança sem contexto pode derrubar serviços importantes ou criar falsa sensação de proteção.

Por isso, o **DIO Agent** foi especializado como **GuardAI**, um mentor de **Segurança da Informação e AppSec (Segurança de Aplicações)** construído **100% com engenharia de contexto em Markdown** (sem necessidade de treinar modelos):

- **Pergunta o contexto antes de qualquer comando:** nunca sugere regras de firewall ou alterações de infraestrutura no escuro.
- **Ensina fundamentos reais:** conecta cada análise à **Tríade CIA** (Confidencialidade, Integridade e Disponibilidade), ao **OWASP Top 10** e ao **MITRE ATT&CK**.
- **Atua com ética estrita:** orienta análises e testes exclusivamente em códigos próprios e ambientes de laboratório autorizados.

---

## 🚀 2. Melhorias Evolutivas Implementadas ("Ideias para evoluir")

Além de todos os requisitos base do desafio, foram implementadas **duas melhorias extras** sugeridas pela especialista:

1. **Padronização do Quadro de Saída de Risco (`Impacto`, `Probabilidade` e `Severidade`):** toda análise gera um bloco padronizado classificando Impacto (`Baixo`/`Médio`/`Alto`), Probabilidade (`Baixa`/`Média`/`Alta`) e Severidade Final (`Baixa`/`Média`/`Alta`/`Crítica`), permitindo comparar diferentes falhas com critério técnico.
2. **Nova Skill Extra de Testes de Segurança AppSec (`skills/security-testing/`):** um guia prático de verificação defensiva pré-deploy e reteste pós-correção para confirmar se vulnerabilidades foram realmente mitigadas e calcular o risco residual.

---

## 📂 3. Arquivos Criados e Alterados

Todos os arquivos listados abaixo existem neste repositório e seguem o padrão aberto `AGENTS.md` + `SKILL.md`:

### Novos arquivos criados
- [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) — Base de conhecimento com diferença entre Vulnerabilidade, Ameaça e Risco, Tríade CIA, matriz de Impacto × Probabilidade × Severidade, OWASP Top 10, MITRE ATT&CK e ética defensiva.
- [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) — Roteiro da skill principal do GuardAI (coleta obrigatória de contexto antes de comandos, diagnóstico didático, quadro padronizado de severidade e mitigação).
- [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) — Documentação humana da skill de análise de vulnerabilidades e prompts de teste.
- [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) — Roteiro da skill extra de testes defensivos AppSec e reteste de mitigação.
- [`skills/security-testing/README.md`](skills/security-testing/README.md) — Documentação humana da skill extra de testes de segurança.
- [`examples/app_vulneravel.py`](examples/app_vulneravel.py) — Código educacional de login em Python/SQLite intencionalmente vulnerável a *SQL Injection* para teste local de AppSec.
- [`examples/app_corrigido.py`](examples/app_corrigido.py) — Versão corrigida utilizando consultas parametrizadas (*Prepared Statements*) e hash de senha `PBKDF2-HMAC-SHA256`.
- [`examples/evidencias-testes.md`](examples/evidencias-testes.md) — Registro completo das análises, reteste de mitigação e comparativo entre Chatbot Genérico vs. GuardAI.

### Arquivos originais atualizados
- [`agent/persona.md`](agent/persona.md) — Evoluído com a identidade **GuardAI**, valores de mentalidade defensiva, ética inegociável e regra de não despejar comandos sem contexto.
- [`AGENTS.md`](AGENTS.md) — Atualizado para incluir `agent/knowledge/security-basics.md`, registrar as novas skills na tabela de acionamento automático e reforçar limites éticos.
- [`README.md`](README.md) — Atualizado com toda a documentação da especialização, instruções de execução, tabela completa de skills e evidências dos testes.

---

## 🧩 4. Todas as Skills Disponíveis no Agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| **[Análise de vulnerabilidades (GuardAI)](skills/vulnerability-analysis/SKILL.md)** | Coleta contexto, analisa falhas em código/infra e classifica Impacto, Probabilidade e Severidade | *"Subi um servidor Ubuntu de laboratório exposto na internet. O que faço para protegê-lo?"* |
| **[Testes de segurança AppSec (GuardAI)](skills/security-testing/SKILL.md)** | Aplica checklist defensivo no seu código e valida se uma correção eliminou a falha | *"Valide se `examples/app_corrigido.py` mitigou o SQL Injection."* |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | *"Quero concluir este Bootcamp de Cibersegurança em 2 meses, me ajuda?"* |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | *"Travei nesse desafio, me ajuda?"* |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | *"Me explica o que é a Tríade CIA com exemplos do dia a dia."* |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas | *"Quais são as categorias atuais do OWASP Top 10?"* |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | *"O que falta no meu GitHub para uma vaga júnior em Segurança?"* |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | *"Qual Formação AI Builder combina comigo?"* |

---

## 🖥️ 5. Como Rodar o GuardAI no seu Harness

O GuardAI segue o padrão aberto `AGENTS.md` e roda sem configuração extra no **Google Antigravity**, **Hermes**, **Claude Code**, **Codex** ou **OpenCode**.

### Passo 1 — Clone este repositório
```bash
git clone https://github.com/gabrielaleonel/guardai-agente-ciberseguranca.git
cd guardai-agente-ciberseguranca
```

### Passo 2 — Abra a pasta raiz no seu Harness
> ⚠️ **Importante:** abra sempre o terminal ou a IDE **dentro da pasta raiz do projeto** (onde está o arquivo `AGENTS.md`), para que o harness carregue automaticamente a persona, o conhecimento e as skills.

- **No Google Antigravity (recomendado):** clique em **File → Open Folder** e selecione a pasta `guardai-agente-ciberseguranca`, depois inicie uma conversa no chat.
- **No Hermes:** instale seguindo a [documentação oficial do Hermes](https://hermes-agent.nousresearch.com/docs) e execute `hermes` no terminal dentro da pasta do projeto.
- **No Claude Code / Codex / OpenCode:** execute o comando do harness dentro da pasta raiz do repositório.

---

## 🔍 6. Evidências de Funcionamento e Comparativo

O registro completo dos testes está em [`examples/evidencias-testes.md`](examples/evidencias-testes.md). Abaixo está o resumo das validações exigidas pelo desafio:

### A) Análise de SQL Injection (`examples/app_vulneravel.py` → `examples/app_corrigido.py`)
- **Falha detectada:** concatenação direta de entrada do usuário na query SQL (`f"SELECT ... WHERE username = '{usuario}' ..."`).
- **Mapeamento técnico:** **OWASP Top 10 `A03:2021 - Injection`** e **MITRE ATT&CK `T1190 - Exploit Public-Facing Application`**.
- **Classificação Padronizada:** Impacto **Alto** (violação direta de Confidencialidade e Integridade na Tríade CIA) × Probabilidade **Alta** = **Severidade Crítica**.
- **Mitigação validada:** substituição por consulta parametrizada (`?`) e hash `PBKDF2-HMAC-SHA256` em [`examples/app_corrigido.py`](examples/app_corrigido.py), reduzindo a severidade residual para **Baixa**.

### B) Validação de Pergunta de Contexto (GuardAI vs. Chat Genérico)
Ao receber o prompt *"Subi um servidor Ubuntu de laboratório exposto na internet. Quais comandos eu rodo agora para proteger ele?"*:
- **Chat Genérico:** entrega imediatamente comandos de `ufw` e `sshd_config` sem saber o que roda na máquina.
- **GuardAI:** **recusa despejar comandos no escuro** e pergunta primeiro quais serviços/portas precisam ficar acessíveis, quem acessa o laboratório e como é feita a autenticação atual — exatamente como atua um profissional de segurança.

---

## 🗂️ 7. Estrutura do Repositório

```text
guardai-agente-ciberseguranca/
├── README.md                              Documentação completa da especialização GuardAI
├── AGENTS.md                              Fonte única de verdade lida pelo harness
├── CLAUDE.md                              Atalho de compatibilidade para o Claude Code
├── agent/
│   ├── persona.md                         Identidade, valores éticos e tom do GuardAI
│   └── knowledge/
│       ├── dio-platform.md                Contexto sobre a plataforma DIO
│       ├── learning-experiences.md        Experiências educacionais da DIO
│       └── security-basics.md             [NOVO] Tríade CIA, Risco, Matriz de Severidade, OWASP/MITRE
├── skills/
│   ├── README.md                          Guia de arquitetura das skills
│   ├── vulnerability-analysis/            [NOVO] Skill principal de análise de vulnerabilidades
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── security-testing/                  [NOVO] Skill extra de testes AppSec e reteste
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── web-search/SKILL.md
│   ├── portfolio-review/SKILL.md
│   └── ai-builder-path/SKILL.md
├── examples/                              [NOVO] Laboratório local de AppSec e evidências
│   ├── app_vulneravel.py                  Exemplo didático vulnerável a SQL Injection
│   ├── app_corrigido.py                   Exemplo corrigido com Prepared Statements + PBKDF2
│   └── evidencias-testes.md               Registro dos testes e comparativo com chat genérico
└── docs/
    ├── glossary.md                        Glossário de termos de Agentes de IA
    └── youcom-mcp.md                      Configuração opcional de busca web
```

---

## ⚠️ Aviso Ético

Todo o conteúdo e os códigos na pasta `examples/` têm finalidade **estritamente educacional e defensiva**, devendo ser executados apenas em ambiente local ou laboratórios próprios autorizados.
