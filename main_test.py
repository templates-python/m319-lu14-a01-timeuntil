"""Unit tests for the program time until."""


def test_time_until_function_exists():
    """
    The function time_until exists.
    """
    from main import time_until  # pylint: disable=import-outside-toplevel
    assert callable(time_until), 'The function time_until is not implemented.'
