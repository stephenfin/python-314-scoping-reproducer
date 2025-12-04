import unittest
from unittest import mock


class TestFoo(unittest.TestCase):
    def test_foo(self):
        with mock.patch('foo.Foo', autospec=True):
            ...
