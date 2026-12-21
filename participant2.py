import cmath

from common import (
    DATA,
    TOL,
    MAX_ITER,
    f,
    is_valid,
    create_result
)


def false_position(problem):

    a = DATA[problem]["a"]
    b = DATA[problem]["b"]

    fa = f(problem, a)
    fb = f(problem, b)

    steps = []

    if fa == 0:
        return create_result(problem, a, 0, steps, "converged")

    if fb == 0:
        return create_result(problem, b, 0, steps, "converged")

    if fa * fb > 0:
        return create_result(problem, None, 0, steps, "no_bracket")

    previous = None

    for i in range(1, MAX_ITER + 1):

        denominator = fb - fa

        if denominator == 0:
            return create_result(
                problem, None, i - 1, steps, "failed"
            )

        x = a - fa * (b - a) / denominator

        if not is_valid(x):
            return create_result(
                problem, x, i, steps, "diverged"
            )

        fx = f(problem, x)

        if fx == 0:
            return create_result(
                problem, x, i, steps, "converged"
            )

        if previous is not None:

            step = abs(x - previous)
            steps.append((i, step))

            if step < TOL:
                return create_result(
                    problem, x, i, steps, "converged"
                )

        if fa * fx < 0:
            b = x
            fb = fx
        else:
            a = x
            fa = fx

        previous = x

    return create_result(
        problem, x, MAX_ITER, steps, "max_iter"
    )


def secant(problem):

    x0 = DATA[problem]["a"]
    x1 = DATA[problem]["b"]

    f0 = f(problem, x0)
    f1 = f(problem, x1)

    steps = []

    for i in range(1, MAX_ITER + 1):

        denominator = f1 - f0

        if denominator == 0:
            return create_result(
                problem, x1, i - 1, steps, "failed"
            )

        x2 = x1 - f1 * (x1 - x0) / denominator

        if not is_valid(x2):
            return create_result(
                problem, x2, i, steps, "diverged"
            )

        f2 = f(problem, x2)

        step = abs(x2 - x1)

        steps.append((i, step))

        if f2 == 0 or step < TOL:
            return create_result(
                problem, x2, i, steps, "converged"
            )

        x0, x1 = x1, x2
        f0, f1 = f1, f2

    return create_result(
        problem, x2, MAX_ITER, steps, "max_iter"
    )


def muller(problem, starting_points=None):

    if starting_points is None:

        a = DATA[problem]["a"]
        b = DATA[problem]["b"]

        starting_points = (
            a,
            (a + b) / 2,
            b
        )

    x0, x1, x2 = [
        complex(x) for x in starting_points
    ]

    steps = []

    for i in range(1, MAX_ITER + 1):

        h1 = x1 - x0
        h2 = x2 - x1

        if h1 == 0 or h2 == 0 or h1 + h2 == 0:
            return create_result(
                problem, x2, i - 1, steps, "failed"
            )

        f0 = f(problem, x0)
        f1 = f(problem, x1)
        f2 = f(problem, x2)

        delta1 = (f1 - f0) / h1
        delta2 = (f2 - f1) / h2

        d = (delta2 - delta1) / (h1 + h2)

        B = delta2 + h2 * d

        discriminant = cmath.sqrt(
            B**2 - 4 * f2 * d
        )

        denominator1 = B + discriminant
        denominator2 = B - discriminant

        if abs(denominator1) >= abs(denominator2):
            denominator = denominator1
        else:
            denominator = denominator2

        if abs(denominator) == 0:
            return create_result(
                problem, x2, i - 1, steps, "failed"
            )

        dx = -2 * f2 / denominator

        x3 = x2 + dx

        if not is_valid(x3):
            return create_result(
                problem, x3, i, steps, "diverged"
            )

        step = abs(x3 - x2)

        steps.append((i, step))

        if f(problem, x3) == 0 or step < TOL:
            return create_result(
                problem, x3, i, steps, "converged"
            )

        x0 = x1
        x1 = x2
        x2 = x3

    return create_result(
        problem, x3, MAX_ITER, steps, "max_iter"
    )