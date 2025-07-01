import os
import random

clientes = {
    '12345678901': ['Maria da Silva', '10/05/1985', '11987654321', 'Touro'],
    '98765432109': ['João da Silva', '20/07/1990', '11987654322', 'Câncer'],
    '12345678902': ['Ana da Silva', '30/09/1995', '11987654323', 'Virgem'],
    '98765432108':
    ['Pedro da Silva', '15/11/2000', '11987654324', 'Escorpião'],
    '12345678903':
    ['Lúcia da Silva', '25/01/2005', '11987654325', 'Capricórnio'],
}

servicos = {}

agendamentos = {}

disc_mensagem_signo = {
    "Áries": "🔥 Dia de agir com coragem! Ótimo momento para novos projetos.",
    "Touro": "🐂 Aproveite os momentos de relaxamento e conforto.",
    "Gêmeos": "🌱 Momento de expansão e novas ideias.",
    "Câncer": "💙 Foco na intuição e nas emoções. Seja gentil consigo mesmo.",
    "Leão": "🦁 Brilhe! O sucesso está ao seu alcance - mostre seu talento.",
    "Virgem":
    "🌿 Foque na segurança e no que realmente importa. Plante boas sementes.",
    "Libra": "⚖️ Equilíbrio é a chave. Evite extremos e encontre harmonia.",
    "Escorpião": "🦂 Transforme algo em sua vida. Hora de renovação profunda.",
    "Sagitário": "🏹 Aventure-se! Novas experiências trarão crescimento.",
    "Capricórnio":
    "⛰ Persistência trará recompensas. Continue seu caminho com paciência.",
    "Aquário":
    "💡 Ideias brilhantes surgirão. Compartilhe suas visões inovadoras.",
    "Peixes": "🌊 Sensibilidade em foco. Aproveite sua criatividade e intuição."
}

cartas_tarot = [
    ("O Louco", "Início de uma nova jornada."),
    ("O Mago", "Preparação e planejamento."),
    ("A Sacerdotisa", "Intuição e sabedoria."),
    ("A Imperatriz", "Abundância e fertilidade."),
    ("O Imperador", "Autoridade e estabilidade."),
    ("O Papa", "Conhecimento e tradição."),
    ("Os Enamorados", "Amor e união."),
    ("O Carro", "Movimento e ação."),
    ("A Justiça", "Equilíbrio e harmonia."),
    ("O Eremita", "Introspecção e reflexão."),
    ("A Roda da Fortuna", "Mudanças e ciclos."),
    ("A Força", "Coragem e determinação."),
    ("O Enforcado", "Sacrifício e renovação."),
    ("O Mundo", "Conclusão e realização."),
    ("O Sol", "Alegria e sucesso."),
    ("A Lua", "Intuição e mistério."),
    ("O Estrela", "Esperança e otimismo.")
]

respostas_sim_nao = [
    "Os sinais dizem que SIM! Confie no seu caminho.",
    "A resposta é NÃO no momento, mas novas oportunidades virão.",
    "Talvez... O universo ainda está alinhando as energias.",
    "Com certeza! As estrelas estão a seu favor.",
    "Melhor esperar. O momento não é propício.",
    "Sinais apontam que SIM, mas seja paciente.",
    "Não conte com isso. Aguarde novas oportunidades.",
]

# Funções


def menu_principal():
  os.system('clear')
  print('''
  #######################################################
  ##          SIG-ANINHA - Cigana Virtual              ##
  #######################################################
  ##                                                   ##
  ##        MÓDULO 1 - Consulta Online                 ##
  ##        MÓDULO 2 - Gerenciar Clientes              ##
  ##        MÓDULO 3 - Gerenciar Serviços              ##
  ##        MÓDULO 4 - Agendamentos                    ##
  ##        MÓDULO 5 - Relatórios                      ##
  ##                                                   ##
  ##  0 - Sair do Sistema                              ##
  ##                                                   ##
  #######################################################
  ''')
  op_principal = input('#### Digite a opção: ')
  return op_principal


