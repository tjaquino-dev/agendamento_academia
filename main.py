# Sistema de Agendamento para Academia CondoTraining
agendamentos = []

# Lista de horários disponíveis (24 horas)
horarios_disponiveis = [
    "01:00","02:00", "03:00","04:00","05:00","06:00","07:00","08:00","09:00","10:00",
    "11:00","12:00","13:00","14:00","15:00","16:00","17:00","18:00","19:00","20:00","21:00","22:00",
    "23:00","00:00"
]

# Função para exibir o menu principal
def mostrar_menu():
    print("\n=== Agenda da Academia CondoTraining ===")
    print("1 - Novo Agendamento")
    print("2 - Listar Agendamentos")
    print("3 - Sair")


# Função para listar os agendamentos realizados
def listar_agendamentos():
    if len(agendamentos) == 0:
        print("\nNenhum agendamento realizado.")
        return

    print("\n--- AGENDAMENTOS ---")
    for ag in agendamentos:
        print(f"{ag['data']} - {ag['horario']} | {ag['nome']} | Ap {ag['apartamento']} Bloco {ag['bloco']}")


# Função para contar quantos agendamentos existem para um determinado horário e data
def contar_agendamentos(data, horario):
    contador = 0
    for ag in agendamentos:
        if ag["data"] == data and ag["horario"] == horario:
            contador += 1
    return contador


# Função para mostrar os horários disponíveis para uma data específica
def mostrar_horarios_disponiveis(data):
    print("\nHorários disponíveis:")
    for horario in horarios_disponiveis:
        qtd = contar_agendamentos(data, horario)
        if qtd < 3:
            print(f"{horario} ({3 - qtd} vagas)")


# Função para criar um novo agendamento
def novo_agendamento():
    print("\n--- NOVO AGENDAMENTO ---")

    nome = input("Nome: ")
    cpf = input("CPF: ")
    apartamento = input("Apartamento: ")
    bloco = input("Bloco: ")
    data = input("Data (dd/mm/aaaa): ")

    # Validação dos campos obrigatórios
    if not nome or not cpf or not apartamento or not bloco or not data:
        print("❌ Todos os campos são obrigatórios.")
        return

# Mostrar os horários disponíveis para a data escolhida
    mostrar_horarios_disponiveis(data)
    horario = input("Escolha o horário: ")

    if contar_agendamentos(data, horario) >= 3:
        print("❌ Horário indisponível. Limite de usuários atingido.")
        return

    agendamento = {
        "nome": nome,
        "cpf": cpf,
        "apartamento": apartamento,
        "bloco": bloco,
        "data": data,
        "horario": horario
    }

# Adicionar o agendamento à lista
    agendamentos.append(agendamento)
    print("✅ Agendamento realizado com sucesso!")



# Função principal para executar o sistema
def main():
    opcao = -1

    while opcao != 0:
        mostrar_menu()
        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            novo_agendamento()
        elif opcao == 2:
            listar_agendamentos()
        elif opcao == 3:
            print("Saindo do sistema...")
        else:
            print("Opção inválida")


main()

