from validacao import valida_cpf, valida_hora, valida_telefone, valida_data, valida_nome, valida_id
import os
import random
import pickle


#############################  
#    PROJETO SIG-ANINHA     #
#############################


clientes = {}
try:
  arq_clientes = open("clientes.dat", "rb")
  clientes = pickle.load(arq_clientes)
except:
  arq_clientes = open("clientes.dat", "wb")
arq_clientes.close()


servicos = {}
try:
  arq_servicos = open("servicos.dat", "rb")
  servicos = pickle.load(arq_servicos)
except:
  arq_servicos = open("servicos.dat", "wb")
arq_servicos.close()


agendamentos = {}
try:
  arq_agendamentos = open("agendamentos.dat", "rb")
  agendamentos = pickle.load(arq_agendamentos)
except:
  arq_agendamentos = open("agendamentos.dat", "wb")
arq_agendamentos.close()


########################
#     DICIONÁRIOS      #
########################


disc_mensagem_signo = {
    "Áries": "🔥 Dia de agir com coragem! Ótimo momento para novos projetos.",
    "Touro": "🐂 Aproveite os momentos de relaxamento e conforto.",
    "Gêmeos": "🌱 Momento de expansão e novas ideias.",
    "Câncer": "💙 Foco na intuição e nas emoções. Seja gentil consigo mesmo.",
    "Leão": "🦁 Brilhe! O sucesso está ao seu alcance - mostre seu talento.",
    "Virgem": "🌿 Foque na segurança e no que realmente importa. Plante boas sementes.",
    "Libra": "⚖️ Equilíbrio é a chave. Evite extremos e encontre harmonia.",
    "Escorpião": "🦂 Transforme algo em sua vida. Hora de renovação profunda.",
    "Sagitário": "🏹 Aventure-se! Novas experiências trarão crescimento.",
    "Capricórnio": "⛰ Persistência trará recompensas. Continue seu caminho com paciência.",
    "Aquário": "💡 Ideias brilhantes surgirão. Compartilhe suas visões inovadoras.",
    "Peixes": "🌊 Sensibilidade em foco. Aproveite sua criatividade e intuição."
}

disc_cartas_tarot = {
    "O Louco": "🤪 Início de uma nova jornada. Siga sua intuição sem medo!",
    "O Mago": "🎩 Preparação e planejamento. Você tem todas as ferramentas necessárias.",
    "A Sacerdotisa": "🌙 Intuição e sabedoria interior. Confie nos seus instintos.",
    "A Imperatriz": "👑 Abundância e fertilidade. Momento de criatividade e crescimento.",
    "O Imperador": "🏛️ Autoridade e estabilidade. Estrutura e organização são essenciais.",
    "O Papa": "🙏 Conhecimento e tradição. Busque orientação espiritual ou conselhos sábios.",
    "Os Enamorados": "💑 Amor e união. Decisões do coração em evidência.",
    "O Carro": "🏎️ Movimento e ação. Progresso através do controle e determinação.",
    "A Justiça": "⚖️ Equilíbrio e harmonia. Suas ações terão consequências justas.",
    "O Eremita": "🕯️ Introspecção e reflexão. Sabedoria encontrada na solidão.",
    "A Roda da Fortuna": "🎡 Mudanças e ciclos. O destino está em movimento.",
    "A Força": "🦁 Coragem e determinação. Sua força interior supera qualquer obstáculo.",
    "O Enforcado": "🙃 Sacrifício e renovação. Nova perspectiva através do desapego.",
    "O Mundo": "🌍 Conclusão e realização. Ciclo completo e sucesso alcançado.",
    "O Sol": "☀️ Alegria e sucesso. Vitalidade, otimismo e verdade brilhando.",
    "A Lua": "🌘 Intuição e mistério. Cuidado com ilusões - siga sua luz interior.",
    "O Estrela": "🌟 Esperança e otimismo. Cura espiritual e orientação divina."
}

