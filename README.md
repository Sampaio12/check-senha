# check-senha 🔐

Avaliador de força de senha e gerador de senhas fortes em Python.

## O que ele faz

- Avalia uma senha de exemplo em 6 critérios: tamanho, maiúscula, minúscula, número, símbolo e se é uma senha muito comum
- Dá nota de 0 a 6 e veredito: Fraca, Média ou Forte
- Gera senhas aleatórias usando o módulo criptográfico `secrets`
- Garante ao menos uma letra minúscula, uma maiúscula, um número e um símbolo em cada senha gerada
- Valida o tamanho solicitado (de 8 a 1024 caracteres), evitando laços infinitos para entradas inválidas

## Como usar

```bash
python check_senha.py --avaliar "Teste123!"
python check_senha.py --gerar 16
```

Nunca avalie sua senha real aqui — use sempre uma senha de exemplo.

## Testes

Execute a suíte de testes com a biblioteca padrão do Python:

```bash
python -m unittest discover -s tests -v
```

## Por que é útil para uma empresa

Senha fraca é uma porta de entrada comum em invasões. Essa ferramenta demonstra fundamentos de segurança: política de senha, geração criptograficamente segura e uso de gerenciador de senhas.

## Tecnologias

Python 3 (só biblioteca padrão) • `secrets` para geração segura • `re` para validação • `unittest` para testes
