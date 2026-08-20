#creditos: Flávio Gorgônio
#https://replit.com/@flaviusgorgonio/Projeto-Escola-V12#main.py
def valida_cpf(cpf):
  cpf = cpf.replace('.', '')
  cpf = cpf.replace('-', '')
  cpf = cpf.replace(' ', '')
  tam = len(cpf)
  if (tam < 11) or (tam > 11):
    return False
  if not(cpf.isdigit()):
    return False
  return True


def valida_hora(horario):
    horario = horario.replace(' ', '')
    horario = horario.replace(':', '')

    if len(horario) != 4 or not horario.isdigit():
        return False

    horas = int(horario[:2])
    minutos = int(horario[2:4])

    if horas < 7 or horas > 22:  
        return False
    if minutos < 0 or minutos > 59: 
        return False

    return True


#creditos: Flávio Gorgônio
#https://replit.com/@flaviusgorgonio/Projeto-Escola-V12#main.py
def valida_telefone(fone):
    fone = fone.replace(' ', '')
    fone = fone.replace('-', '')
    fone = fone.replace('(', '')
    fone = fone.replace(')', '')
    fone = fone.replace('+', '')
    tam = len(fone)
    if tam < 11:
        return False
        
    if not(fone.isdigit()):
        return False
    
    return True


def valida_data(data):
    data = data.replace('/', '')
    data = data.replace('-', '')
    data = data.replace('.', '')
    data = data.replace(' ', '')
    
    if len(data) != 8 or not data.isdigit():
        return False
        
    dia = int(data[:2])
    mes = int(data[2:4])
    ano = int(data[4:8])

    if ano < 1900 or ano > 2026:  
        return False
    if mes < 1 or mes > 12:
        return False
    if dia < 1 or dia > 31:
        return False
        
    if mes in [4, 6, 9, 11] and dia > 30:
        return False

    if mes == 2 and dia > 28:
        return False

    return True


#creditos: Flávio Gorgônio
#https://replit.com/@flaviusgorgonio/Projeto-Escola-V12#main.py
def valida_nome(nome):
    nome = nome.replace(' ', '')
    if nome.isalpha():
        return True
    else:
        return False


def valida_id(id):
    id = id.replace(' ', '')
    if len(id) == 3 and id.isdigit() and id != '000':
        return True
    else:
        return False