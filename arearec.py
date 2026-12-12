def area_rectangulo(base, altura):
    area = base * altura
    return area


if __name__ == "__main__":
    base = 5
    altura = 10

    area = area_rectangulo(base, altura)

    print("El área del rectangulo es:", area)