def menu_consulta():
  os.system('clear')
  print('''
  ############################################
  ##           CONSULTAS ONLINE             ##
  ############################################
  ##  1 - Mensagem do seu Signo             ##
  ##  2 - Tiragem de Cartas                 ##
  ##  3 - Pergunta Sim/Não                  ##
  ##                                        ##
  ##  0 - Voltar                            ##
  ############################################
  ''')
  op_consulta = input("#### Opção: ")
  return op_consulta


def menu_cliente():
  os.system('clear')
  print('''
  ##############################################
  ##                CLIENTES                  ##
  ##############################################
  ##  1 - Cadastrar Novo Cliente              ##
  ##  2 - Visualizar Dados do Cliente         ##
  ##  3 - Alterar Dados do Cliente            ##
  ##  4 - Excluir Cliente                     ##
  ##                                          ##
  ##  0 - Voltar                              ##
  ##############################################
  ''')
  op_cliente = input("#### Opção: ")
  return op_cliente


def cadastrar_cliente():
  os.system('clear')
  print('''
  ##############################################
  ##         CADASTRO DE NOVO CLIENTE         ##
  ##############################################
  ''')
  cpf = input("#### CPF: ")
  nome = input("#### Nome completo: ")
  nasc = input("#### Data nasc. (DD/MM/AAAA): ")
  tel = input("#### Telefone: ")
  signo = input("#### Signo: ")
  clientes[cpf] = [nome, nasc, tel, signo]
  print(f"\nCliente {nome} cadastrado com sucesso!")
  input("Pressione ENTER para continuar...")


def exibir_clientes():
    os.system('clear')
    print('''
    ##############################################
    ##        VISUALIZAR DADOS DO CLIENTE       ##
    ##############################################
    ''')
    cpf = input("#### Informe o CPF: ")
    if cpf in clientes:
      print(f"#### Dados do cliente {cpf}:\n")
      print("Nome: ", clientes[cpf][0])
      print("Data nasc.: ", clientes[cpf][1])
      print("Telefone: ", clientes[cpf][2])
      print("Signo: ", clientes[cpf][3])
    else:
      print(f"#### Cliente {cpf} não encontrado.")
    input("\nPressione ENTER para continuar...")


def alterar_clientes():
    os.system('clear')
    print('''
    ##############################################
    ##        ALTERAR DADOS DO CLIENTE          ##
    ##############################################
    ''')
    cpf = input("#### Informe o CPF: ")
    if cpf in clientes:
      print("\n#### Digite os novos dados:")
      nome = input("#### Nome completo: ")
      nasc = input("#### Data nasc. (DD/MM/AAAA): ")
      tel = input("#### Telefone: ")
      signo = input("#### Signo: ")
      clientes[cpf] = [nome, nasc, tel, signo]
      print(f"\nCliente {nome} atualizado com sucesso!")
    else:
      print(f"#### Cliente {cpf} não encontrado.")
    input("Pressione ENTER para continuar...")


def excluir_clientes():
    os.system('clear')
    print('''
    ##############################################
    ##           EXCLUIR CLIENTE                ##
    ##############################################
    ''')
    cpf = input("#### Informe o CPF: ")
    if cpf in clientes:
      print(f"#### Dados do cliente {cpf}:\n")
      print("Nome: ", clientes[cpf][0])
      print("Data nasc.: ", clientes[cpf][1])
      print("Telefone: ", clientes[cpf][2])
      print("Signo: ", clientes[cpf][3])
      print("\n#### Deseja realmente excluir este cliente?")
      print("1 - Sim")
      print("2 - Não")
      op_excluir = input("#### Opção: ")
      if op_excluir == '1':
          print("\nCliente excluído com sucesso!")
          del clientes[cpf]
      else:
          print("\nExclusão cancelada.")
    else:
      print(f"#### Cliente {cpf} não encontrado.")
    input("Pressione ENTER para continuar...")


