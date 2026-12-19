# Desafio 1: Brute Force com Medusa e Kali Linux

Aqui eu registro o que estudei sobre ataques de força bruta, *password spraying* e enumeração usando Kali Linux e Medusa, junto com formas de se proteger desse tipo de tentativa de acesso.

> Nota: material de estudo e defesa. Os exemplos de usuários, senhas e endereços são fictícios e só servem para contexto de laboratório.

## Como fiz esse estudo pelo celular

Eu não tenho computador com máquinas virtuais rodando Kali Linux e Metasploitable 2 localmente, então fiz o estudo pelo celular. O foco aqui foi entender bem como esses ataques funcionam na prática, como as ferramentas se comportam, como montar listas simples de teste e o que fazer para bloquear ou dificultar isso.

## O que estudei sobre os ataques

* Força bruta comum: testar várias combinações de usuário e senha até acertar uma válida.
* *Password spraying*: em vez de insistir várias vezes na mesma conta (o que costuma gerar bloqueio), testar poucas senhas bem comuns em vários usuários diferentes.
* Enumeração de usuários: descobrir nomes de contas que existem no serviço ou sistema para focar melhor os testes.

## Cenários que analisei

* **FTP:** servidores de arquivos que aceitam login quando há senhas fracas ou padrão.
* **Formulário web (tipo DVWA):** páginas de login sem limite de tentativas, bloqueio temporário ou proteção contra automação. No módulo `http` do Medusa isso funciona passando os nomes dos campos do formulário (`username`, `password`) e um texto que aparece na tela quando o login falha, pra ferramenta saber diferenciar tentativa certa de errada.
* **SMB:** serviços de rede interna/corporativa mal configurados, onde *password spraying* e enumeração costumam chamar atenção.

## Como montei as wordlists

Nada muito elaborado: fiz listas curtas pensando em usuários e senhas que aparecem demais em configuração padrão ou em vazamentos conhecidos (`admin`, `123456`, `qwerty`, variações com "123" no final). Em um cenário real essa lista cresceria bastante e poderia vir de dicionários públicos tipo rockyou, mas pra estudo preferi manter pequena e controlada, só pra entender a lógica do ataque e não gerar uma lista gigante sem necessidade.

## Arquivos da pasta `exemplos/`

* `usuarios_exemplo.txt`: lista curta com nomes de usuário fictícios.
* `senhas_exemplo.txt`: lista curta com senhas comuns e fracas de exemplo.
* `comandos_referencia.txt`: comandos de referência de `nmap`, `medusa` e `hydra` (incluindo o módulo de formulário web), pra consulta.

## Outras ferramentas do curso

O curso também passa por Hydra, Ncrack, John e Patator (WPScan é mais focado em WordPress). Na prática Hydra e Ncrack fazem algo parecido com o Medusa, cada um com sua sintaxe; o John entra depois, pra quebrar hash de senha já capturada; e o Patator serve pro mesmo tipo de ataque em outros protocolos. Não cheguei a testar os quatro, mas deixei um exemplo de Hydra no arquivo de comandos só pra comparar a sintaxe com o Medusa.

## Como se proteger

* Usar senhas fortes e ativar MFA (autenticação em dois fatores) sempre que possível.
* Aplicar limite de requisições (*rate limiting*), bloqueio temporário após várias falhas e monitorar logs de login.
* Evitar deixar serviços expostos sem necessidade e revisar permissões/configurações de rede.

## O que ficou mais claro pra mim

O ponto principal é que muitos ataques não dependem de algo super complexo, mas sim de senha fraca, falta de controle de tentativas e falta de monitoramento. Combinar boas senhas, MFA, bloqueio de tentativas e acompanhamento de logs já reduz bastante o risco.
