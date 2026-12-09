"""Motor da calculadora: avalia expressões matemáticas com segurança, sem usar eval()."""

import ast
import operator

OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


class ErroCalculo(Exception):
    """Erro amigável mostrado na tela."""


def _avaliar(no):
    if isinstance(no, ast.Expression):
        return _avaliar(no.body)
    if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
        return no.value
    if isinstance(no, ast.BinOp) and type(no.op) in OPERADORES:
        esquerda, direita = _avaliar(no.left), _avaliar(no.right)
        if isinstance(no.op, ast.Pow) and abs(direita) > 1000:
            raise ErroCalculo("Expoente grande demais")
        return OPERADORES[type(no.op)](esquerda, direita)
    if isinstance(no, ast.UnaryOp) and type(no.op) in OPERADORES:
        return OPERADORES[type(no.op)](_avaliar(no.operand))
    raise ErroCalculo("Expressão inválida")


def calcular(expressao: str) -> float:
    """Recebe algo como '2 × (3 + 4)' e devolve o resultado."""
    texto = (
        expressao.replace("×", "*").replace("÷", "/").replace("−", "-")
        .replace(",", ".").replace("^", "**").strip()
    )
    if not texto:
        raise ErroCalculo("Digite uma conta")
    try:
        arvore = ast.parse(texto, mode="eval")
        return _avaliar(arvore)
    except ZeroDivisionError:
        raise ErroCalculo("Não dá pra dividir por zero")
    except (SyntaxError, TypeError, ValueError):
        raise ErroCalculo("Expressão inválida")
    except OverflowError:
        raise ErroCalculo("Número grande demais")


def formatar(numero: float) -> str:
    """Mostra 4.0 como '4' e usa vírgula decimal no padrão brasileiro."""
    if isinstance(numero, float) and numero.is_integer() and abs(numero) < 1e15:
        numero = int(numero)
    if isinstance(numero, float):
        texto = f"{numero:.10g}"
    else:
        texto = str(numero)
    return texto.replace(".", ",")
