import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# Banco de dados (JSON)
def carregar_clientes():
    if os.path.exists("clientes.json"):
        with open("clientes.json", "r") as arquivo:
            return json.load(arquivo)
    return []

def salvar_clientes(clientes):
    with open("clientes.json", "w") as arquivo:
        json.dump(clientes, arquivo, indent=4)

# Dados dos colaboradores
usuarios_colaboradores = {
    "laura-ceo-mavy": "1709",
    "livia-ceo-mavy": "1805",
    "mariabeatriz-ceo-mavy": "2107"
}

# Lista de prefixos e países
prefixos_telefone = [
    ("+55", "Brasil"),
    ("+1", "Estados Unidos"),
    ("+244", "Angola"),
    ("+27", "África do Sul"),
    ("+213", "Argélia"),
    ("+234", "Nigéria"),
    ("+258", "Moçambique"),
    ("+351", "Portugal"),
    ("+33", "França"),
    ("+44", "Reino Unido"),
    ("+49", "Alemanha"),
    ("+91", "Índia"),
    ("+81", "Japão"),
    ("+86", "China"),
    ("+7", "Rússia"),
    ("+54", "Argentina"),
    ("+598", "Uruguai"),
    ("+595", "Paraguai"),
    ("+56", "Chile"),
    ("+593", "Equador"),
    ("+57", "Colômbia"),
    ("+52", "México"),
]

# Janela principal
def abrir_interface():
    root = tk.Tk()
    root.title("Login Mavy Loja Online")
    root.geometry("600x450")
    root.configure(bg="#FFE2C4")

    def escolher_tipo(tipo):
        root.destroy()
        if tipo == "cliente":
            tela_login_cliente()
        else:
            tela_login_colaborador()

    tk.Label(root, text="Bem-vindo", font=("Arial", 32, "bold"), fg="#A50003", bg="#FFE2C4").pack(pady=(30, 10))
    tk.Label(root, text="Você é:", font=("Arial", 28), bg="#FFE2C4").pack(pady=10)
    tk.Button(root, text="Cliente", font=("Arial", 22), width=20, height=2,
              command=lambda: escolher_tipo("cliente")).pack(pady=15)
    tk.Button(root, text="Colaborador", font=("Arial", 22), bg="#A50003", fg="white", width=20, height=2,
              command=lambda: escolher_tipo("colaborador")).pack(pady=15)

    root.mainloop()


# Tela de login do cliente
def tela_login_cliente():
    cliente = tk.Tk()
    cliente.title("Login - Cliente")
    cliente.geometry("600x500")
    cliente.configure(bg="#FFE2C4")

    branco_frame = tk.Frame(cliente, bg="white", bd=0, relief="solid")
    branco_frame.place(relx=0.5, rely=0.5, anchor='center', width=550, height=400)

    # Label Email
    tk.Label(branco_frame, text="👤E-mail:", font=("Arial", 22), bg="white").grid(row=0, column=0, sticky="e", padx=20,
                                                                                pady=(40, 10))
    email_entry = tk.Entry(branco_frame, width=30, font=("Arial", 14), fg="gray")
    email_entry.grid(row=0, column=1, padx=20, pady=(40, 10))
    email_entry.insert(0, "Digite seu email")  # placeholder inicial

    # Evento para apagar o placeholder quando clicar
    def on_entry_click(event, entry, placeholder):
        if entry.get() == placeholder:
            entry.delete(0, "end")
            entry.config(fg="black")

    # Evento para voltar o placeholder se nada for digitado
    def on_focusout(event, entry, placeholder):
        if entry.get() == "":
            entry.insert(0, placeholder)
            entry.config(fg="gray")

    email_entry.bind("<FocusIn>", lambda event: on_entry_click(event, email_entry, "Digite seu email"))
    email_entry.bind("<FocusOut>", lambda event: on_focusout(event, email_entry, "Digite seu email"))

    # Label Senha
    tk.Label(branco_frame, text="✉Senha:", font=("Arial", 22), bg="white").grid(row=1, column=0, sticky="e", padx=20,
                                                                               pady=(0, 10))
    senha_entry = tk.Entry(branco_frame, width=30, font=("Arial", 14), fg="gray")
    senha_entry.grid(row=1, column=1, padx=20, pady=(0, 10))
    senha_entry.insert(0, "Digite sua senha")  # placeholder inicial

    # Mesmos eventos para senha
    senha_entry.bind("<FocusIn>", lambda event: on_entry_click(event, senha_entry, "Digite sua senha"))
    senha_entry.bind("<FocusOut>", lambda event: on_focusout(event, senha_entry, "Digite sua senha"))

    tk.Button(branco_frame, text="Entrar", font=("Arial", 18), width=20).grid(row=2, column=0, columnspan=2, pady=30)

    cliente.mainloop()

    def login():
        email = email_entry.get()
        senha = senha_entry.get()
        clientes = carregar_clientes()
        for cliente_info in clientes:
            if cliente_info["Email"] == email and cliente_info["Senha"] == senha:
                messagebox.showinfo("Login", "Login de cliente realizado com sucesso!")
                return
        messagebox.showerror("Erro", "Conta não existe.")

    tk.Button(branco_frame, text="Entrar", font=("Arial", 18), width=20, command=login).pack(pady=10)

    cliente.mainloop()

