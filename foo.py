from collections.abc import Generator

class Foo:

    def bar(self) -> list[str]:
        return ['a', 'b']

    @classmethod
    def list(cls) -> Generator[str, None, None]:
        for x in ('a',):
            yield x

