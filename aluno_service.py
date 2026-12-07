lista_aluno = [
    {"id": 1, "nome": "Ana Souza",
     "telefone": "(86) 99999-0001", "cidade": "Teresina"},
    {"id": 2, "nome": "Bruno Lima",
     "telefone": "(86) 99999-0002", "cidade": "Timon"},
    {"id": 3, "nome": "Carla Mendes",
     "telefone": "(86) 99999-0003", "cidade": "Parnaíba"},
]
def listar():
    return lista_aluno

def cadastrar(nome, telefone, cidade):
    # Sem banco de dados: o novo id é o id do último aluno + 1
    if len(lista_aluno) == 0:
        novo_id = 1
    else:
        ultimo = lista_aluno[-1]
        novo_id = ultimo["id"] + 1


    aluno = {"id": novo_id, "nome": nome,
             "telefone": telefone, "cidade": cidade}
    lista_aluno.append(aluno)
    return aluno

def buscar(id_aluno):
    # Procura na lista o registro com o id informado
    for aluno in lista_aluno:
        if aluno["id"] == id_aluno:
            return aluno
    return None


def editar(id_aluno, nome, telefone, cidade):
    aluno = buscar(id_aluno)
    if aluno is not None:
        aluno["nome"] = nome
        aluno["telefone"] = telefone
        aluno["cidade"] = cidade
    return aluno




def remover(id_aluno):
    aluno = buscar(id_aluno)
    if aluno is not None:
        lista_aluno.remove(aluno)
     return aluno