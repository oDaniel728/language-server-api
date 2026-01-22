# Index

- <a href="#main">main</a>
  - <a href="#main-utils">main.utils</a>
  - <a href="#main-math">main.math</a>

---

<a id="main"></a>
# main

## Methods

| Name | Type | Description | Code |
| :--- | :--- | :---------- | :--- |
| `main.echo` | `(str) -> None` | Imprime uma mensagem no console do servidor | `echo = Method[[str], None].get("main.echo")` |
| `main.unlisten` | `() -> None` | Parar o servidor | `unlisten = Method[[], None].get("main.unlisten")` |

<a id="main-utils"></a>
## main.utils

### Methods

| Name | Type | Description | Code |
| :--- | :--- | :---------- | :--- |
| `main.utils.add` | `() -> None` | Soma 1 ao valor de x | `add = Method[[], None].get("main.utils.add")` |

### Globals

| Name | Type | Description | Code |
| :--- | :--- | :---------- | :--- |
| `main.utils.x` | `int` | Valor de x | `x = Global[int].get("main.utils.x")` |

<a id="main-math"></a>
## main.math

### Methods

| Name | Type | Description | Code |
| :--- | :--- | :---------- | :--- |
| `main.math.sum` | `(int, int) -> int` | Soma dois números | `sum = Method[[int, int], int].get("main.math.sum")` |
| `main.math.sub` | `(int, int) -> int` | Subtrai dois números | `sub = Method[[int, int], int].get("main.math.sub")` |

### Globals

| Name | Type | Description | Code |
| :--- | :--- | :---------- | :--- |
| `main.math.PI` | `float` | Valor constante de PI | `PI = Global[float].get("main.math.PI")` |
