# check-senha 🔐

Avaliador de força de senha e gerador de senhas fortes em Python.

## O que ele faz

- Avalia uma senha de exemplo em 6 critérios: tamanho, maiúscula, minúscula, número, símbolo e se é uma senha muito comum
- Dá nota de 0 a 6 e veredito: Fraca, Média ou Forte
- Gera uma senha forte aleatória com o tamanho que você escolher

## Como usar

```bash
python check_senha.py --avaliar "Teste123!"
python check_senha.py --gerar 16
```

Nunca avalie sua senha real aqui — use sempre uma senha de exemplo.

## Por que é útil para uma empresa

Senha fraca é a porta de entrada mais comum em invasões. Essa ferramenta mostra que você entende o básico de segurança que todo time precisa: política de senha, entropia e gerenciador de senhas.

## Tecnologias

Python 3 (só biblioteca padrão) • `secrets` para geração segura • `re` para validação
