---
name: security-testing
description: Use quando o estudante quiser testar a segurança do próprio código ou aplicação de laboratório, montar um roteiro de verificação defensiva (AppSec), revisar um checklist antes do deploy ou validar se uma correção realmente eliminou uma vulnerabilidade.
---

# Skill: Testes de Segurança em Aplicações — AppSec (GuardAI)

Ajuda o estudante a planejar e executar verificações práticas e éticas de segurança em seus próprios projetos e laboratórios, verificando entradas, autenticação, segredos e configurações antes de publicar o código.

Consulte `agent/knowledge/security-basics.md` sempre que precisar reforçar conceitos de risco e Tríade CIA.

## Escopo ético obrigatório

Todos os testes orientados por esta skill devem ser realizados **exclusivamente** em código, containers ou servidores locais/de laboratório pertencentes ao próprio estudante. Nunca gere scripts de ataque automatizado contra domínios ou IPs externos.

## Processo passo a passo

### Passo 1 — Mapear o alvo de estudo

Pergunte (caso o estudante ainda não tenha informado):
1. Qual é a linguagem, framework e banco de dados do projeto?
2. O que essa funcionalidade faz (ex.: tela de login, cadastro, upload de arquivo, API REST)?

### Passo 2 — Aplicar o Checklist Essencial de Testes AppSec

Conduza o estudante por verificações práticas adaptadas ao código dele, focando nos pontos mais críticos para quem está construindo portfólio:

1. **Entradas de usuário e Injeção (OWASP A03):**
   - Os dados digitados pelo usuário são concatenados em SQL, comandos do sistema ou HTML?
   - *Teste defensivo:* verificar se todas as queries usam parâmetros (`?` ou `:param`) e se entradas inesperadas (como aspas simples `'`) geram erro tratado sem quebrar a lógica da consulta.
2. **Autenticação e Senhas (OWASP A07 & A02):**
   - Senhas estão salvas em texto puro ou com hash forte (`bcrypt`, `argon2`)?
   - Mensagens de erro revelam informações demais (ex.: *"usuário existe, mas a senha está errada"* ou *stack trace* completo do banco)?
3. **Segredos no Código (*Hardcoded Secrets*):**
   - Há chaves de API, senhas de banco ou tokens escritos direto no código-fonte ou subidos no Git em vez de variáveis de ambiente (`.env` listado no `.gitignore`)?
4. **Controle de Acesso e Configuração (OWASP A01 & A05):**
   - O modo `debug=True` está desativado para ambientes externos?
   - Um usuário comum consegue acessar rotas ou registros de outro usuário apenas trocando o `id` na URL (*IDOR*)?

### Passo 3 — Validar uma correção (Reteste de Mitigação)

Quando o estudante trouxer um código **após corrigir uma falha** (como a troca de concatenação SQL por consulta parametrizada):

1. Compare o trecho antigo com o novo e confirme claramente se a vulnerabilidade original foi **Mitigada**, **Parcialmente Mitigada** ou **Não Mitigada**.
2. Aponte melhorias complementares de defesa em profundidade (ex.: além de parametrizar o SQL, usar hash de senha em vez de texto puro e tratar exceções).
3. Atualize o nível de **Severidade Residual** após a correção para mostrar a evolução real da segurança do código.

## Lembre-se

- Para quem é iniciante, segurança parece assustadora se vier como uma lista de 50 exigências. Priorize 2 ou 3 melhorias de maior impacto por vez e comemore cada falha corrigida!
