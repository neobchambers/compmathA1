import math
import cmath

TOL = 1e-9
MAX_ITER = 200

DATA = {
    "P1": {
        "a": -0.5,
        "b": 3,
        "x0": 2.2
    },
    "P2": {
        "a": 0,
        "b": 1,
        "x0": 0.5
    },
    "P3": {
        "a": 3,
        "b": 5.5,
        "x0": 5.5
    },
    "P4": {
        "a": -5,
        "b": 5,
        "x0": -3
    }
}


def f(problem, x):

    if problem == "P1":
        return x**3 - 5*x**2 + 12*x - 8

    elif problem == "P2":
        if isinstance(x, complex):
            return cmath.exp(-x) - 4*x
        return math.exp(-x) - 4*x

    elif problem == "P3":
        return (x - 4)**3

    elif problem == "P4":
        if isinstance(x, complex):
            return cmath.atan(x + 1)
        return math.atan(x + 1)


def df(problem, x):

    if problem == "P1":
        return 3*x**2 - 10*x + 12

    elif problem == "P2":
        return -math.exp(-x) - 4

    elif problem == "P3":
        return 3*(x - 4)**2

    elif problem == "P4":
        return 1 / (1 + (x + 1)**2)


def g(problem, x):

    if problem == "P1":
        return x - f(problem, x) / 5

    elif problem == "P2":
        return math.exp(-x) / 4

    elif problem == "P3":
        return x - f(problem, x)

    elif problem == "P4":
        return x - math.atan(x + 1)


def is_valid(x):

    try:
        if isinstance(x, complex):
            return (
                math.isfinite(x.real)
                and math.isfinite(x.imag)
                and abs(x) <= 1e12
            )

        return math.isfinite(x) and abs(x) <= 1e12

    except (TypeError, ValueError, OverflowError):
        return False


def create_result(problem, root, iterations, steps, status):

    residual = None
    
    if root is not None and is_valid(root):
        try:
            residual = abs(f(problem, root))
        except (ValueError, OverflowError, TypeError):
            residual = None

    return {
        "root": root,
        "iterations": iterations,
        "final_step": steps[-1][1] if steps else None,
        "residual": residual,
        "status": status,
        "steps": steps
    }


def create_result(problem, root, iterations, steps, status):

    residual = None

    if root is not None and is_valid(root):
        try:
            residual = abs(f(problem, root))
        except (ValueError, OverflowError, TypeError):
            residual = None

    return {
        "root": root,
        "iterations": iterations,
        "final_step": steps[-1][1] if steps else None,
        "residual": residual,
        "status": status,
        "steps": steps
    }