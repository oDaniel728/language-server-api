from CrossLangAPI.client import Method, Global

echo = Method[[str], None].get("main.echo") # importa o método com tipagem

add = Method[[], None].get("main.utils.add")
x = Global[int].get("main.utils.x") # importa a "constante" global

echo("Hello, world!") # Servidor
for i in range(100):
    add() # Servidor
    print(x) # Cliente