respostas_sim_nao = [
    "Os sinais dizem que SIM! Confie no seu caminho.",
    "A resposta é NÃO no momento, mas novas oportunidades virão.",
    "Talvez... O universo ainda está alinhando as energias.",
    "Com certeza! As estrelas estão a seu favor.",
    "Melhor esperar. O momento não é propício.",
    "Sinais apontam que SIM, mas seja paciente.",
    "Não conte com isso. Aguarde novas oportunidades.",
]

disc_pedras_energia = {
    "Quartzo Rosa": "💗 Amor incondicional e cura emocional profunda | Use no chakra cardíaco",
    "Amethyst": "🔮 Proteção espiritual e amplificação da intuição | Ideal para meditação",
    "Citrino": "💰 Prosperidade e atração de abundância | Mantenha na carteira ou local de trabalho",
    "Obsidiana": "🖤 Escudo contra energias negativas | Excelente para limpeza energética",
    "Selenita": "✨ Conexão com o divino e purificação ambiental | Limpe outras pedras com ela",
    "Turmalina Negra": "⚡ Proteção contra inveja e vampirismo energético | Use como âncora",
    "Água-Marinha": "🌊 Comunicação clara e serenidade | Ajuda em falas importantes",
    "Pirita": "🪙 Confiança e força de vontade | Pedra dos empreendedores"
}


#######################
#  FUNÇÕES AUXILIARES #
#######################

def ler_nome():
  nome = input("#### Nome completo: ")
  while not(valida_nome(nome)):
    print("##### Nome inválido! Digite novamente.")
    print()
    nome = input("##### Nome completo: ")
  return nome


def ler_cpf():
  cpf = input("#### CPF: ")
  while not(valida_cpf(cpf)):
    print("##### CPF inválido! Digite novamente.")
    print()
    cpf = input("##### CPF: ")
  return cpf


def ler_telefone():
  telefone = input("#### Telefone (DDD+): ")
  while not(valida_telefone(telefone)):
    print("##### Telefone inválido! Digite novamente.")
    print()
    telefone = input("##### Telefone (DDD+): ")
  return telefone


def ler_data():
  data = input("#### Data (DD/MM/AAAA): ")
  while not(valida_data(data)):
    print("##### Data inválida! Digite novamente.")
    print()
    data = input("##### Data (DD/MM/AAAA): ")
  return data


def ler_hora():
  hora = input("#### Horário (HH:MM): ")
  while not(valida_hora(hora)):
    print("##### Horário inválido! Digite novamente.")
    print()
    hora = input("##### Horário (HH:MM): ")
  return hora


def ler_id():
  id = input("#### ID: ")
  while not(valida_id(id)):
    print("##### ID inválido! Digite novamente.")
    print()
    id = input("##### ID: ")
  return id


def calcular_signo(data_nasc):
  dia = int(data_nasc[:2])
  mes = int(data_nasc[3:5])

  if (mes == 3 and dia >= 21) or (mes == 4 and dia <= 19): return "Áries"
  if (mes == 4 and dia >= 20) or (mes == 5 and dia <= 20): return "Touro"
  if (mes == 5 and dia >= 21) or (mes == 6 and dia <= 20): return "Gêmeos"
  if (mes == 6 and dia >= 21) or (mes == 7 and dia <= 22): return "Câncer"
  if (mes == 7 and dia >= 23) or (mes == 8 and dia <= 22): return "Leão"
  if (mes == 8 and dia >= 23) or (mes == 9 and dia <= 22): return "Virgem"
  if (mes == 9 and dia >= 23) or (mes == 10 and dia <= 22): return "Libra"
  if (mes == 10 and dia >= 23) or (mes == 11 and dia <= 21): return "Escorpião"
  if (mes == 11 and dia >= 22) or (mes == 12 and dia <= 21): return "Sagitário"
  if (mes == 12 and dia >= 22) or (mes == 1 and dia <= 19): return "Capricórnio"
  if (mes == 1 and dia >= 20) or (mes == 2 and dia <= 18): return "Aquário"
  if (mes == 2 and dia >= 19) or (mes == 3 and dia <= 20): return "Peixes"
  return "Signo não encontrado"


