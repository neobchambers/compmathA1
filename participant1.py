from common import (
    DATA,
    TOL,
    MAX_ITER,
    f,
    df,
    g,
    is_valid,
    create_result
)


def bisection(problem):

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

        x = (a + b) / 2
        fx = f(problem, x)

        if not is_valid(x):
            return create_result(problem, x, i, steps, "diverged")

        if fx == 0:
            return create_result(problem, x, i, steps, "converged")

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


def fixed_point(problem):

    x = DATA[problem]["x0"]

    steps = []

    for i in range(1, MAX_ITER + 1):

        try:
            xn = g(problem, x)

        except (ValueError, OverflowError, ZeroDivisionError):
            return create_result(
                problem, x, i - 1, steps, "failed"
            )

        if not is_valid(xn):
            return create_result(
                problem, xn, i, steps, "diverged"
            )

        step = abs(xn - x)

        steps.append((i, step))

        if f(problem, xn) == 0 or step < TOL:
            return create_result(
                problem, xn, i, steps, "converged"
            )

        x = xn

    return create_result(
        problem, xn, MAX_ITER, steps, "max_iter"
    )


def newton(problem):

    x = DATA[problem]["x0"]

    steps = []

    for i in range(1, MAX_ITER + 1):

        derivative = df(problem, x)

        if derivative == 0:
            return create_result(
                problem, x, i - 1, steps, "failed"
            )

        try:
            xn = x - f(problem, x) / derivative

        except ZeroDivisionError:
            return create_result(
                problem, x, i - 1, steps, "failed"
            )

        if not is_valid(xn):
            return create_result(
                problem, xn, i, steps, "diverged"
            )

        step = abs(xn - x)

        steps.append((i, step))

        if f(problem, xn) == 0 or step < TOL:
            return create_result(
                problem, xn, i, steps, "converged"
            )

        x = xn

    return create_result(
        problem, xn, MAX_ITER, steps, "max_iter"
    )