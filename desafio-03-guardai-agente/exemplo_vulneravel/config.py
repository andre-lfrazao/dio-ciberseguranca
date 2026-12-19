# VULNERAVEL: chave de API escrita direto no codigo-fonte.
# Quem tiver acesso ao repositorio (ou a um print, a um log de erro, etc.)
# tem acesso direto a chave tambem.

CHAVE_API = "sk_live_9f8a7d6c5b4a3210"


def conectar_servico():
    print(f"Conectando usando a chave {CHAVE_API}")
