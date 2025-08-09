import typing

PossibleAnswerTypes = str | int | float

class QuestionResponse(typing.TypedDict):
    arguments: PossibleAnswerTypes
    expected: PossibleAnswerTypes | typing.Sequence[PossibleAnswerTypes]