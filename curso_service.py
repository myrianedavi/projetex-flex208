lista_curso = [
    {"id": 1, "nome": "Técnico em Informática",
     "area": "Informação e Comunicação"},
    {"id": 2, "nome": "Técnico em Administração",
     "area": "Gestão e Negócios"},
    {"id": 3, "nome": "Técnico em Eletrotécnica",
     "area": "Controle e Processos Industriais" },
]
def listar():
    return lista_curso


def cadastrar(nome, area, acoes):
    # Sem banco de dados: o novo id é o id do último aluno + 1
    if len(lista_curso) == 0:
        novo_id = 1
    else:
        ultimo = lista_curso[-1]
        novo_id = ultimo["id"] + 1


    curso = {"id": novo_id, "nome": nome,
             "area": area, "acoes": acoes}
    lista_curso.append(curso)
    return curso

def buscar(id_curso):
    # Procura na lista o registro com o id informado
    for curso in lista_curso:
        if curso["id"] == id_curso:
            return curso
    return None


def editar(id_curso, nome, area, acoes):
    curso = buscar(id_curso)
    if curso is not None:
        curso["nome"] = nome
        curso["area"] = area
        curso["acoes"] = acoes
    return curso

def remover(id_curso):
    curso = buscar(id_curso)
    if curso is not None:
        lista_curso.remove(curso)
    return curso