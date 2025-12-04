# Reproducer for Python 3.14 scoping change

```shell
> virtualenv .venv-py314 --python=python3.14
> source .venv-py313/bin/activate
> python -m unittest test_foo
```

This now fails. It works with prior versions of Python (3.13 and earlier).

Swapping the order of the methods in `foo.py` causes the test to fail on all tested versions of Python.
