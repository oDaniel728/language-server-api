import time
from CrossLangAPI.language import LanguageServer

math = LanguageServer("math")
# Cria um servidor

@math.method() # Adiciona um método
def sum(a: int, b: int) -> int: # deve ser tipado
    """Soma dois números""" # descrição do método
    return a + b

@math.method()
def sub(a: int, b: int) -> int:
    """Subtrai dois números"""
    return a - b

@math.var() # Adiciona uma variável global(constante)
def PI() -> float: # tipo da constante
    """Valor constante de PI""" # descrição da constante
    return 3.14

utils = LanguageServer("utils")

_x = [0]

@utils.method()
def add():
    """Soma 1 ao valor de x"""
    _x[0] += 1

@utils.var()
def x() -> int:
    """Valor de x"""
    return _x[0]

server = LanguageServer("main")

server.acoplate(utils, "utils") # Funde os servidores
server.acoplate(math, "math")

@server.method()
def echo(msg: str) -> None:
    """Imprime uma mensagem no console do servidor"""
    print(msg)

@server.method()
def unlisten() -> None:
    """Parar o servidor"""
    server.unlisten()
    
server.Export.md().write() # Exporta em forma de documentação para o markdown

server.listen() # Inicia o servidor
server.wait() # Espera o servidor parar