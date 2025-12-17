import json
import os

ARQUIVO = "memoria.json"


def carregar_memoria():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def salvar_memoria(memoria):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(memoria, f, ensure_ascii=False, indent=4)