def menu_servico():
  os.system('clear')
  print('''
  #############################################
  ##               SERVIÇOS                  ##
  #############################################
  ##  1 - Cadastrar Novo Serviço             ##
  ##  2 - Visualizar Serviços Disponíveis    ##
  ##  3 - Alterar Dados de um Serviço        ##
  ##  4 - Excluir Serviço                    ##
  ##                                         ##
  ##  0 - Voltar                             ##
  #############################################
  ''')
  op_servico = input("#### Opção: ")
  return op_servico


def cadastrar_servico():
  os.system('clear')
  print('''
  ##############################################
  ##        CADASTRO DE NOVO SERVIÇO          ##
  ##############################################
  ''')
  id = input("#### ID: ")
  servico = input("#### Nome do serviço: ")
  valor = input("#### Valor: R$ ")
  duracao = input("#### Duração (min): ")
  servicos[id] = [servico, valor, duracao]
  print(f"\nServiço {servico} cadastrado!")
  input("Tecle <ENTER> para continuar...")


def exibir_servicos():
  os.system('clear')
  print('''
  ##############################################
  ##          SERVIÇOS DISPONÍVEIS            ##
  ##############################################
  ''')
  id = input("#### Informe o ID: ")
  if id in servicos:
    print(f"#### Dados do serviço {id}:\n")
    print("#### Nome: ", servicos[id][0])
    print("#### Valor: R$ ", servicos[id][1])
    print("#### Duração: ", servicos[id][2])
  else:
    print(f"#### Serviço {id} não encontrado.")
  input("\nTecle <ENTER> para continuar...")


def alterar_servicos():
  os.system('clear')
  print('''
  ##############################################
  ##       ALTERAR DADOS DE UM SERVIÇO        ##
  ##############################################
  ''')
  id = input("#### Informe o ID: ")
  if id in servicos:
    print("\n#### Digite os novos dados:")
    servico = input("#### Nome do serviço: ")
    valor = input("#### Valor: R$ ")
    duracao = input("#### Duração (min): ")
    servicos[id] = [servico, valor, duracao]
    print(f"\nServiço {servico} atualizado!")
  else:
    print(f"#### Serviço {id} não encontrado.")
  input("Tecle <ENTER> para continuar...")


def excluir_servicos():
  os.system('clear')
  print('''
  ##############################################
  ##           EXCLUIR SERVIÇO                ##
  ##############################################
  ''')
  id = input("#### Informe o ID: ")
  if id in servicos:
    print(f"\n#### Dados do serviço {id}:\n")
    print("Nome: ", servicos[id][0])
    print("Valor: R$ ", servicos[id][1])
    print("Duração: ", servicos[id][2])
    print("\n#### Deseja realmente excluir este serviço?")
    print("1 - Sim")
    print("2 - Não")
    op_excluir = input("#### Opção: ")
    if op_excluir == '1':
      print("\nServiço excluído com sucesso!")
      del servicos[id]
    else:
      print("\nExclusão cancelada.")
  else:
    input("Tecle <ENTER> para continuar...")


def menu_agenda():
  os.system('clear')
  print('''
  ############################################
  ##       AGENDAMENTOS DE CONSULTAS        ##
  ############################################
  ##  1 - Novo Agendamento                  ##
  ##  2 - Consultar Dados do Agendamento    ##
  ##  3 - Alterar Dados do Agendamento      ##
  ##  4 - Cancelar Agendamento              ##
  ##                                        ##
  ##  0 - Voltar                            ##
  ############################################
  ''')
  op_agenda = input("Opção: ")
  return op_agenda


