import pytest
import sys

sys.path.append('../src')

from cli import main


def test_cli_runs_successfully():
    result = main()
    assert result == 0
    assert 'CLI running successfully' in str(result)