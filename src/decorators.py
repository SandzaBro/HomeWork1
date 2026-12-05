import functools
from typing import Callable, Optional, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def log(filename: Optional[str] = None) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Декоратор для логирования начала, конца выполнения функции, её результатов и ошибок"""

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        """Декоратор, применяемый к конкретной функции"""

        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            """Обёртка вокруг исходной функции"""

            def write_log(message: str) -> None:
                """Функция, которая записывает сообщение в файл или выводит в консоль"""
                if filename:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(message + "\n")
                else:
                    print(message)

            try:
                result: R = func(*args, **kwargs)
            except Exception as e:
                error_message: str = f"{func.__name__} error: {type(e).__name__}. " f"Inputs: {args}, {kwargs}"
                write_log(error_message)
                raise
            else:
                write_log(f"{func.__name__} ok")
                return result

        return wrapper

    return decorator


@log(filename="mylog.txt")
def addition_function(x: int, y: int) -> int:
    """Функция сложения"""
    return x + y


@log()
def division_function(x: int, y: int) -> float:
    """Функция деления"""
    return x / y


if __name__ == "__main__":
    addition_function(1, 2)

    division_function(10, 2)

    try:
        division_function(10, 0)
    except ZeroDivisionError:
        pass
