import pytest

from ru.hse.OperationResponse import OperationResponse as Response


@pytest.mark.parametrize("value", [False, -(2**63), 2**63 - 1, 4.25, "with|pipe", None])
def test_response_wire_round_trip(value):
    result = Response.from_string(Response(Response.SUCCEED, value).to_result_string())
    assert result.code == Response.SUCCEED
    assert type(result.body) is type(value)
    assert result.body == value


def test_nested_response_and_string():
    response = Response(Response.INCORRECT_RESPONSE, Response(Response.NOT_LOGGED))
    result = Response.from_string(response.to_result_string())
    assert isinstance(result.body, Response)
    assert result.body.code == Response.NOT_LOGGED
    assert str(result) == "INCORRECT RESPONCE[NOT LOGGED]"


@pytest.mark.parametrize("malformed", ["0|1", "0|2|?", "0|4|value", "-1"])
def test_malformed_wire_response(malformed):
    assert Response.from_string(malformed).code == Response.UNDEFINED_ERROR
