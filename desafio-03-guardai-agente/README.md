# Desafio 3: GuardAI — Especializando um agente em análise de vulnerabilidades

> Nota: material de estudo com foco defensivo. O código analisado (`exemplo_vulneravel/`) roda em um banco SQLite em memória, só pra demonstração, sem nenhum alvo real.

## Como fiz pelo celular

O repositório base ([dio-agent](https://github.com/digitalinnovationone/dio-agent)) pede pra escolher um harness — ele lista cinco opções (Google Antigravity, Claude Code, Codex, OpenCode e Hermes, sendo o Antigravity o recomendado no próprio README; a Expert usou o Hermes na aula, mas não é o único caminho) — e abrir nele a pasta que tem o `AGENTS.md`, que o harness lê sozinho pra saber quem é o agente. O problema é que nenhuma dessas cinco opções roda direto no celular sem um computador (ou pelo menos um ambiente remoto) por trás: todas são programas de desktop ou de terminal.

Sem computador disponível agora, não tive como instalar nenhum dos cinco. Pra não ficar só na teoria, reproduzi em Python puro a mesma ideia: um `app.py` que lê a persona, a base de conhecimento e a skill como arquivos de contexto antes de analisar um cenário, igual ao que qualquer um desses harnesses faria ao ler o `AGENTS.md`. Mantive a mesma estrutura de pastas do repositório oficial (`agent/persona.md`, `agent/knowledge/`, `skills/<nome-da-skill>/SKILL.md`), só que sem o harness rodando por trás — é a lógica e o conteúdo da especialização, sem a ferramenta.

## A especialização que dei ao agente, e por quê

O GuardAI original só respondia de forma solta. A especialização que criei faz ele sempre analisar um cenário de segurança na mesma estrutura: contexto, impacto, probabilidade, severidade, referência MITRE ATT&CK e correção prática. Escolhi focar em vulnerabilidade mais comum no dia a dia de quem programa — SQL Injection por concatenação de string — porque é fácil de reproduzir em um exemplo pequeno e de mostrar a diferença clara entre "antes" e "depois" da correção.

## Quais arquivos criei ou alterei

* `skills/vulnerability-analysis/SKILL.md`: já existia o passo a passo da análise; acrescentei o cabeçalho com `name` e `description` no topo do arquivo, que estava faltando.
* `agent/knowledge/security-basics.md`: base de conhecimento com os 4 temas de vulnerabilidade mais comuns (SQL Injection, autenticação/segredos, controle de acesso, exposição de configuração).
* `agent/persona.md`: define o tom direto e técnico do GuardAI.
* `AGENTS.md`: acrescentei a tabela com `name` e `description` da skill, que é o que o agente usa pra saber quando aplicar cada skill.
* `exemplo_vulneravel/consulta.py`: código de exemplo com a falha (consulta SQL montada por concatenação, igual ao que a Expert pede no passo 2 do desafio).
* `exemplo_vulneravel/consulta_corrigida.py`: mesma consulta, agora parametrizada, pra reproduzir o passo 3 (corrigir e validar que a falha foi fechada).
* `exemplo_vulneravel/config.py`: segundo exemplo, dessa vez de credencial exposta (chave de API escrita direto no código).
* `exemplo_vulneravel/config_corrigida.py`: mesma chave, agora vinda de variável de ambiente, sem aparecer no código.
* `app.py`: antes só imprimia uma frase fixa de exemplo. Mudei pra ele ler o conteúdo real dos quatro arquivos de `exemplo_vulneravel/` e analisar cada um, diferenciando severidade conforme o código ainda tem concatenação/segredo exposto ou já foi corrigido. No fim, também mandei uma pergunta solta pro agente (sem vir de nenhum arquivo), só descrevendo um cenário em texto, pra testar se ele responde bem além dos exemplos prontos.

## Como rodar

```
python app.py
```

O script carrega persona, base de conhecimento e skill, analisa `exemplo_vulneravel/consulta.py` (vulnerável) e depois `exemplo_vulneravel/consulta_corrigida.py` (corrigido), imprimindo a análise completa dos dois no terminal.

Pra ver a falha sendo explorada de fato (sem o GuardAI, só o código isolado):

```
python exemplo_vulneravel/consulta.py
python exemplo_vulneravel/consulta_corrigida.py
```

## Evidência (saída real do terminal, Termux)

Rodando o código vulnerável, uma entrada como `' OR '1'='1` no campo de nome faz a consulta trazer todos os usuários da tabela, não só um:

```
--- Busca com SQL Injection no campo de nome ---
[consulta montada] SELECT * FROM usuarios WHERE nome = '' OR '1'='1'
[(1, 'admin', 'senha123'), (2, 'operador', 'mudar123')]
```

Rodando a versão corrigida com a mesma entrada, a consulta não retorna nada, porque o texto digitado agora é tratado como dado e não como parte do comando SQL:

```
--- Mesma tentativa de injection de antes, agora neutralizada ---
[]
```

E a análise do GuardAI sobre os dois arquivos (`python app.py`) muda de **Severidade: Alta**, no vulnerável, pra **Severidade: Baixa**, no corrigido — a skill reconhece a diferença entre concatenação e parâmetro, não só a presença da palavra SQL no código.

O mesmo acontece no segundo exemplo, de credencial exposta: em `config.py` a chave está escrita direto no código, e a análise sai como **Severidade: Alta**, por `T1552 (Unsecured Credentials)`; em `config_corrigida.py`, a mesma chave passa a vir de `os.environ.get(...)`, e a análise reconhece isso e cai pra **Severidade: Baixa**. Mostra que a skill não aprendeu só o caso de SQL, ela segue a mesma lógica (onde o dado sensível é tratado) pra outro tipo de falha.

Por fim, testei o agente também com uma pergunta solta, sem vir de arquivo nenhum, pra ver se ele responde bem além dos dois exemplos prontos:

```
--- Pergunta livre feita ao GuardAI ---
Encontrei um servidor com o modo debug ativo em producao e a porta de administracao aberta pra internet. Isso e um problema?

=== Analise GuardAI ===
Severidade: Media
Impacto: Exposicao indevida, falha de controle ou degradacao de servico dependendo do ativo.
Probabilidade: Depende da exposicao do endpoint/servico e das permissoes atuais.
Referencia MITRE ATT&CK: Avaliar taticas iniciais e de acesso a dados conforme o fluxo do sistema
Correcao recomendada: Mapear entrada, autenticar e autorizar no servidor, aplicar principio do menor privilegio e monitorar logs para detectar tentativas anormais.
```

Pra esse caso a skill não tinha uma regra específica, então ela caiu no caso genérico — o que já é esperado, mas mostra que o próximo passo natural seria acrescentar uma regra própria pra "serviço/porta exposta" em vez de deixar tudo que não é SQL nem credencial cair no mesmo lugar.

## Antes e depois da especialização

Pra deixar claro o que a skill realmente mudou, aqui vai um resumo de como o GuardAI respondia antes de eu especializar ele e como responde agora:

| | Antes | Depois |
|---|---|---|
| Resposta a um código com falha | Comentário solto, sem estrutura fixa | Sempre contexto, impacto, probabilidade, severidade, MITRE ATT&CK e correção, nessa ordem |
| SQL Injection vs. consulta parametrizada | Não distinguia, tratava os dois como "tem SQL" | Reconhece a diferença e muda a severidade de Alta pra Baixa |
| Credencial no código vs. variável de ambiente | Não tinha regra pra isso | Reconhece a diferença e muda a severidade de Alta pra Baixa |
| Pergunta fora dos exemplos prontos | Não tinha garantia de resposta estruturada | Cai num caso genérico, mas ainda estruturado (sabe que não sabe tudo, mas não quebra) |

## Limitações assumidas

Pra deixar claro o que este projeto não cobre, e por quê:

* Não rodei nenhum dos cinco harnesses oficiais (Antigravity, Claude Code, Codex, OpenCode, Hermes) — todos exigem um computador ou ambiente remoto por trás, que não tive disponível.
* Não testei o agente contra um servidor real exposto na internet, como a aula sugere na etapa final — isso exigiria uma VM ou VPS, que também não tive.
* O que ficou garantido, mesmo sem essas duas partes, foi a especialização em si: a skill nova, a base de conhecimento, a referência no `AGENTS.md` e a prova de que o comportamento muda de fato com casos reais de código (vulnerável/corrigido), com saída real de terminal como evidência.

## O que ficou mais claro pra mim

Dar uma skill pro agente não é só escrever um texto bonito em markdown — é fazer o agente de fato mudar o comportamento com base nesse arquivo, e isso só fica evidente testando com um caso real de código, vulnerável e depois corrigido, e comparando a saída. Sem isso, fica só a promessa de que a skill funciona, sem provar.