def valida_pergunta_sim_nao(pergunta):
  pergunta = pergunta.replace(' ', '')

  if pergunta[-1] != '?':
      return False

  if len(pergunta) < 3:
      return False

  return True
  

#######################
#       FUNÇÕES       #
#######################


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
  ##  4 - Tiragem Completa                  ##
  ##  5 - Leitura de Runas                  ##
  ##                                        ##
  ##  0 - Voltar                            ##
  ############################################
  ''')
  op_consulta = input("#### Opção: ")
  return op_consulta


def mensagem_signo():
  os.system('clear')
  print('''
  ##############################################
  ##          MENSAGEM DO SEU SIGNO           ##
  ##############################################
  ''')
  cpf = input("Informe seu CPF: ")
  if cpf in clientes:
      data_nasc = clientes[cpf][2]
      signo = calcular_signo(data_nasc)
      if signo in disc_mensagem_signo:
          print(f"\nData de Nascimento: {data_nasc}")
          print(f"Seu signo é {signo}:")
          print(f"→ {disc_mensagem_signo[signo]}\n")
      else:
          print("\nSigno não reconhecido!\n")
  else:
      print("\nCliente não encontrado!\n")
  input("Tecle <ENTER> para continuar...")


def tiragem_cartas():
  os.system('clear')
  print('''
  ###############################################
  ##             TIRO DE CARTAS                ##
  ###############################################
  ''')
  carta1, carta2, carta3 = random.sample(list(disc_cartas_tarot.items()), 3)

  print("\n✦ PASSADO:")
  print(f"{carta1[0]} - {carta1[1]}")

  print("\n✦ PRESENTE:")
  print(f"{carta2[0]} - {carta2[1]}")

  print("\n✦ FUTURO:")
  print(f"{carta3[0]} - {carta3[1]}")

  input("\nTecle <ENTER> para continuar...")


def perguntas_sim_nao():
  os.system('clear')
  print('''
  ##############################################
  ##            PERGUNTA SIM/NÃO              ##
  ##############################################
  ''')
  pergunta = input('#### Digite sua pergunta: (ex: "Estou no caminho certo para minha felicidade?") \n')
  if valida_pergunta_sim_nao(pergunta):
    resposta = random.choice(respostas_sim_nao)
    print("\nConsultando as estrelas...")
    print(f'''
    ## ✦ {resposta} ✦ ##
    ''')
  else:
    print("\nPergunta inválida! Tente novamente.")
  input("Tecle <ENTER> para continuar...")


def tiragem_completa():
  os.system('clear')
  print('''
  ###############################################
  ##          TIRAGEM DE TARÔ ESPECIAL         ##
  ###############################################
  ''')
  carta1, carta2, carta3, carta4, carta5 = random.sample(list(disc_cartas_tarot.items()), 5)

  print("\n✦ PASSADO RECENTE:")
  print(f"{carta1[0]} - {carta1[1]}")

  print("\n✦ DESAFIO ATUAL:")
  print(f"{carta2[0]} - {carta2[1]}")

  print("\n✦ CONSELHO:")
  print(f"{carta3[0]} - {carta3[1]}")

  print("\n✦ FUTURO PRÓXIMO:")
  print(f"{carta4[0]} - {carta4[1]}")

  print("\n✦ RESULTADO FINAL:")
  print(f"{carta5[0]} - {carta5[1]}")

  input("\nTecle <ENTER> para continuar...")


def leitura_runas():
  os.system('clear')
  print('''
  ###############################################
  ##           CONSULTA DE RUNAS               ##
  ###############################################
  ''')
  runa1, runa2, runa3 = random.sample(list(disc_pedras_energia.items()), 3)

  print("\n✦ O QUE OCULTA:")
  print(f"{runa1[0]} - {runa1[1]}")

  print("\n✦ O QUE REVELA:")
  print(f"{runa2[0]} - {runa2[1]}")

  print("\n✦ O QUE CONFIRMA:")
  print(f"{runa3[0]} - {runa3[1]}")

  print("\nJogue as runas sobre um pano branco e interprete as posições.")
  input("\nTecle <ENTER> para continuar...")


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
  cpf = ler_cpf()
  nome = ler_nome()
  tel = ler_telefone()
  data_nasc = ler_data()
  clientes[cpf] = [nome, tel, data_nasc, True]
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
    print("#### Nome: ", clientes[cpf][0])
    print("#### Telefone: ", clientes[cpf][1])
    print("#### Data de Nascimento: ", clientes[cpf][2])
    
    if clientes[cpf][3]:
      print("#### Situação: Ativo")
    else:
      print("#### Situação: Inativo")
      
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
    print("\n#### Digite os novos dados do cliente:")
    nome = ler_nome()
    tel = ler_telefone()
    data_nasc = ler_data()
    clientes[cpf] = [nome, tel, data_nasc, True]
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
    print("#### Dados do cliente:\n")
    print("#### Nome: ", clientes[cpf][0])
    print("#### Telefone: ", clientes[cpf][1])
    print("#### Data de Nascimento: ", clientes[cpf][2])
    
    if clientes[cpf][3]:
      print("#### Situação: Ativo")
    else:
      print("#### Situação: Inativo")
      
    print(f"\n#### Deseja realmente excluir este cliente {cpf}?")
    print("1 - Sim")
    print("2 - Não")
    op_excluir = input("#### Opção: ")
    if op_excluir == '1':
      print(f"\nCliente {cpf} excluído com sucesso!")
      clientes[cpf][3] = False
      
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
  id = ler_id()
  servico = ler_nome()
  valor = input("#### Valor: R$ ")
  duracao = input("#### Duração (min): ")
  servicos[id] = [servico, valor, duracao, True]
  print(f"\nServiço {servico} cadastrado!")
  input("Tecle <ENTER> para continuar...")


def exibir_servicos():
  os.system('clear')
  print('''
  ##############################################
  ##          SERVIÇOS DISPONÍVEIS            ##
  ##############################################
  ''')
  id = input("#### Informe o ID do Serviço desejado: ")
  
  if id in servicos:
    print("\n#### Dados do serviço:")
    print("#### Nome: ", servicos[id][0])
    print("#### Valor: R$ ", servicos[id][1])
    print("#### Duração: ", servicos[id][2])
    
    if servicos[id][3]:
      print("#### Situação: Ativo")
    else:
      print("#### Situação: Inativo")
    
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
  id = input("#### Informe o ID do Serviço desejado: ")
  
  if id in servicos:
    print("\n#### Digite os novos dados do serviço:")
    servico = ler_nome()
    valor = input("#### Valor: R$ ")
    duracao = input("#### Duração (min): ")
    servicos[id] = [servico, valor, duracao, True]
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
  id = input("#### Informe o ID do Serviço desejado: ")
  
  if id in servicos:
    print("#### Dados do serviço:\n")
    print("#### Nome: ", servicos[id][0])
    print("#### Valor: R$ ", servicos[id][1])
    print("#### Duração: ", servicos[id][2])
    if servicos[id][3]:
      print("#### Situação: Ativo")
    else:
      print("#### Situação: Inativo")
      
    print(f"\n#### Deseja realmente excluir este serviço {id}?")
    print("1 - Sim")
    print("2 - Não")
    op_excluir = input("#### Opção: ")
    if op_excluir == '1':
      print(f"\nServiço {id} excluído com sucesso!")
      servicos[id][3] = False
    else:
      print("\nExclusão cancelada.")
      
  else:
    print(f"#### Serviço {id} não encontrado.")
  input("Tecle <ENTER> para continuar...")


def menu_agendamento():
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


def cadastrar_agendamento():
  os.system('clear')
  print('''
  ############################################
  ##           NOVO AGENDAMENTO             ##
  ############################################
  ''')
  codigo = len(agendamentos) + 1
  id = input("#### Informe o ID do Serviço desejado: ")
  if id in servicos:
    print(f"\n#### Dados do serviço {id}:")
    print("#### Nome: ", servicos[id][0])
    print("#### Valor: R$ ", servicos[id][1])
    print("#### Duração: ", servicos[id][2])
    if servicos[id][3]:
      print("#### Situação: Ativo")
    else:
      print("#### Situação: Inativo")
  else:
    print(f"#### Serviço {id} não encontrado.")
    
  print(f"\n#### Resumo do agendamento {codigo}:\n")
  print(f"#### Serviço desejado: {id} - {servicos[id][0]}")
    
  cpf = ler_cpf()
  if cpf in clientes: 
    data = ler_data()
    horario = ler_hora()
    print("\nConfirmar agendamento?: ")
    print("1 - Sim")
    print("2 - Não")
    op_confirmar = input("Opção: ")
    if op_confirmar == '1':
      print("\nAgendamento registrado com sucesso!")
      agendamentos[codigo] = [cpf, data, horario, id, True]
    else:
      print("\nAgendamento cancelado.")
        
  else:
    print(f"#### Cliente {cpf} não encontrado.")
      
input("\nPressione ENTER para continuar...")


def exibir_agendamento():
  os.system('clear')
  print('''
  ##############################################
  ##           CONSULTAR AGENDAMENTOS         ##
  ##############################################
  ''')
  codigo = int(input("Informe o Código único do agendamento: "))
  
  if codigo in agendamentos:
    print(f"\n#### Dados do agendamento {codigo}:")
    print("Data: ", agendamentos[codigo][1])
    
    cpf = agendamentos[codigo][0]
    print("Nome do cliente: ", clientes[cpf][0])
    print("CPF do cliente: ", cpf)
    print("Telefone do cliente: ", clientes[cpf][1])
    print("Horário: ", agendamentos[codigo][2])
    
    id_servico = agendamentos[codigo][3]
    print("Serviço: ", servicos[id_servico][0])
    print("ID do Serviço: ",id_servico)
    
    if agendamentos[codigo][4]:
      print("Situação: Ativo")
    else:
      print("Situação: Inativo")
      
  else:
    print(f"#### Agendamento {codigo} não encontrado.")
  input("\nPressione ENTER para continuar...")


def alterar_agendamento():
  os.system('clear')
  print('''
  ##############################################
  ##        ALTERAR DADOS DO AGENDAMENTO      ##
  ##############################################
  ''')
  codigo = int(input("Informe o Código único do agendamento: "))
  if codigo in agendamentos:
    id = exibir_servicos()
    if id in servicos:
      print(f"\n#### Digite os novos dados do agendamento {codigo}:")
      print(f"Serviço desejado: {id} - {servicos[id][0]}")
      cpf = ler_cpf()
      if cpf in clientes:
        data = ler_data()
        horario = ler_hora()
        print("\nConfirmar agendamento?: ")
        print("1 - Sim")
        print("2 - Não")
        op_confirmar = input("Opção: ")
        if op_confirmar == '1':
          print("\nAgendamento registrado com sucesso!")
          agendamentos[codigo] = [cpf, data, horario, id, True]
        else:
          print("\nAgendamento cancelado.")
      else:
        print(f"#### Cliente {cpf} não encontrado.")
    else:
      print(f"#### Serviço {id} não encontrado.")
  else:
    print(f"#### Agendamento {codigo} não encontrado.")
  input("\nPressione ENTER para continuar...")
      

def excluir_agendamento():
  os.system('clear')
  print('''
  ##############################################
  ##           CANCELAR AGENDAMENTOS          ##
  ##############################################
  ''')
  codigo = int(input("Informe o Código único do agendamento: "))
  if codigo in agendamentos:
    print(f"#### Dados do agendamento {codigo}:\n")
    print("Data: ", agendamentos[codigo][1])
    cpf = agendamentos[codigo][0]
    print("Nome do cliente: ", clientes[cpf][0])
    print("CPF do cliente: ", cpf)
    print("Horário: ", agendamentos[codigo][2])
    id_servico = agendamentos[codigo][3]
    print("Serviço: ", servicos[id_servico][0])
    print("ID do Serviço: ",id_servico)
    if agendamentos[codigo][4]:
      print("Situação: Ativo")
    else:
      print("Situação: Inativo")
    print(f"\n#### Deseja realmente excluir este agendamento {codigo}? ")
    print("1 - Sim")
    print("2 - Não")
    op_excluir = input("#### Opção: ")
    if op_excluir == '1':
      agendamentos[codigo][4] = False
      print("\nAgendamento excluído com sucesso!")
    else:
      print("\nExclusão cancelada.")
  else:
    print(f"#### Agendamento {codigo} não encontrado.")
  input("\nPressione ENTER para continuar...")


def menu_relatorio():
  os.system('clear')
  print('''
  ######################################################
  ##                   RELATÓRIOS                     ##
  ######################################################
  ##  1 - Lista Geral de Clientes                     ##
  ##  2 - Lista Geral de Serviços                     ##
  ##  3 - Lista Geral de Agendamentos                 ##
  ##  4 - Lista Geral de Agendamentos por Clientes    ##
  ##  5 - Lista Geral de Agendamentos por Serviços    ##
  ##  6 - Histórico de Clientes Inativos              ##
  ##  7 - Histórico de Serviços Inativos              ##
  ##  8 - Histórico de Agendamentos Cancelados        ##
  ##                                                  ##
  ##  0 - Voltar                                      ##
  ######################################################
  ''')
  op_relatorio = input("#### Opção: ")
  return op_relatorio


def lista_geral_clientes():
  os.system('clear')
  print()
  print("#########################################################################################")
  print("#######################       Relatório Geral de Clientes     ###########################")
  print("#########################################################################################")
  print("|---------------------|-------------------|-----------------|--------------|-------------|")
  print("|        Nome         |        CPF        |    Telefone     | Data Nasc.   |  Situação   |")
  print("|---------------------|-------------------|-----------------|--------------|-------------|")
  for cpf in clientes:
    situacao = clientes[cpf][3]
    if situacao:
      situacao = "Ativo"
    else:
      situacao = "Inativo"
    print("| %-19s | %-17s | %-15s | %-12s | %-11s |" % 
    (clientes[cpf][0], cpf, clientes[cpf][1], clientes[cpf][2], situacao))
  print("|---------------------|-------------------|-----------------|--------------|-------------|")
  print()
  input("Tecle <ENTER> para continuar...")


def lista_geral_servicos():
  os.system('clear')
  print()
  print("#################################################################################")
  print("###############         Relatório Geral de Serviços     #########################")
  print("#################################################################################")
  print("|--------|--------------------------------|------------|------------|------------|")
  print("|   ID   |            Nome                |   Valor    |  Duração   |  Situação  |")
  print("|--------|--------------------------------|------------|------------|------------|")
  for id in servicos:
    situacao = servicos[id][3]
    if situacao:
      situacao = "Ativo"
    else:
      situacao = "Inativo"
    print("| %-6s | %-30s | %-10s | %-10s | %-10s |" % 
    (id, servicos[id][0], servicos[id][1], servicos[id][2], situacao))
  print("|--------|--------------------------------|------------|------------|------------|")
  print()
  input("Tecle <ENTER> para continuar...")


def lista_geral_agendamentos():
  os.system('clear')
  print()
  print("################################################################################################")
  print("###########################      Relatório Geral de Agendamentos     ###########################")
  print("################################################################################################")
  print("|------------|-------------------|-------------------|----------|-------------------|----------|")
  print("|  Código    |      Data         |      Cliente      | Horário  |     Serviço       | Situação |")
  print("|------------|-------------------|-------------------|----------|-------------------|----------|")
  for codigo in agendamentos:
    cpf = agendamentos[codigo][0] 
    id_servico = agendamentos[codigo][3]
    situacao = agendamentos[codigo][4]
    if situacao:
      situacao = "Ativo"
    else:
      situacao = "Cancelado"
    print("| %-10s | %-17s | %-17s | %-8s | %-17s | %-8s |" % 
    (codigo, agendamentos[codigo][1], clientes[cpf][0],agendamentos[codigo][2], servicos[id_servico][0], situacao))
  print("|------------|-------------------|-------------------|----------|-------------------|----------|")
  print()
  input("Tecle <ENTER> para continuar...")


def lista_geral_agendamentos_clientes():
  os.system('clear')
  print()
  cpf = input("Qual o CPF do cliente? ")
  if cpf in clientes:
      nome_cliente = clientes[cpf][0]
      print("########################################################################################")
      print("####################  Relatório de Agendamentos por Cliente ############################")
      print("########################################################################################")
      print("####################  Cliente: %-30s #########################" % nome_cliente)
      print("########################################################################################")
      print("|------------|-------------------|----------|-------------------|----------|")
      print("|  Código    |      Data         | Horário  |     Serviço       | Situação |")
      print("|------------|-------------------|----------|-------------------|----------|")
      for codigo in agendamentos:
          if agendamentos[codigo][0] == cpf:
              id_servico = agendamentos[codigo][3]
              situacao = agendamentos[codigo][4]
              if situacao:
                  situacao = "Ativo"
              else:
                  situacao = "Inativo"
              print("| %-10s | %-17s | %-8s | %-17s | %-8s |" % 
                  (codigo, agendamentos[codigo][1], agendamentos[codigo][2], servicos[id_servico][0], situacao))
      print("|------------|-------------------|----------|-------------------|----------|")
  else:
      print("Cliente inexistente!")
  print()
  input("Tecle <ENTER> para continuar...")


def lista_geral_agendamentos_servicos():
  os.system('clear')
  print()
  id_servico = input("Qual o ID do serviço? ")
  if id_servico in servicos:
    nome_servico = servicos[id_servico][0]
    print("########################################################################################")
    print("####################  Relatório de Agendamentos por Serviço ############################")
    print("########################################################################################")
    print("####################  Serviço: %-30s ###########################"%nome_servico)
    print("########################################################################################")
    print("|------------|-------------------|-------------------|----------|----------|")
    print("|  Código    |      Data         |      Cliente      | Horário  | Situação |")
    print("|------------|-------------------|-------------------|----------|----------|")
    for codigo in agendamentos:
      if agendamentos[codigo][3] == id_servico:
        cpf = agendamentos[codigo][0]
        situacao = agendamentos[codigo][4]
        if situacao:
          situacao = "Ativo"
        else:
          situacao = "Inativo"
        print("| %-10s | %-17s | %-17s | %-8s | %-8s |" % 
        (codigo, agendamentos[codigo][1], clientes[cpf][0], agendamentos[codigo][2], situacao))
    print("|------------|-------------------|-------------------|----------|----------|")
  else:
    print("Serviço inexistente!")
  print()
  input("Tecle <ENTER> para continuar...")


def historico_clientes_inativos():
  os.system('clear')
  print()
  print("#########################################################################################")
  print("#######################       Histórico de Clientes Inativos     ########################")
  print("#########################################################################################")
  print("|---------------------|-------------------|------------------|--------------|-------------|")
  print("|        Nome         |        CPF        |    Telefone      | Data Nasc.   |  Situação   |")
  print("|---------------------|-------------------|------------------|--------------|-------------|")
  for cpf in clientes:
    situacao = clientes[cpf][3]
    if not situacao:
      print("| %-19s | %-17s | %-18s | %-12s | %-11s |" % 
          (clientes[cpf][0], cpf, clientes[cpf][1], clientes[cpf][2], "Inativo"))
  print("|---------------------|-------------------|-----------------|--------------|-------------|")
  print()
  input("Tecle <ENTER> para continuar...")


def historico_servicos_inativos():
  os.system('clear')
  print()
  print("#################################################################################")
  print("###############         Histórico de Serviços Inativos     ######################")
  print("#################################################################################")
  print("|--------|--------------------------------|------------|------------|------------|")
  print("|   ID   |            Nome                |   Valor    |  Duração   |  Situação  |")
  print("|--------|--------------------------------|------------|------------|------------|")
  for id in servicos:
    situacao = servicos[id][3]
    if not situacao:
      print("| %-6s | %-30s | %-10s | %-10s | %-10s |" % 
      (id, servicos[id][0], servicos[id][1], servicos[id][2], "Inativo"))
  print("|--------|--------------------------------|------------|------------|------------|")
  print()
  input("Tecle <ENTER> para continuar...")


def historico_agendamentos_cancelados():
  os.system('clear')
  print()
  print("################################################################################################")
  print("###########################      Histórico de Agendamentos Cancelados     ######################")
  print("################################################################################################")
  print("|------------|-------------------|-------------------|----------|-------------------|----------|")
  print("|  Código    |      Data         |      Cliente      | Horário  |     Serviço       | Situação |")
  print("|------------|-------------------|-------------------|----------|-------------------|----------|")
  for codigo in agendamentos:
    situacao = agendamentos[codigo][4]
    if not situacao:
      cpf = agendamentos[codigo][0] 
      id_servico = agendamentos[codigo][3]
      print("| %-10s | %-17s | %-17s | %-8s | %-17s | %-10s |" % 
      (codigo, agendamentos[codigo][1], clientes[cpf][0], agendamentos[codigo][2], servicos[id_servico][0], "Cancelado"))
  print("|------------|-------------------|-------------------|----------|-------------------|----------|")
  print()
  input("Tecle <ENTER> para continuar...")


########################
#  PROGRAMA PRINCIPAL  #
########################


op_principal = ''
while op_principal != '0':
  op_principal = menu_principal()

  if op_principal == '1':
    op_consulta = ''
    while op_consulta != '0':
      op_consulta = menu_consulta()
      if op_consulta == '1':
        mensagem_signo()

      elif op_consulta == '2':
        tiragem_cartas()

      elif op_consulta == '3':
        perguntas_sim_nao()

      elif op_consulta == '4':
        tiragem_completa()

      elif op_consulta == '5':
        leitura_runas()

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
      op_agenda = menu_agendamento()

      if op_agenda == '1':
        cadastrar_agendamento()

      elif op_agenda == '2':
        exibir_agendamento()

      elif op_agenda == '3':
        alterar_agendamento()

      elif op_agenda == '4':
        excluir_agendamento()

  elif op_principal == '5':
    op_relatorio = ''
    while op_relatorio != '0':
      op_relatorio = menu_relatorio()

      if op_relatorio == '1':
        lista_geral_clientes()

      elif op_relatorio == '2':
        lista_geral_servicos()

      elif op_relatorio == '3':
        lista_geral_agendamentos()

      elif op_relatorio == '4':
        lista_geral_agendamentos_clientes()

      elif op_relatorio == '5':
        lista_geral_agendamentos_servicos()

      elif op_relatorio == '6':
        historico_clientes_inativos()

      elif op_relatorio == '7':
        historico_servicos_inativos()

      elif op_relatorio == '8':
        historico_agendamentos_cancelados()


############################
#  SALVAR DADOS EM ARQUIVO #
############################


arq_clientes = open("clientes.dat", "wb")
pickle.dump(clientes, arq_clientes)
arq_clientes.close()


arq_servicos = open("servicos.dat", "wb")
pickle.dump(servicos, arq_servicos)
arq_servicos.close()


arq_agendamentos = open("agendamentos.dat", "wb")
pickle.dump(agendamentos, arq_agendamentos)
arq_agendamentos.close()


########################
#  FIM DO PROGRAMA     #
########################

os.system('clear')
print('''
##############################################
##  Obrigada por usar o SIG-Aninha!         ##
##  Que as estrelas guiem seu caminho!      ##
##############################################
''')
print("fim do programa")