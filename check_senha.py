#!/usr/bin/env python3
"""
check-senha — Avaliador e gerador de senhas fortes.

Avalia uma senha de exemplo (nunca use sua senha real aqui) e
gera uma senha forte aleatória.

Exemplo:
    python check_senha.py --avaliar "Teste123!"
    python check_senha.py --gerar 16
"""
import argparse
import re
import secrets
import string

SIMBOLOS = "!@#$%&*?+-="
TAMANHO_MINIMO = 8
TAMANHO_MAXIMO = 1024


def avaliar(senha):
    pontos = []
    nota = 0
    if len(senha) >= 12:
        nota += 2
        pontos.append("tamanho >= 12")
    elif len(senha) >= 8:
        nota += 1
        pontos.append("tamanho >= 8")
    else:
        pontos.append("curta demais (menos de 8 caracteres)")
    for nome, padrao in [
        ("letra maiúscula", r"[A-Z]"),
        ("letra minúscula", r"[a-z]"),
        ("número", r"\d"),
        ("símbolo", r"[!@#$%&*?+\-=]"),
    ]:
        if re.search(padrao, senha):
            nota += 1
            pontos.append(f"tem {nome}")
        else:
            pontos.append(f"falta {nome}")
    if senha.lower() in ("123456", "senha", "password", "admin", "12345678"):
        nota = 0
        pontos.append("senha muito comum — troque imediatamente")
    if nota >= 5:
        veredito = "Forte ✅"
    elif nota >= 3:
        veredito = "Média ⚠️"
    else:
        veredito = "Fraca ❌"
    return veredito, nota, pontos


def gerar(tamanho=16):
    """Gera uma senha aleatória com todas as quatro classes de caracteres."""
    if not isinstance(tamanho, int) or isinstance(tamanho, bool):
        raise ValueError("O tamanho deve ser um número inteiro.")
    if not TAMANHO_MINIMO <= tamanho <= TAMANHO_MAXIMO:
        raise ValueError(
            f"O tamanho deve estar entre {TAMANHO_MINIMO} e {TAMANHO_MAXIMO} caracteres."
        )

    grupos = (
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        SIMBOLOS,
    )
    caracteres = [secrets.choice(grupo) for grupo in grupos]
    alfabeto = "".join(grupos)
    caracteres.extend(
        secrets.choice(alfabeto) for _ in range(tamanho - len(caracteres))
    )
    secrets.SystemRandom().shuffle(caracteres)
    return "".join(caracteres)


def main():
    parser = argparse.ArgumentParser(description="Avaliador e gerador de senhas")
    parser.add_argument("--avaliar", help="Senha de exemplo para avaliar (nunca a real)")
    parser.add_argument("--gerar", type=int, metavar="N", help="Gerar senha forte com N caracteres")
    args = parser.parse_args()

    if args.avaliar:
        veredito, nota, pontos = avaliar(args.avaliar)
        print(f"Senha: {'*' * len(args.avaliar)}")
        print(f"Nota: {nota}/6 — {veredito}")
        for p in pontos:
            print(f"  - {p}")
    if args.gerar is not None:
        try:
            senha = gerar(args.gerar)
        except ValueError as exc:
            parser.error(str(exc))
        print(f"Senha gerada ({args.gerar} caracteres): {senha}")
        print("Guarde-a num gerenciador de senhas. Não a reuse em outros sites.")
    if not args.avaliar and args.gerar is None:
        parser.print_help()


if __name__ == "__main__":
    main()