#def cadastrar_agendamento():
  os.system('clear')
  print('''
  ############################################
  ##           NOVO AGENDAMENTO             ##
  ############################################
  ''')
  #codigo = input("Código único do agendamento: ")
  cpf_cliente = input("CPF do cliente: ")
  data = input("Data (DD/MM/AAAA): ")
  horario = input("Horário (HH:MM): ")
  print("\nServiços disponíveis:")
  for id_servico in servicos
    print("#### ID: ")
    print("#### Nome: ")
    print("#### Valor: R$ ")
    print("#### Duração: ")
  id_servico = input("Número do serviço desejado: ")
  print("\nConfirmar agendamento?: ")
  print("1 - Sim")
  print("2 - Não")
  op_confirmar = input("Opção: ")
  if op_confirmar == '1':
    print("\nAgendamento registrado com sucesso!")
  else:
    print("\nAgendamento cancelado.")
  input("\nPressione ENTER para continuar...")


def menu_relatorio():
  os.system('clear')
  print('''
  ###############################################
  ##                RELATÓRIOS                 ##
  ###############################################
  ##  1 - Lista Geral de Clientes              ##
  ##  2 - Lista Geral de Serviços              ##
  ##  3 - Histórico de agendamentos            ##
  ##                                           ##
  ##  0 - Voltar                               ##
  ###############################################
  ''')
  op_relatorio = input("#### Opção: ")
  return op_relatorio
  
# Programa Principal

