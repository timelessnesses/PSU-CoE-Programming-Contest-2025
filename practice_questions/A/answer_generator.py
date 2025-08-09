import random
import typing

if typing.TYPE_CHECKING:
    from ...types_ import QuestionResponse

def generate_answer(n: int = random.randint(1, 1000)) -> "QuestionResponse":
    return {
        "arguments": n,
        "expected": "\n".join([f"Sawasdee", "Lakon" for _ in range(n)]),
    }