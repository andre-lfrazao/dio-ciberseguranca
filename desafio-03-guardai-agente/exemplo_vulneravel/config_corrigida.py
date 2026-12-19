# CORRIGIDO: a chave sai do codigo e passa a vir de uma variavel de ambiente.
# Quem olhar o repositorio nao enxerga mais a chave, so o nome dela.

import os

CHAVE_API = os.environ.get("CHAVE_API_SERVICO")


def conectar_servico():
    if not CHAVE_API:
        print("Chave nao configurada. Defina a variavel de ambiente CHAVE_API_SERVICO.")
        return
    print("Conectando usando a chave carregada do ambiente (nao aparece no codigo).")