op_principal = ''
while op_principal != '0':
  op_principal = menu_principal()

  if op_principal == '1':
    op_consulta = ''
    while op_consulta != '0':
      if op_consulta == '1':
        os.system('clear')
        print('''
        ##############################################
        ##          MENSAGEM DO SEU SIGNO           ##
        ##############################################
        ''')
        mensagem = ''
        print("#### Mensagem gerada:\n")
        input("Tecle <ENTER> para continuar...")

      elif op_consulta == '2':
        os.system('clear')
        print('''
        ###############################################
        ##             TIRO DE CARTAS                ##
        ###############################################
        ''')
        carta1, carta2, carta3 = random.sample(cartas_tarot, 3)

        print("\n✦ PASSADO:")
        print(f"{carta1[0]} - {carta1[1]}")

        print("\n✦ PRESENTE:")
        print(f"{carta2[0]} - {carta2[1]}")

        print("\n✦ FUTURO:")
        print(f"{carta3[0]} - {carta3[1]}")

        input("\nTecle <ENTER> para continuar...")

      elif op_consulta == '3':
        os.system('clear')
        print('''
        ##############################################
        ##            PERGUNTA SIM/NÃO              ##
        ##############################################
        ''')
        pergunta = input("#### Digite sua pergunta: ")
        resposta = random.choice(respostas_sim_nao)

        print(f"\n#### Pergunta: {pergunta}")
        print(f"#### Resposta: {resposta}\n")
        input("Tecle <ENTER> para continuar...")

  elif op_principal == '2':
    op_cliente = ''
    while op_cliente != '0':
      op_cliente = menu_cliente()

      if op_cliente == '1':
        cadastrar_cliente()

      elif op_cliente == '2':
        exibir_clientes()

      elif op_cliente == '3':
        alterar_clientes()

      elif op_cliente == '4':
        excluir_clientes()

  elif op_principal == '3':
    op_servico = ''
    while op_servico != '0':
      op_servico = menu_servico()
      
      if op_servico == '1':
        cadastrar_servico()
        
      elif op_servico == '2':
        exibir_servicos()
        
      elif op_servico == '3':
        alterar_servicos()
        
      elif op_servico == '4':
        excluir_servicos()

  elif op_principal == '4':
    op_agenda = ''
    while op_agenda != '0':
      op_agenda = menu_agenda()
      
      if op_agenda == '1':
        #cadastrar_agendamento()
        
      elif op_agenda == '2':
        os.system('clear')
        print('''
        ##############################################
        ##           CONSULTAR AGENDAMENTOS         ##
        ##############################################
        ''')
        codigo_agenda = input("Código único do agendamento: ")
        print("#### Data:")
        print("#### Nome do cliente: ")
        print("#### CPF do cliente: ")
        print("#### Horário: ")
        print("#### Serviço: ")
        input("\nPressione ENTER para continuar...")

      elif op_agenda == '3':
        os.system('clear')
        print('''
        ################################################
        ##        ALTERAR DADOS DO AGENDAMENTO        ##
        ################################################
        ''')
        codigo_agenda = input("Código único do agendamento: ")
        print(f"#### Dados do agendamento {codigo_agenda}:\n")
        print("Data:")
        print("Nome do cliente: ")
        print("CPF do cliente: ")
        print("Horário: ")
        print("Serviço: ")
        print("\n#### Digite os novos dados:")
        cpf_cliente = input("#### CPF do cliente: ")
        data = input("#### Data (DD/MM/AAAA): ")
        horario = input("#### Horário (HH:MM): ")
        print("\nServiços disponíveis:")
        print("#### ID: ")
        print("#### Nome: ")
        print("#### Valor: R$ ")
        print("#### Duração: ")
        id_servico = input("Número do serviço desejado: ")
        print("\nResumo do agendamento:")
        print(f"Código: {codigo_agenda}")
        print(f"CPF do Cliente: {cpf_cliente}")
        print(f"Data/Horário: {data} às {horario}")
        print(f"Serviço: {id_servico}")

        print("\nConfirmar agendamento?: ")
        print("1 - Sim")
        print("2 - Não")
        op_confirmar = input("Opção: ")
        if op_confirmar == '1':
          print("\nAgendamento registrado com sucesso!")
        else:
          print("\nAgendamento cancelado.")

        input("Pressione ENTER para continuar...")

      elif op_agenda == '4':
        os.system('clear')
        print('''
        #############################################
        ##           CANCELAR AGENDAMENTO          ##
        #############################################
        ''')
        codigo_agenda = input("Código único do agendamento: ")
        print(f"#### Dados do agendamento {codigo_agenda}:\n")
        print("Data:")
        print("Nome do cliente: ")
        print("CPF do cliente: ")
        print("Horário: ")
        print("Serviço: ")
        print("\n#### Deseja realmente cancelar este agendamento?")
        print("1 - Sim")
        print("2 - Não")
        op_cancelar = input("#### Opção: ")
        if op_cancelar == '1':
          print("\nAgendamento cancelado com sucesso!")
        else:
          print("\nCancelamento cancelado.")
        input("Pressione ENTER para continuar...")

  elif op_principal == '5':
    op_relatorio = ''
    while op_relatorio != '0':
      op_relatorio = menu_relatorio()
      
      if op_relatorio == '1':
        os.system('clear')
        print('''
    ###############################################
    ##           LISTA GERAL DE CLIENTES         ##
    ###############################################
    ''')
        print("#### Clientes cadastrados:\n")
        print("#### Nome: ")
        print("#### CPF: ")
        print("#### Data nasc.: ")
        print("#### Telefone: ")
        input("\nPressione ENTER para continuar...")

      elif op_relatorio == '2':
        os.system('clear')
        print('''
    ###############################################
    ##           LISTA GERAL DE SERVIÇOS         ##
    ###############################################
    ''')
        print("#### Serviços cadastrados:\n")
        print("#### ID: ")
        print("#### Nome: ")
        print("#### Valor: R$ ")
        print("#### Duração: ")
        input("\nPressione ENTER para continuar...")

      elif op_relatorio == '3':
        os.system('clear')
        print('''
      ##############################################
      ##       HISTÓRICO DE AGENDAMENTOS          ##
      ##############################################
      ''')
        print("#### Agendamentos realizados:\n")
        print("#### Código: ")
        print("#### Data: ")
        print("#### Nome do cliente: ")
        print("#### CPF do cliente: ")
        print("#### Horário: ")
        print("#### Serviço: ")
        input("\nPressione ENTER para continuar...")

print('''
##############################################
##  Obrigada por usar o SIG-Aninha!         ##
##  Que as estrelas guiem seu caminho!      ##
##############################################
''')
print("fim do programa")

