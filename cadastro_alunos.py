"""
Sistema de Cadastro de Alunos
------------------------------
Projeto simples para praticar:
- Estruturas de repetição e condicionais
- Funções
- Listas e dicionários
- Manipulação de arquivos (JSON)

Os dados são salvos em 'alunos.json', então mesmo fechando o programa
as informações não se perdem.
"""

import json
import os

ARQUIVO = "alunos.json"


# ---------- FUNÇÕES DE PERSISTÊNCIA ----------

def carregar_alunos():
    """Lê o arquivo JSON e retorna a lista de alunos. Se não existir, retorna lista vazia."""
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def salvar_alunos(alunos):
    """Salva a lista de alunos no arquivo JSON."""
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(alunos, f, ensure_ascii=False, indent=4)


# ---------- FUNÇÕES DE NEGÓCIO ----------

def cadastrar_aluno(alunos):
    print("\n--- Cadastro de Novo Aluno ---")
    nome = input("Nome: ").strip()

    # Garante que a matrícula não se repita
    while True:
        matricula = input("Matrícula: ").strip()
        if any(a["matricula"] == matricula for a in alunos):
            print("❌ Já existe um aluno com essa matrícula. Tente outra.")
        else:
            break

    notas = []
    for i in range(1, 4):
        while True:
            try:
                nota = float(input(f"Nota {i}: "))
                notas.append(nota)
                break
            except ValueError:
                print("❌ Digite um número válido.")

    media = round(sum(notas) / len(notas), 2)

    aluno = {
        "nome": nome,
        "matricula": matricula,
        "notas": notas,
        "media": media,
        "situacao": "Aprovado" if media >= 6 else "Reprovado"
    }

    alunos.append(aluno)
    salvar_alunos(alunos)
    print(f"✅ Aluno {nome} cadastrado com sucesso!")


def listar_alunos(alunos):
    print("\n--- Lista de Alunos ---")
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    for aluno in alunos:
        exibir_aluno(aluno)


def exibir_aluno(aluno):
    print("-" * 30)
    print(f"Nome: {aluno['nome']}")
    print(f"Matrícula: {aluno['matricula']}")
    print(f"Notas: {aluno['notas']}")
    print(f"Média: {aluno['media']}")
    print(f"Situação: {aluno['situacao']}")


def buscar_aluno(alunos):
    print("\n--- Buscar Aluno ---")
    termo = input("Digite o nome ou matrícula: ").strip().lower()

    encontrados = [
        a for a in alunos
        if termo in a["nome"].lower() or termo == a["matricula"]
    ]

    if not encontrados:
        print("❌ Nenhum aluno encontrado.")
        return

    for aluno in encontrados:
        exibir_aluno(aluno)


def editar_aluno(alunos):
    print("\n--- Editar Aluno ---")
    matricula = input("Digite a matrícula do aluno a editar: ").strip()

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print("Deixe em branco para manter o valor atual.")

            novo_nome = input(f"Novo nome ({aluno['nome']}): ").strip()
            if novo_nome:
                aluno["nome"] = novo_nome

            nova_nota_str = input("Deseja atualizar as notas? (s/n): ").strip().lower()
            if nova_nota_str == "s":
                notas = []
                for i in range(1, 4):
                    while True:
                        try:
                            nota = float(input(f"Nova nota {i}: "))
                            notas.append(nota)
                            break
                        except ValueError:
                            print("❌ Digite um número válido.")
                aluno["notas"] = notas
                aluno["media"] = round(sum(notas) / len(notas), 2)
                aluno["situacao"] = "Aprovado" if aluno["media"] >= 6 else "Reprovado"

            salvar_alunos(alunos)
            print("✅ Aluno atualizado com sucesso!")
            return

    print("❌ Aluno não encontrado.")


def excluir_aluno(alunos):
    print("\n--- Excluir Aluno ---")
    matricula = input("Digite a matrícula do aluno a excluir: ").strip()

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            confirmacao = input(f"Tem certeza que deseja excluir {aluno['nome']}? (s/n): ").strip().lower()
            if confirmacao == "s":
                alunos.remove(aluno)
                salvar_alunos(alunos)
                print("✅ Aluno excluído com sucesso!")
            else:
                print("Operação cancelada.")
            return

    print("❌ Aluno não encontrado.")


# ---------- MENU PRINCIPAL ----------

def menu():
    alunos = carregar_alunos()

    while True:
        print("\n===== SISTEMA DE CADASTRO DE ALUNOS =====")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Buscar aluno")
        print("4 - Editar aluno")
        print("5 - Excluir aluno")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_aluno(alunos)
        elif opcao == "2":
            listar_alunos(alunos)
        elif opcao == "3":
            buscar_aluno(alunos)
        elif opcao == "4":
            editar_aluno(alunos)
        elif opcao == "5":
            excluir_aluno(alunos)
        elif opcao == "0":
            print("Encerrando o sistema. Até mais! 👋")
            break
        else:
            print("❌ Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
