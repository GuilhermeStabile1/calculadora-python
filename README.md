<div align="center">

# 🧮 Calculadora em Python

Calculadora de mesa com interface moderna, feita em **Python** com **CustomTkinter**.

<img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/CustomTkinter-UI-6366F1?style=flat-square"/>
<img src="https://img.shields.io/badge/testes-pytest-22C55E?style=flat-square&logo=pytest&logoColor=white"/>

<img src="docs/print.png" width="300"/>

</div>

## ✨ Funcionalidades

- Soma, subtração, multiplicação, divisão, potência (`^`) e parênteses
- **Prévia do resultado** enquanto você digita
- Histórico da última conta
- Vírgula como separador decimal (padrão brasileiro)
- Funciona pelo **teclado**: números, `+ - * /`, `Enter` para calcular, `Backspace` para apagar e `Esc` para limpar
- Mensagens de erro amigáveis, como divisão por zero e expressão inválida

## 🔒 Seguro por padrão

A calculadora **não usa `eval()`**. As expressões são lidas com o módulo `ast` e só números e operadores matemáticos são aceitos. Qualquer outra coisa é rejeitada.

## ▶️ Como rodar

```bash
git clone https://github.com/GuilhermeStabile1/calculadora-python.git
cd calculadora-python
pip install -r requirements.txt
python app.py
```

## 🧪 Testes

```bash
pytest
```

## 📁 Estrutura

```
calculadora-python/
├── app.py               # interface gráfica
├── calculadora/
│   └── core.py          # motor de cálculo (sem eval)
└── tests/
    └── test_core.py     # testes automatizados
```
