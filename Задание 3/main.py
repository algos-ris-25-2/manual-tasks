from fractions import Fraction


def make_determinant_example(root1: int, root2: int):
    """Поле coefficients содержит (A1, A2), а при кратном корне - (A, B)."""
    if root1 == 0 or root2 == 0:
        raise ValueError("Корни должны быть ненулевыми.")

    a = root1 + root2
    b, c = root1, root2

    delta1 = a
    delta2 = a**2 - b * c
    if root1 == root2:
        sum_coef = Fraction(delta1, root1)
        coef1 = Fraction(delta2, root1**2) - sum_coef
        coef2 = sum_coef - coef1
    else:
        # Исключаем по одному коэффициенту из уравнений
        # для Определитель1 и Определитель2.
        root_diff = root1 - root2
        coef1 = Fraction(delta2 - root2 * delta1, root1 * root_diff)
        coef2 = Fraction(root1 * delta1 - delta2, root2 * root_diff)

    return {
        "a": a,
        "b": b,
        "c": c,
        "roots": (root1, root2),
        "coefficients": (coef1, coef2),
    }


def generate_task(low: int, high: int) -> dict:
    if type(low) is not int or type(high) is not int:
        raise ValueError("Границы диапазона должны быть целыми числами.")
    if low > high:
        raise ValueError("Нижняя граница должна быть не больше верхней.")

    roots = []
    for root in range(low, high + 1):
        if root == 0:
            continue
        roots.append(root)
        if len(roots) == 2:
            return make_determinant_example(roots[0], roots[1])

    if roots:
        return make_determinant_example(roots[0], roots[0])
    raise ValueError("В заданном диапазоне нет ненулевых корней.")


if __name__ == "__main__":
    try:
        low = int(input("Нижняя граница: "))
        high = int(input("Верхняя граница: "))
        task = generate_task(low, high)
    except ValueError as error:
        print(error)
    else:
        root1, root2 = task["roots"]
        coef1, coef2 = task["coefficients"]
        print(f"a = {task['a']}, b = {task['b']}, c = {task['c']}")
        print(f"Корни: {root1}, {root2}")
        if root1 == root2:
            print(f"A = {coef1}, B = {coef2}")
        else:
            print(f"A1 = {coef1}, A2 = {coef2}")
