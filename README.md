# Calculadora de Notas

Projeto desenvolvido para a disciplina de Métodos Ágeis.

## Funcionalidades

- Cálculo de média ponderada
- Verificação da situação do aluno
- Validação de notas entre 0 e 10
- Testes automatizados com pytest

## Arquivos do projeto

- `calculadora.py` → código principal
- `test_calculadora.py` → testes automatizados
- `requirements.txt` → bibliotecas utilizadas
- `.gitignore` → arquivos ignorados pelo Git

## Como executar o projeto

No terminal, dentro da pasta do projeto:

```bash
python -m venv .venv
```

Depois ative o ambiente virtual:

```bash
.venv\Scripts\activate
```

Se funcionar, o terminal mostrará algo parecido com:

```bash
(.venv) C:\Users\Usuario\calc-notas>
```

## Instalação das bibliotecas

Com o ambiente virtual ativado, instale o pytest:

```bash
pip install pytest
```

Depois instale o pacote de cobertura de testes:

```bash
pip install pytest-cov
```

## Executando os testes

Para rodar os testes do projeto:

```bash
pytest -v
```
