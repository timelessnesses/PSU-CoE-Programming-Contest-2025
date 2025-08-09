import random
import string
import typing

if typing.TYPE_CHECKING:
    from ...types_ import QuestionResponse

def generate_answer() -> "QuestionResponse":
    generate_lines = random.randint(2, 5000)
    lines: list[str] = []
    for _ in range(generate_lines):
        characters = random.randint(1, 10000)
        lines.append("".join([random.choice(string.printable) for _ in range(characters)]))
    uppers = 0
    for line in lines: 
        for char in line:
            if char.isupper():
                uppers += 1
    lines.append("#") # stopper
    lalalal = "\n".join(lines)
    return {
        "arguments": lalalal,
        "expected": uppers,
    }        
        