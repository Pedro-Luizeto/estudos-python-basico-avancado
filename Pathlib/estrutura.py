from pathlib import Path

# Criando as pastas
criar_dados = Path("dados/entrada/saida")
criar_dados.mkdir(exist_ok=True, parents=True)

criar_relatorios = Path("Relatorios")
criar_relatorios.mkdir(exist_ok=True, parents=True)

# Criando 3 arquivos vazios dentro de entrada/
arquivo1 = Path("dados/entrada/arquivo1.txt")
arquivo2 = Path("dados/entrada/arquivo2.txt")
arquivo3 = Path("dados/entrada/arquivo3.txt")

arquivo1.touch(exist_ok=True)
arquivo2.touch(exist_ok=True)
arquivo3.touch(exist_ok=True)

# Listando os arquivos TXT de entrada/
listagem = list(Path("dados/entrada").glob("*.txt"))

print(listagem)