# Вывод проверок до и после исправлений

Исходный архив проверен до правок. Из длинного вывода Black приведена сводка, а из Bandit приведены идентификаторы, места и сообщения. Пути указаны относительно корня проекта.

## Black до исправлений

Код возврата 123.

```text
would reformat src/ru/hse/IAccountDataSource.py
would reformat src/ru/hse/OperationException.py
would reformat src/ru/hse/IAuthorizationSource.py
would reformat src/ru/hse/Account.py
would reformat src/ru/hse/OperationResponse.py
would reformat tests/ru/hse/client/TestServerClientSystem.py
would reformat src/ru/hse/client/Client.py
would reformat src/ru/hse/client/ApiClient.py
error: cannot format src/ru/hse/client/AccountManager.py: cannot use --safe with this file; failed to parse source file AST: unindent does not match any outer indentation level (<unknown>, line 117)
would reformat tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
would reformat tests/ru/hse/client/TestServerlessAccountModuleData.py
would reformat tests/ru/hse/client/TestServerlessAccountManagerAuth.py
would reformat tests/ru/hse/client/TestServerlessClientIntegrationData.py
12 files would be reformatted, 3 files would be left unchanged, 1 file would fail to reformat.
```

## Flake8 до исправлений

Код возврата 1. Конфигурация Flake8 отсутствовала.

```text
src/ru/hse/Account.py:1:1: F401 'string' imported but unused
src/ru/hse/Account.py:15:13: F821 undefined name 'random'
src/ru/hse/Account.py:31:80: E501 line too long (81 > 79 characters)
src/ru/hse/Account.py:40:80: E501 line too long (83 > 79 characters)
src/ru/hse/Account.py:45:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:47:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:55:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:65:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:67:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:86:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:88:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:91:37: W292 no newline at end of file
src/ru/hse/IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src/ru/hse/IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file
src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file
src/ru/hse/OperationException.py:9:34: W292 no newline at end of file
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused
src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src/ru/hse/OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
src/ru/hse/OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src/ru/hse/OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src/ru/hse/OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src/ru/hse/OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src/ru/hse/OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src/ru/hse/OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src/ru/hse/OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src/ru/hse/OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src/ru/hse/OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file
src/ru/hse/client/AccountManager.py:117:75: E999 IndentationError: unindent does not match any outer indentation level
src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src/ru/hse/client/ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'
src/ru/hse/client/ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2)
src/ru/hse/client/ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src/ru/hse/client/ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace
src/ru/hse/client/ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file
src/ru/hse/client/Client.py:11:80: E501 line too long (83 > 79 characters)
src/ru/hse/client/Client.py:103:28: W292 no newline at end of file
```

## Когнитивная сложность до исправлений

Код возврата 1. Порог 7.

```text
src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
```

## Pyrefly до исправлений

Код возврата 1. Здесь указаны сообщения и позиции всех диагностик.

