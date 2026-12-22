import ast
import operator

ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

ALLOWED_UNARY = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _eval_node(node):
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)

    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in ALLOWED_OPERATORS:
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponent is too large.")
        return ALLOWED_OPERATORS[type(node.op)](left, right)

    if isinstance(node, ast.UnaryOp) and type(node.op) in ALLOWED_UNARY:
        return ALLOWED_UNARY[type(node.op)](_eval_node(node.operand))

    raise ValueError("Unsupported expression.")


def calculate(expression):
    if not expression or not expression.strip():
        return "Please enter a math expression (e.g. 2 + 3 * 4)."

    try:
        tree = ast.parse(expression.strip(), mode="eval")
        return str(_eval_node(tree))
    except ZeroDivisionError:
        return "Math error: cannot divide by zero."
    except ValueError as e:
        return f"Math error: {e}"
    except (SyntaxError, TypeError):
        return "Invalid math expression. Use numbers and operators (+, -, *, /, **, %)."