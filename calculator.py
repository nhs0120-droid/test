def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "0으로 나눌 수 없습니다."
    return a / b


if __name__ == "__main__":
    a = float(input("첫 번째 숫자: "))
    op = input("연산자 (+, -, *, /): ")
    b = float(input("두 번째 숫자: "))

    if op == "+":
        print("결과:", add(a, b))
    elif op == "-":
        print("결과:", subtract(a, b))
    elif op == "*":
        print("결과:", multiply(a, b))
    elif op == "/":
        print("결과:", divide(a, b))
    else:
        print("지원하지 않는 연산자입니다.")
