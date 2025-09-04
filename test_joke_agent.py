import pytest
from joke_agent import get_joke
def test_get_joke_success():
    joke = get_joke()
    assert isinstance(joke, str)
    assert len(joke) > 0

