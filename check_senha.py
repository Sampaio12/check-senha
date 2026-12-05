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
    alfabeto = string.ascii_letters + string.digits + SIMBOLOS
    while True:
        senha = "".join(secrets.choice(alfabeto) for _ in range(tamanho))
        veredito, _, _ = avaliar(senha)
        if veredito.startswith("Forte"):
            return senha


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
    if args.gerar:
        print(f"Senha gerada ({args.gerar} caracteres): {gerar(args.gerar)}")
        print("Guarde-a num gerenciador de senhas. Não a reuse em outros sites.")
    if not args.avaliar and not args.gerar:
        parser.print_help()


if __name__ == "__main__":
    main()