```text
src/ru/hse/Account.py:15:13 ERROR Could not find name `random` [unknown-name]
src/ru/hse/Account.py:17:13 ERROR Cannot set item in `list[None]` [unsupported-operation]
src/ru/hse/OperationResponse.py:103:20 ERROR Expected a callable, got `str` [not-callable]
src/ru/hse/OperationResponse.py:114:9 ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
src/ru/hse/client/AccountManager.py:42:13 ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
src/ru/hse/client/AccountManager.py:48:17 ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
src/ru/hse/client/AccountManager.py:52:24 ERROR Object of class `AccountManager` has no attribute `call_register` [missing-attribute]
src/ru/hse/client/AccountManager.py:63:25 ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
src/ru/hse/client/AccountManager.py:65:25 ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
src/ru/hse/client/AccountManager.py:65:106 ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
src/ru/hse/client/AccountManager.py:70:13 ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
src/ru/hse/client/AccountManager.py:76:17 ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
src/ru/hse/client/AccountManager.py:80:24 ERROR Object of class `AccountManager` has no attribute `call_login` [missing-attribute]
src/ru/hse/client/AccountManager.py:92:25 ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
src/ru/hse/client/AccountManager.py:94:25 ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
src/ru/hse/client/AccountManager.py:94:106 ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
src/ru/hse/client/AccountManager.py:97:55 ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
src/ru/hse/client/AccountManager.py:117:1 ERROR Parse error: unindent does not match any outer indentation level [parse-error]
src/ru/hse/client/AccountManager.py:117:56 ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
src/ru/hse/client/AccountManager.py:138:1 ERROR Parse error: unindent does not match any outer indentation level [parse-error]
src/ru/hse/client/AccountManager.py:138:48 ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
src/ru/hse/client/AccountManager.py:153:5 ERROR Parse error: unindent does not match any outer indentation level [parse-error]
src/ru/hse/client/AccountManager.py:153:43 ERROR Function declared to return `bool`, but one or more paths are missing an explicit `return` [bad-return]
src/ru/hse/client/AccountManager.py:174:63 ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
src/ru/hse/client/AccountManager.py:174:64 ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
src/ru/hse/client/AccountManager.py:174:107 ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
src/ru/hse/client/AccountManager.py:177:1 ERROR Parse error: unindent does not match any outer indentation level [parse-error]
src/ru/hse/client/AccountManager.py:181:5 ERROR Parse error: unindent does not match any outer indentation level [parse-error]
src/ru/hse/client/AccountManager.py:184:1 ERROR Parse error: Expected dedent, found end of file [parse-error]
src/ru/hse/client/ApiClient.py:5:8 WARN Cannot find type stubs for module `requests` [untyped-import]
src/ru/hse/client/ApiClient.py:31:16 ERROR Could not find name `timeout` [unknown-name]
src/ru/hse/client/ApiClient.py:33:28 ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
src/ru/hse/client/ApiClient.py:41:9 ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
src/ru/hse/client/Client.py:20:20 ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
src/ru/hse/client/Client.py:23:19 ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
src/ru/hse/client/Client.py:37:20 ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
src/ru/hse/client/Client.py:40:19 ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
src/ru/hse/client/Client.py:55:20 ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
src/ru/hse/client/Client.py:56:18 ERROR Object of class `AccountManager` has no attribute `logout` [missing-attribute]
src/ru/hse/client/Client.py:58:19 ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
 INFO 39 errors (1 warning)
```

## Vulture src до исправлений

Код возврата 3. Синтаксическая ошибка мешала анализу части связей между файлами.

```text
src/ru/hse/client/AccountManager.py:117: unindent does not match any outer indentation level at "def call_login(self, login: str, password: str) -> OperationResponse:"
src/ru/hse/Account.py:2: unused import 'Optional' (90% confidence)
src/ru/hse/Account.py:8: unused class 'Account' (60% confidence)
src/ru/hse/Account.py:19: unused method 'get_login' (60% confidence)
src/ru/hse/Account.py:22: unused method 'get_active_session' (60% confidence)
src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
src/ru/hse/Account.py:90: unused method 'init_data_storage' (60% confidence)
src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Optional' (90% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
```

## Bandit src до исправлений

Код возврата 1. Срабатывания по правилам: B113 × 6, B311 × 1, B403 × 1, B404 × 1, B501 × 1, B602 × 2.