# Tela de cadastro do cliente
def tela_cadastro_cliente():
    cadastro = tk.Tk()
    cadastro.title("Cadastro de Cliente")
    cadastro.geometry("650x650")

    frame = tk.Frame(cadastro)
    frame.pack(pady=10)

    campos = {
        "Email": tk.StringVar(),
        "Nome": tk.StringVar(),
        "Sobrenome": tk.StringVar(),
        "CPF": tk.StringVar(),
        "Data de Nascimento": tk.StringVar(),
        "Telefone": tk.StringVar(),
        "Senha": tk.StringVar(),
        "Gênero": tk.StringVar()
    }

    for label, var in list(campos.items())[:5]:
        tk.Label(frame, text=f"{label}:", font=("Arial", 14)).pack(anchor='w')
        tk.Entry(frame, textvariable=var, width=40, font=("Arial", 12)).pack(pady=(0, 10))

    # Campo de telefone com prefixo
    tk.Label(frame, text="Telefone:", font=("Arial", 14)).pack(anchor='w')
    telefone_frame = tk.Frame(frame)
    telefone_frame.pack(pady=(0, 10))

    prefixo_var = tk.StringVar(value="+55")
    prefixo_menu = ttk.Combobox(telefone_frame, textvariable=prefixo_var, width=22, font=("Arial", 10))
    prefixo_menu['values'] = [f"{p} - {n}" for p, n in sorted(prefixos_telefone, key=lambda x: x[1])]
    prefixo_menu.pack(side='left', padx=(0, 5))

    telefone_entry = tk.Entry(telefone_frame, textvariable=campos["Telefone"], width=20, font=("Arial", 12))
    telefone_entry.pack(side='left')

    # Campo de gênero
    tk.Label(frame, text="Gênero:", font=("Arial", 14)).pack(anchor='w')
    genero_menu = ttk.Combobox(frame, textvariable=campos["Gênero"], font=("Arial", 12), width=40, state="readonly")
    genero_menu['values'] = ["Feminino", "Masculino", "Não listado", "Prefiro não informar"]
    genero_menu.pack(pady=(0, 10))

    # Senha
    tk.Label(frame, text="Senha:", font=("Arial", 14)).pack(anchor='w')
    tk.Entry(frame, textvariable=campos["Senha"], show="*", width=40, font=("Arial", 12)).pack(pady=(0, 10))

    def criar_conta():
        novo_cliente = {k: v.get() for k, v in campos.items()}
        novo_cliente["Telefone"] = prefixo_var.get().split(" - ")[0] + novo_cliente["Telefone"]
        clientes = carregar_clientes()

        for cliente in clientes:
            if (cliente["Email"] == novo_cliente["Email"] or
                cliente["CPF"] == novo_cliente["CPF"] or
                cliente["Telefone"] == novo_cliente["Telefone"]):
                messagebox.showerror("Erro", "Já existe um cliente com essas informações.")
                return

        clientes.append(novo_cliente)
        salvar_clientes(clientes)
        messagebox.showinfo("Sucesso", "Conta criada com sucesso!")
        cadastro.destroy()
        tela_login_cliente()

    tk.Button(cadastro, text="Criar conta", font=("Arial", 16), width=20, command=criar_conta).pack(pady=20)

    cadastro.mainloop()

# Tela de login do colaborador
def tela_login_colaborador():
    colaborador = tk.Tk()
    colaborador.title("Login - Colaborador")
    colaborador.geometry("600x450")

    frame = tk.Frame(colaborador)
    frame.pack(pady=30)

    tk.Label(frame, text="Usuário:", font=("Arial", 20)).pack(anchor='w')
    usuario_entry = tk.Entry(frame, width=35, font=("Arial", 18))
    usuario_entry.pack(pady=(0, 20))

    tk.Label(frame, text="Senha:", font=("Arial", 20)).pack(anchor='w')
    senha_entry = tk.Entry(frame, show="*", width=35, font=("Arial", 18))
    senha_entry.pack(pady=(0, 20))

    def login():
        usuario = usuario_entry.get()
        senha = senha_entry.get()
        if usuario in usuarios_colaboradores and usuarios_colaboradores[usuario] == senha:
            messagebox.showinfo("Login", "Login de colaborador realizado com sucesso!")
        else:
            messagebox.showerror("Erro", "Usuário ou senha inválidos.")

    tk.Button(colaborador, text="Entrar", font=("Arial", 20), width=20, height=2, command=login).pack(pady=20)

    colaborador.mainloop()

# Executar a interface
abrir_interface()
