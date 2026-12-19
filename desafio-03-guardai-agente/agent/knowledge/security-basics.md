# Base de Conhecimento — Fundamentos de Vulnerabilidades e Defesa

## 1. Injecao de SQL (SQL Injection)
- Risco comum quando entrada do usuario e concatenada diretamente em consultas SQL.
- Correcao principal: usar consultas parametrizadas / prepared statements e validar entradas no servidor.
- Referencia de comportamento: taticas de acesso inicial ou execucao/acesso a dados conforme o contexto da aplicacao (MITRE ATT&CK).

## 2. Autenticacao, Sessao e Segredos
- Risco comum: senhas fracas, tokens previsiveis, falta de MFA ou chaves/senhas hardcoded em codigo e repositorios.
- Correcao principal: armazenar segredos em variaveis de ambiente ou cofres, aplicar hashing forte de senhas e limitar tentativas de login.

## 3. Controle de Acesso (Autorizacao)
- Risco comum: verificar apenas se o usuario esta autenticado, mas nao se ele pode acessar aquele recurso especifico.
- Correcao principal: validar permissoes no back-end em toda requisicao sensivel e aplicar o principio do menor privilegio.

## 4. Exposicao de Dados e Configuracoes Inseguras
- Risco comum: debug ativo em producao, portas ou servicos desnecessarios abertos, falta de TLS ou logs expondo dados sensiveis.
- Correcao principal: revisar configuracoes padrao, remover segredos de logs, usar TLS e aplicar hardening.