```text
src/ru/hse/Account.py:15 B311 LOW Standard pseudo-random generators are not suitable for security/cryptographic purposes.
src/ru/hse/OperationResponse.py:2 B403 LOW Consider possible security implications associated with pickle module.
src/ru/hse/client/ApiClient.py:4 B404 LOW Consider possible security implications associated with the subprocess module.
src/ru/hse/client/ApiClient.py:25 B113 MEDIUM Call to requests without timeout
src/ru/hse/client/ApiClient.py:53 B501 HIGH Call to requests with verify=False disabling SSL certificate checks, security issue.
src/ru/hse/client/ApiClient.py:49 B113 MEDIUM Call to requests without timeout
src/ru/hse/client/ApiClient.py:69 B113 MEDIUM Call to requests without timeout
src/ru/hse/client/ApiClient.py:81 B113 MEDIUM Call to requests without timeout
src/ru/hse/client/ApiClient.py:94 B602 HIGH subprocess call with shell=True identified, security issue.
src/ru/hse/client/ApiClient.py:97 B602 HIGH subprocess call with shell=True identified, security issue.
src/ru/hse/client/ApiClient.py:105 B113 MEDIUM Call to requests without timeout
src/ru/hse/client/ApiClient.py:125 B113 MEDIUM Call to requests without timeout
src/ru/hse/client/AccountManager.py: syntax error while parsing AST from file
```

## Bandit tests до исправлений

Код возврата 1. Срабатывания по правилам: B101 × 142, B105 × 33, B110 × 2, B311 × 2, B404 × 1, B603 × 1, B607 × 1.

```text
tests/ru/hse/client/TestServerClientSystem.py:5 B404 LOW Consider possible security implications associated with the subprocess module.
tests/ru/hse/client/TestServerClientSystem.py:35 B607 LOW Starting a process with a partial executable path
tests/ru/hse/client/TestServerClientSystem.py:35 B603 LOW subprocess call - check for execution of untrusted input.
tests/ru/hse/client/TestServerClientSystem.py:53 B110 LOW Try, Except, Pass detected.
tests/ru/hse/client/TestServerClientSystem.py:65 B110 LOW Try, Except, Pass detected.
tests/ru/hse/client/TestServerClientSystem.py:73 B311 LOW Standard pseudo-random generators are not suitable for security/cryptographic purposes.
tests/ru/hse/client/TestServerClientSystem.py:87 B311 LOW Standard pseudo-random generators are not suitable for security/cryptographic purposes.
```

## pytest до исправлений

Код возврата 2. Сбор тестов остановился с ошибкой.

```text
=========================== short test summary info ============================
ERROR tests/ru/hse/client/TestServerClientSystem.py
ERROR tests/ru/hse/client/TestServerlessAccountManagerAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationData.py
!!!!!!!!!!!!!!!!!!! Interrupted: 4 errors during collection !!!!!!!!!!!!!!!!!!!!
4 errors in 0.17s
```

## Vulture tests до исправлений

Код возврата 3. Строки с настройкой моков сведены в отчёте по категориям.

```text
tests/ru/hse/client/TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
```

## Vulture tests после исправлений

Код возврата 3. Все оставшиеся строки относятся к настройкам моков.

```text
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:23: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:46: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:90: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:124: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:165: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:168: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:194: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:197: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:233: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:236: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:418: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:421: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:42: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:87: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:139: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:175: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:176: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:267: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:310: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:24: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:55: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:80: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:83: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:86: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:110: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:141: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:200: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:203: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:231: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:234: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:262: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:265: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:24: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:54: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:57: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:99: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:102: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:138: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:141: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:165: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:168: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:171: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:197: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:200: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:203: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:238: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:241: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:244: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:247: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:250: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:290: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:328: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:332: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:333: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:336: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:367: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:370: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:403: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:436: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:439: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:442: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:445: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:474: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:510: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:513: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:516: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:519: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:522: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:561: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:564: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:602: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:606: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:609: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:610: unused attribute 'return_value' (60% confidence)
```

## Bandit tests после исправлений

Код возврата 1. Все замечания имеют уровень Low. Ошибок разбора файлов нет.

```text
B101: 152
B105: 33
B404: 1
B603: 1
B607: 1
```

## Основная цепочка после исправлений

Сводку и полный консольный вывод каждого шага публикует GitHub Actions. При локальном запуске они попадают в `static-analysis-report.md`.
