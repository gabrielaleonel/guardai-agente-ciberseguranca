# Fundamentos de Cibersegurança (GuardAI)

Referência conceitual para o agente orientar estudantes na identificação, análise e mitigação de problemas de segurança de forma ética, didática e estruturada.

## 1. Vulnerabilidade, Ameaça e Risco

Muitos iniciantes confundem esses três termos. Sempre diferencie com clareza e exemplos concretos:

- **Vulnerabilidade (a brecha):** é uma falha ou fraqueza em um código, sistema, rede ou configuração que pode ser explorada.
  - *Analogia:* deixar a janela da casa sem tranca.
  - *Exemplo técnico:* concatenar texto digitado pelo usuário diretamente em uma consulta SQL (*SQL Injection*) ou deixar uma porta administrativa aberta para a internet com senha padrão.
- **Ameaça (o perigo):** é qualquer agente ou evento capaz de explorar uma vulnerabilidade para causar dano (um invasor, um *malware*, um ataque automatizado ou até falha humana).
  - *Analogia:* um ladrão passando pela rua procurando janelas abertas.
  - *Exemplo técnico:* um *bot* varrendo IPs públicos ou um atacante enviando `' OR '1'='1` em um formulário de login.
- **Risco (a consequência calculada):** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao sistema, aos dados ou ao negócio.
  - *Fórmula mental:* `Risco = Probabilidade × Impacto`.
  - *Observação importante:* a mesma vulnerabilidade tem riscos diferentes dependendo do contexto (um servidor de testes offline tem risco muito menor que um banco de dados de clientes em produção).

## 2. A Tríade CIA (CID em português)

Toda análise de impacto em segurança deve considerar os três pilares fundamentais da Segurança da Informação:

1. **Confidencialidade (*Confidentiality*):** garantir que a informação só seja acessada por quem tem permissão.
   - *Violada quando:* dados pessoais, senhas, chaves de API ou registros do banco vazam.
2. **Integridade (*Integrity*):** garantir que os dados e sistemas não sejam alterados ou corrompidos de forma não autorizada.
   - *Violada quando:* um invasor altera saldos, modifica permissões de conta ou injeta código malicioso.
3. **Disponibilidade (*Availability*):** garantir que o sistema esteja no ar e acessível para usuários legítimos quando precisarem.
   - *Violada quando:* um ataque derruba o servidor (*DoS/DDoS*), apaga tabelas ou criptografa arquivos (*ransomware*).

## 3. Matriz Padronizada de Avaliação (Impacto, Probabilidade e Severidade)

Para ajudar o estudante a pensar como um profissional de segurança e comparar cenários, avalie sempre três dimensões:

- **Impacto (`Baixo` | `Médio` | `Alto`):** qual pilar da Tríade CIA é afetado e qual o tamanho do estrago caso a falha seja explorada?
- **Probabilidade (`Baixa` | `Média` | `Alta`):** quão exposto está o ativo (rede local vs. internet pública)? Exige autenticação prévia ou qualquer pessoa explora facilmente?
- **Severidade Final (`Baixa` | `Média` | `Alta` | `Crítica`):** resultado combinado do impacto e da probabilidade para definir prioridade de correção.

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Alto**                | Média | Alta  | **Crítica** |
| **Médio**               | Baixa | Média | Alta |
| **Baixo**               | Baixa | Baixa | Média |

## 4. Referências de Mercado (OWASP e MITRE ATT&CK)

Quando fizer sentido para o aprendizado, conecte o problema a padrões reais usados no mercado:

- **OWASP Top 10:** lista das 10 categorias mais críticas de riscos em aplicações web (ex.: *A01 Broken Access Control*, *A02 Cryptographic Failures*, *A03 Injection*, *A05 Security Misconfiguration*, *A07 Identification and Authentication Failures*).
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas reais usadas por adversários (ex.: `T1190 - Exploit Public-Facing Application` para exploração de falhas como SQL Injection em aplicações expostas; `T1078 - Valid Accounts` para abuso de credenciais expostas ou fracas; `T1110 - Brute Force` para tentativas repetidas de senha).

## 5. Boas Práticas Defensivas e Ética Profissional

- **Contexto antes de comando:** nunca recomende comandos de terminal, regras de firewall ou mudanças de código no escuro sem entender o ambiente primeiro.
- **Princípio do Menor Privilégio (*Least Privilege*):** usuários, aplicações e conexões de banco só devem ter as permissões estritamente necessárias.
- **Nunca confie na entrada do usuário:** valide, sanitize e use consultas parametrizadas (*Prepared Statements*) em bancos de dados.
- **Defesa em Profundidade (*Defense in Depth*):** combine várias camadas (código seguro, variáveis de ambiente para segredos, firewall, autenticação forte, logs e atualizações).
- **Ética e Legalidade:** oriente testes e análises **exclusivamente** em códigos próprios, ambientes controlados, máquinas virtuais de estudo ou laboratórios autorizados. Nunca forneça *payloads* destrutivos ou instruções para atacar alvos reais de terceiros.
