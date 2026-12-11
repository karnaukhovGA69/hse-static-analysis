import base64

from javaobj import JavaClass, JavaObject, dumps, loads


class _BoxedValue(JavaObject):
    value: bool | int | float


class OperationResponse:
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    NOT_LOGGED_RESPONSE: "OperationResponse"
    INCORRECT_SESSION_RESPONSE: "OperationResponse"
    CONNECTION_ERROR_RESPONSE: "OperationResponse"

    def __init__(self, code: int, body: object = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        if self.body is None:
            return str(self.code)
        if isinstance(self.body, OperationResponse):
            return f"{self.code}|3|{self.body.to_result_string()}"
        if isinstance(self.body, str):
            return f"{self.code}|1|{self.body}"
        return f"{self.code}|2|{self._response_to_string(self.body)}"

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        code_text, separator, remainder = string.partition("|")
        try:
            code = int(code_text)
            if separator:
                return cls._parse_body(code, remainder)
            if code >= 0:
                return cls(code)
        except (ValueError, RuntimeError):
            pass
        return cls(cls.UNDEFINED_ERROR, remainder if separator else string)

    @classmethod
    def _parse_body(cls, code: int, remainder: str) -> "OperationResponse":
        mode, separator, body = remainder.partition("|")
        if not separator:
            raise ValueError("Missing response body separator")
        if mode == "1":
            return cls(code, body)
        if mode == "2":
            return cls(code, cls._response_from_string(body))
        if mode == "3":
            return cls(code, cls.from_string(body))
        raise ValueError("Unknown response body mode")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        if self.body is not None:
            return f"{message}[{self.body}]"
        return message

    @staticmethod
    def _response_to_string(value: object) -> str:
        # Match the boxed primitive classes used in Java object streams.
        number = JavaClass()
        number.name = "java.lang.Number"
        number.serialVersionUID = -8742448824652078965
        number.flags = 2

        descriptor = JavaClass()
        descriptor.flags = 2
        descriptor.fields_names = ["value"]
        if isinstance(value, bool):
            descriptor.name = "java.lang.Boolean"
            descriptor.serialVersionUID = -3665804199014368530
            descriptor.fields_types = ["Z"]
        elif isinstance(value, int) and -(2**63) <= value < 2**63:
            descriptor.name = "java.lang.Long"
            descriptor.serialVersionUID = 4290774380558885855
            descriptor.fields_types = ["J"]
            descriptor.superclass = number
        elif isinstance(value, float):
            descriptor.name = "java.lang.Double"
            descriptor.serialVersionUID = -9172774392245257468
            descriptor.fields_types = ["D"]
            descriptor.superclass = number
        else:
            raise RuntimeError("Serialization error: unsupported response body")

        boxed = _BoxedValue()
        boxed.classdesc = descriptor
        boxed.value = value
        return base64.b64encode(dumps(boxed)).decode("ascii")

    @staticmethod
    def _response_from_string(string: str) -> bool | int | float:
        try:
            value = loads(base64.b64decode(string, validate=True)).value
        except Exception as error:
            raise RuntimeError(f"Deserialization error: {error}") from error
        if isinstance(value, (bool, int, float)):
            return value
        raise RuntimeError("Deserialization error: unsupported response body")


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
