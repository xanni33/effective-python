import argparse

def f(x, expression):
    return eval(expression, {"__builtins__": {}}, {"x": x})

def derivative(x, expression, h):
    return (f(x + h, expression) - f(x - h, expression)) / (2 * h)

def newton(expression, x0, h, steps, eps):
    x = x0

    for i in range(steps):
        fx = f(x, expression)
        dfx = derivative(x, expression, h)

        if abs(dfx) < 1e-12:
            print("Pochodna bliska zeru, nie można wykonać kolejnego kroku.")
            return None

        x_next = x - fx / dfx

        if abs(x_next - x) < eps or abs(f(x_next, expression)) < eps:
            return x_next

        x = x_next

    print("Nie udało się osiągnąć zadanej dokładności.")
    return None


def main():
    parser = argparse.ArgumentParser(
        description="Znajdowanie miejsca zerowego metodą Newtona",
        add_help=False
    )

    parser.add_argument("expression", help="Wzór funkcji, np. x**2 - 4")
    parser.add_argument("-x", "--start", type=float, default=1.0,
                        help="Punkt startowy (domyślnie: 1)")
    parser.add_argument("-h", "--step", type=float, default=0.00001,
                        help="Krok używany do obliczania pochodnej")
    parser.add_argument("-n", "--steps", type=int, default=100,
                        help="Maksymalna liczba iteracji")
    parser.add_argument("-e", "--epsilon", type=float, default=0.000001,
                        help="Wymagana dokładność")
    parser.add_argument("--help", action="help",
                        help="Wyświetla tę pomoc")

    args = parser.parse_args()

    if args.step <= 0:
        parser.error("Krok pochodnej musi być większy od zera.")

    if args.steps <= 0:
        parser.error("Liczba iteracji musi być większa od zera.")

    if args.epsilon <= 0:
        parser.error("Dokładność musi być większa od zera.")

    result = newton(
        args.expression,
        args.start,
        args.step,
        args.steps,
        args.epsilon
    )

    if result is not None:
        print("Znalezione miejsce zerowe:", result)


if __name__ == "__main__":
    main()