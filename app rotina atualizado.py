import json
import tkinter as tk
from tkinter import messagebox

#-----Json-----
def carregar_rotinas():
    try:
        with open("rotinas.json", "r") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return[]

def salvar_rotinas(rotinas):
    with open("rotinas.json", "w") as arquivo:
        json.dump(rotinas, arquivo, indent=4, ensure_ascii=False)

rotinas = carregar_rotinas()


#rodando = True  ---> Loop antigo do programa básico
"""
Menu antigo do programa básico
def menu():
    print("\n BEM VINDO AO APLICATIVO DE ROTINAS")
    print("-" * 30)
    print("1 - VER ROTINAS")
    print("2 - ADICIONAR NOVA ROTINA")
    print("3 - MARCAR ROTINA COMO FEITA")
    print("4 - EXCLUIR UMA ROTINA")
    print("0 - SAIR DO APLICATIVO")
"""
"""
Função de ver rotinas do programa básico
def ver_rotinas():
    if not rotinas:
        print("NENHUMA ROTINA ADICIONADA AINDA")
        return
    
    print("---SUAS ROTINAS---")
    for i, v in enumerate(rotinas):
        status = "✅" if v["feito"] else "❌"
        print(f"{i+1} -> {status} {v['nome']}")
"""

# -----INTERFACE GRÁFICA-----

def atualizar_lista(): #Limpa e reexibe todas as rotinas na Listbox
    lista.delete(0, tk.END)
    
    if not rotinas:
        lista.insert(tk.END, "NENHUMA ROTINA ADICIONADA AINDA")
        return
    
    for i, rotina in enumerate(rotinas):
        status = "✅" if rotina["feito"] else "❌"
        lista.insert(tk.END, f"{i+1} -> {status} {rotina['nome']}")


def adicionar_rotina(): #Adiciona uma nova rotina a partir do campo ENTRY
    nome = entrada.get().strip().upper()

    if nome == "":
        messagebox.showerror("ERRO", "NOME INVÁLIDO")
        return
    
    nova = {

        "nome": nome, "feito": False

        }

    rotinas.append(nova)
    salvar_rotinas(rotinas)

    entrada.delete(0, tk.END)
    atualizar_lista()

    messagebox.showinfo("SUCESSO", f"A ROTINA '{nome}' FOI ADICIONADA COM SUCESSO!")

    """
    Adicionar rotina do programa básico:

    nome = input("COLOQUE O NOME DA ROTINA QUE DESEJA ADICIONAR: ").strip()
    nome = nome.upper()
    if nome == "":
        print("NOME INVÁLIDO")
        return
    

    rotina = {

        "nome": nome,
        "feito": False
    }

    rotinas.append(rotina)
    salvar_rotinas(rotinas)
    print(f"A ROTINA '{rotina['nome']}' FOI ADICIONADA COM SUCESSO")
    ver_rotinas()
"""

def marcar_como_feita():
    
    selecao = lista.curselection()

    if not selecao or not rotinas:
        messagebox.showerror("ERRO", "SELECIONE UMA ROTINA VÁLIDA!")
        return

    indice = selecao[0]

    rotinas[indice]["feito"] = not rotinas[indice]["feito"]
    salvar_rotinas(rotinas)
    atualizar_lista()

    messagebox.showinfo("ATUALIZADO", f"ROTINA '{rotinas[indice]['nome']}'ATUALIZADA!")

    """
    Função marcar como feita do programa básico
    ver_rotinas()
    if not rotinas:
        return
    
    try:
        indice = int(input("DIGITE A ROTINA QUE QUER MARCAR COMO CONCLUÍDA: ")) - 1
        if 0 <= indice < len(rotinas):
            rotinas[indice]["feito"] = not rotinas[indice]["feito"]
            salvar_rotinas(rotinas)
            print(f"ROTINA '{rotinas[indice]['nome']}' ATUALIZADA")
        else:
            print("NÚMERO INVÁLIDO")
    except ValueError:
        print("DIGITE APENAS NÚMEROS")
        """

def excluir_rotina():
    selecao = lista.curselection()

    if not selecao or not rotinas:
        messagebox.showerror("ERRO", "SELECIONE UMA ROTINA VÁLIDA!")
        return
    
    indice = selecao[0]
    nome = rotinas[indice]['nome']

    del rotinas[indice]
    salvar_rotinas(rotinas)
    atualizar_lista()

    messagebox.showinfo("EXCLUÍDO", f"A ROTINA '{nome}' FOI EXCLUÍDA COM SUCESSO!")


 #-----JANELA TK-----
janela = tk.Tk()
janela.title("APLICATIVO DE ROTINAS")
janela.geometry("450x550")

titulo = tk.Label(janela, text="GERENCIADOR DE ROTINAS", font=("Arial", 16, "bold"))
titulo.pack(pady=10)

 #CAIXA DE ENTRADA
entrada = tk.Entry(janela, font=("Arial", 12))
entrada.pack(pady=10)

 #BOTÃO ADICIONAR
botao_add = tk.Button(janela, text="ADICIONAR ROTINA", font=("Arial", 12), command=adicionar_rotina)
botao_add.pack(pady=5)

 #LISTA DE ROTINAS
lista = tk.Listbox(janela, font=("Arial", 12), height=15)
lista.pack(fill="both", expand=True, padx=10, pady=10)

 #BOTÕES DE AÇÃO
botao_feito = tk.Button(janela, text="MARCAR COMO FEITA", font=("Arial", 12), command=marcar_como_feita)
botao_feito.pack(pady=5)

 #BOTÃO EXCLUIR
botao_excluir = tk.Button(janela, text="EXCLUIR ROTINA", font=("Arial", 12), command=excluir_rotina)
botao_excluir.pack(pady=5)

 #EXIBIR ROTINAS CARREGADAS
atualizar_lista()

 #MANTER A JANELA ABERTA
janela.mainloop()

"""
    Função excluir rotina do programa básico
    ver_rotinas()
    if not rotinas:
        return

    try:
        indice = int(input("DIGITE O NÚMERO DA ROTINA QUE DESEJA EXCLUIR: ")) - 1
        
        if 0 <= indice < len(rotinas):
            nome_rotina = rotinas[indice]['nome']
            del rotinas[indice]
            salvar_rotinas(rotinas)
            print(f"A ROTINA {nome_rotina} FOI EXCLUÍDA COM SUCESSO!")
        else:
            print("NÚMERO INVÁLIDO")
    except ValueError:
        print("DIGITE APENAS NÚMEROS")
"""

"""

Loop do aplicativo básico 

while rodando:
    menu()
    opcao = input("ESCOLHA UMA OPÇÃO: ")

    if opcao == "1":
        ver_rotinas()
    elif opcao == "2":
        adicionar_rotina()
    elif opcao == "3":
        marcar_como_feita()
    elif opcao == "4":
        excluir_rotina()
    elif opcao == "0":
        print("FECHANDO O PROGRAMA!")
        rodando = False
    else:
        print("OPÇÃO INVÁLIDA!")
"""
