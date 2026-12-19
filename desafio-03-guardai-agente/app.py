from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def ler_arquivo(caminho_relativo: str) -> str:
    caminho = BASE_DIR / caminho_relativo
    if not caminho.exists():
        return f"[Arquivo nao encontrado: {caminho_relativo}]"
    return caminho.read_text(encoding="utf-8")


def avaliar_cenario(cenario: str) -> str:
    texto = cenario.lower()

    # Primeiro verifica se e codigo de consulta SQL, e dentro disso distingue
    # se a entrada do usuario ainda e concatenada na string ou se ja virou parametro
    parece_sql = "select " in texto
    usa_concatenacao = '" + ' in cenario or "' + " in cenario
    usa_parametro = "execute(consulta, (" in texto or "where nome = ?" in texto

    if parece_sql and usa_concatenacao and not usa_parametro:
        severidade = "Alta"
        impacto = "Possivel leitura, alteracao ou remocao indevida de dados no banco."
        probabilidade = "Alta quando a entrada do usuario chega sem tratamento a consulta."
        mitre = "T1190 (Exploit Public-Facing Application) / T1059 (Command and Scripting Interpreter - conforme contexto)"
        correcao = (
            "Substituir concatenacao de strings por consultas parametrizadas (prepared statements), "
            "validar tipos/formatos no servidor e usar usuario de banco com menor privilegio."
        )
    elif parece_sql and usa_parametro and not usa_concatenacao:
        severidade = "Baixa"
        impacto = "Entrada do usuario e tratada como dado (parametro), nao como parte do comando SQL."
        probabilidade = "Baixa para este vetor especifico de SQL Injection nessa consulta."
        mitre = "T1190 (Exploit Public-Facing Application) - vetor mitigado pela parametrizacao"
        correcao = (
            "Nenhuma acao adicional pra este ponto. Manter o padrao de prepared statements em toda "
            "nova consulta e nao reintroduzir concatenacao de entrada do usuario na string SQL."
        )
    elif "sql" in texto or "select " in texto or "concaten" in texto:
        severidade = "Alta"
        impacto = "Possivel leitura, alteracao ou remocao indevida de dados no banco."
        probabilidade = "Alta quando a entrada do usuario chega sem tratamento a consulta."
        mitre = "T1190 (Exploit Public-Facing Application) / T1059 (Command and Scripting Interpreter - conforme contexto)"
        correcao = (
            "Substituir concatenacao de strings por consultas parametrizadas (prepared statements), "
            "validar tipos/formatos no servidor e usar usuario de banco com menor privilegio."
        )
    elif "senha" in texto or "token" in texto or "chave" in texto or "secret" in texto:
        # Mesma logica do SQL: nao basta citar "chave"/"senha", importa onde o valor vem
        usa_variavel_ambiente = "os.environ" in texto or "os.getenv" in texto
        valor_escrito_direto = '= "' in cenario or "= '" in cenario

        if usa_variavel_ambiente and not valor_escrito_direto:
            severidade = "Baixa"
            impacto = "O valor da credencial nao fica gravado no codigo-fonte nem no repositorio."
            probabilidade = "Baixa pra este vetor, desde que a variavel de ambiente esteja protegida no servidor."
            mitre = "T1552 (Unsecured Credentials) - vetor mitigado ao tirar o segredo do codigo"
            correcao = (
                "Nenhuma acao adicional pra este ponto. Garantir que a variavel de ambiente "
                "so fique acessivel a quem precisa e que ela nao va parar em log."
            )
        else:
            severidade = "Alta"
            impacto = "Acesso indevido a contas, sistemas ou servicos externos."
            probabilidade = "Media a alta se credenciais ficarem expostas em codigo, logs ou repositorios."
            mitre = "T1552 (Unsecured Credentials)"
            correcao = (
                "Remover segredos do codigo, mover para variaveis de ambiente ou cofre seguro, "
                "rotacionar credenciais expostas e exigir autenticacao forte."
            )
    else:
        severidade = "Media"
        impacto = "Exposicao indevida, falha de controle ou degradacao de servico dependendo do ativo."
        probabilidade = "Depende da exposicao do endpoint/servico e das permissoes atuais."
        mitre = "Avaliar taticas iniciais e de acesso a dados conforme o fluxo do sistema"
        correcao = (
            "Mapear entrada, autenticar e autorizar no servidor, aplicar principio do menor privilegio "
            "e monitorar logs para detectar tentativas anormais."
        )

    return (
        "=== Analise GuardAI ===\n"
        f"Contexto avaliado: {cenario.strip()}\n"
        f"Severidade: {severidade}\n"
        f"Impacto: {impacto}\n"
        f"Probabilidade: {probabilidade}\n"
        f"Referencia MITRE ATT&CK: {mitre}\n"
        f"Correcao recomendada: {correcao}\n"
    )


def main():
    persona = ler_arquivo("agent/persona.md")
    conhecimento = ler_arquivo("agent/knowledge/security-basics.md")
    skill = ler_arquivo("skills/vulnerability-analysis/SKILL.md")

    print("GuardAI carregado com sucesso.")
    print(f"Arquivos base lidos: persona ({len(persona)} chars), "
          f"base ({len(conhecimento)} chars), skill ({len(skill)} chars).\n")

    # Em vez de uma frase pronta, o GuardAI le o codigo de verdade que esta
    # em exemplo_vulneravel/consulta.py e analisa em cima dele
    codigo_vulneravel = ler_arquivo("exemplo_vulneravel/consulta.py")
    print("--- GuardAI analisando exemplo_vulneravel/consulta.py ---")
    print(avaliar_cenario(codigo_vulneravel))

    codigo_corrigido = ler_arquivo("exemplo_vulneravel/consulta_corrigida.py")
    print("--- GuardAI reavaliando apos a correcao (consulta_corrigida.py) ---")
    print(avaliar_cenario(codigo_corrigido))

    # Segundo caso, pra provar que a skill nao decorou so o exemplo de SQL:
    # chave de API hardcoded no codigo vs. chave vinda de variavel de ambiente
    config_vulneravel = ler_arquivo("exemplo_vulneravel/config.py")
    print("--- GuardAI analisando exemplo_vulneravel/config.py ---")
    print(avaliar_cenario(config_vulneravel))

    config_corrigida = ler_arquivo("exemplo_vulneravel/config_corrigida.py")
    print("--- GuardAI reavaliando apos a correcao (config_corrigida.py) ---")
    print(avaliar_cenario(config_corrigida))

    # Por fim, uma pergunta livre, sem vir de arquivo nenhum, so pra simular
    # uma conversa de verdade com o agente (etapa 5 do desafio)
    pergunta_livre = (
        "Encontrei um servidor com o modo debug ativo em producao e a porta de "
        "administracao aberta pra internet. Isso e um problema?"
    )
    print(f"--- Pergunta livre feita ao GuardAI ---\n{pergunta_livre}\n")
    print(avaliar_cenario(pergunta_livre))


if __name__ == "__main__":
    main()
