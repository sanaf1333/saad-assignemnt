import pytest

from errors import ValidationError
from models import ProcessInput
from validation import validate_process_rows, validate_time_quantum


def test_validate_process_rows_rejects_invalid_values() -> None:
    with pytest.raises(ValidationError):
        validate_process_rows([ProcessInput("", 0, 2, 1, 0)])

    with pytest.raises(ValidationError):
        validate_process_rows([ProcessInput("P1", -1, 2, 1, 0)])

    with pytest.raises(ValidationError):
        validate_process_rows([ProcessInput("P1", 0, 0, 1, 0)])


def test_validate_time_quantum_rejects_non_positive_values() -> None:
    with pytest.raises(ValidationError):
        validate_time_quantum("0")
