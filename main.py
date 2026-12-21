import csv
import os
import matplotlib.pyplot as plt

from common import DATA

from participant1 import (
    bisection,
    fixed_point,
    newton
)

from participant2 import (
    false_position,
    secant,
    muller
)


def format_number(value):

    if value is None:
        return "-"

    if isinstance(value, complex):

        if abs(value.imag) < 1e-14:
            return f"{value.real:.15g}"

        return f"{value.real:.15g}{value.imag:+.15g}j"

    return f"{value:.15g}"


def run_all():

    methods = {
        "Bisection": bisection,
        "False Position": false_position,
        "Fixed Point": fixed_point,
        "Secant": secant,
        "Newton": newton,
        "Muller": muller
    }

    results = []

    for problem in DATA:

        print("\nRunning", problem)

        for method_name, method in methods.items():

            result = method(problem)

            results.append({
                "problem": problem,
                "method": method_name,
                **result
            })

            print(
                method_name,
                "|",
                "Root:", format_number(result["root"]),
                "| Iterations:", result["iterations"],
                "| Status:", result["status"]
            )

    extra_result = muller(
        "P1",
        starting_points=(2, 3, 4)
    )

    results.append({
        "problem": "P1",
        "method": "Muller Extra",
        **extra_result
    })

    print("\nAdditional Muller P1:")
    print("Root:", format_number(extra_result["root"]))
    print("Iterations:", extra_result["iterations"])
    print("Residual:", format_number(extra_result["residual"]))
    print("Status:", extra_result["status"])

    return results


def save_csv(results):

    with open(
        "results.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "problem",
            "method",
            "final_approximation",
            "iterations",
            "final_step",
            "residual",
            "status"
        ])

        for result in results:

            writer.writerow([
                result["problem"],
                result["method"],
                format_number(result["root"]),
                result["iterations"],
                format_number(result["final_step"]),
                format_number(result["residual"]),
                result["status"]
            ])

    print("\nresults.csv created successfully.")


def create_plots(results):

    os.makedirs("plots", exist_ok=True)

    for problem in DATA:

        plt.figure(figsize=(10, 6))

        for result in results:

            if result["problem"] != problem:
                continue

            if result["method"] == "Muller Extra":
                continue

            steps = result["steps"]

            if not steps:
                continue

            iterations = [
                point[0] for point in steps
            ]

            step_sizes = [
                point[1] for point in steps
            ]

            valid_points = [
                (iteration, step)
                for iteration, step in zip(
                    iterations, step_sizes
                )
                if step > 0
            ]

            if not valid_points:
                continue

            x_values, y_values = zip(*valid_points)

            plt.semilogy(
                x_values,
                y_values,
                marker="o",
                markersize=3,
                label=result["method"]
            )

        plt.xlabel("Iteration")
        plt.ylabel("Step Size")
        plt.title(
            f"{problem}: Step Size vs Iteration"
        )

        plt.grid(True, which="both")
        plt.legend()
        plt.tight_layout()

        plt.savefig(f"plots/{problem}.png")
        plt.close()

    print("Four plots created successfully.")


def print_summary(results):

    print("\n========== FINAL RESULTS ==========")

    for result in results:

        print("\nProblem:", result["problem"])
        print("Method:", result["method"])
        print("Approximation:", format_number(result["root"]))
        print("Iterations:", result["iterations"])
        print("Final step:", format_number(result["final_step"]))
        print("Residual:", format_number(result["residual"]))
        print("Status:", result["status"])

    print("\n===================================")


if __name__ == "__main__":

    results = run_all()

    save_csv(results)

    create_plots(results)

    print_summary(results)

    print("\nAll experiments completed!")