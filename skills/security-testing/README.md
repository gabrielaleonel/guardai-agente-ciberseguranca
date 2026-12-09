# 🧪 Skill Extra: Testes de Segurança em Aplicações (`security-testing`)

Esta skill foi criada como **melhoria evolutiva ("Ideias para evoluir")** do desafio **GuardAI**, atendendo à sugestão da especialista de adicionar uma habilidade voltada para **testes de segurança e verificação pós-correção (AppSec)**.

## O que ela faz?

Enquanto a skill `vulnerability-analysis` analisa uma falha ou cenário sob demanda, a skill `security-testing` guia o estudante em um **roteiro proativo de testes defensivos** no próprio projeto antes de subir para o GitHub ou para produção:

- Verifica **injeção de dados** (*SQL Injection*, manipulação de entradas).
- Checa **armazenamento seguro de senhas** e exposição de mensagens de erro técnicas.
- Identifica **segredos expostos no código** (*hardcoded secrets* fora do `.env`).
- Executa o **reteste de validação**, comparando o antes e o depois para declarar formalmente se a vulnerabilidade foi mitigada e qual o risco residual.

## Exemplo de prompt para testar

```text
Corrigi o SQL Injection no arquivo examples/app_corrigido.py. Faça uma nova varredura e um teste de segurança AppSec para confirmar se a falha foi mitigada e me diga se ainda há alguma melhoria de defesa em profundidade.
```
