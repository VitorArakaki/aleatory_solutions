import json

# Nome do arquivo JSON
json_file = "teste.json"

# Nome da tabela no MySQL
table_name = "tabela_teste_1"

# Abrir e carregar o arquivo JSON
with open(json_file, "r", encoding="utf-8") as file:
    data = json.load(file)

# Gerar comandos INSERT INTO
insert_commands = []
for item in data:
    # Verificar e ajustar o valor de item2
    if len(item["item2"]) > 50:
        excess = item["item2"]
        item["item2"] = item["item2"][:47] + "..."  # Truncar para 47 caracteres e adicionar "..."
        item["item3"] += " . . . " + excess  # Concatenar o excesso em item3

    # Gerar o comando INSERT
    columns = ", ".join(item.keys())  # Colunas da tabela
    values = ", ".join(f"'{value}'" if isinstance(value, str) else str(value) for value in item.values())  # Valores
    insert_command = f"INSERT INTO {table_name} ({columns}) VALUES ({values});"
    insert_commands.append(insert_command)

# Exibir os comandos gerados
for command in insert_commands:
    with open("code.sql", "a", encoding="utf-8") as file:  # Modo "a" para adicionar ao arquivo
        file.write(command + "\n\n")