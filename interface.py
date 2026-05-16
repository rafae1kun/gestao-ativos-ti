import customtkinter as ctk
from funcoes_ativos import (
    cadastrar_funcionario, cadastrar_ativo_completo, 
    listar_funcionarios, salvar_ou_atualizar_configuracao,
    deletar_ativo, deletar_funcionario
)
from analise import obter_relatorio_geral, exportar_relatorio_csv

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class AppAtivos(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sistema Avançado de Gestão de Ativos")
        self.geometry("950x680")

        self.titulo = ctk.CTkLabel(self, text="Controle Corporativo de Ativos TI", font=ctk.CTkFont(size=24, weight="bold"))
        self.titulo.pack(pady=15)

        self.mapa_funcionarios = {}

        self.tabview = ctk.CTkTabview(self, width=900, height=550)
        self.tabview.pack(padx=20, pady=5)
        
        self.tabview.add("1. Funcionários")
        self.tabview.add("2. Cadastrar Ativo")
        self.tabview.add("3. Hardware/Config")
        self.tabview.add("4. Relatório Geral")

        self.configurar_aba_funcionario()
        self.configurar_aba_cadastro_ativo()
        self.configurar_aba_hardware()
        self.configurar_aba_relatorio()

    def configurar_aba_funcionario(self):
        aba = self.tabview.tab("1. Funcionários")
        frame_form = ctk.CTkFrame(aba, fg_color="transparent")
        frame_form.pack(side="left", fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(frame_form, text="Cadastrar Novo Funcionário", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        ctk.CTkLabel(frame_form, text="Nome Completo:").pack(anchor="w", padx=10)
        self.entry_func_nome = ctk.CTkEntry(frame_form, width=250)
        self.entry_func_nome.pack(pady=5)

        ctk.CTkLabel(frame_form, text="CPF (apenas números):").pack(anchor="w", padx=10)
        self.entry_func_cpf = ctk.CTkEntry(frame_form, width=250, placeholder_text="Ex: 11122233344")
        self.entry_func_cpf.pack(pady=5)

        ctk.CTkLabel(frame_form, text="Endereço:").pack(anchor="w", padx=10)
        self.entry_func_end = ctk.CTkEntry(frame_form, width=250)
        self.entry_func_end.pack(pady=5)

        self.btn_salvar_func = ctk.CTkButton(frame_form, text="Salvar Funcionário", command=self.salvar_funcionario_interface)
        self.btn_salvar_func.pack(pady=15)
        self.lbl_status_func = ctk.CTkLabel(frame_form, text="")
        self.lbl_status_func.pack()

        frame_gerenciar = ctk.CTkFrame(aba)
        frame_gerenciar.pack(side="right", fill="both", expand=True, padx=20, pady=20)
        ctk.CTkLabel(frame_gerenciar, text="Remover Funcionário", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        ctk.CTkLabel(frame_gerenciar, text="ID do Funcionário:").pack(anchor="w", padx=20)
        self.entry_del_func_id = ctk.CTkEntry(frame_gerenciar, width=100, placeholder_text="Ex: 2")
        self.entry_del_func_id.pack(pady=5, anchor="w", padx=20)
        self.btn_del_func = ctk.CTkButton(frame_gerenciar, text="Deletar Funcionário", fg_color="red", hover_color="darkred", command=self.remover_funcionario_interface)
        self.btn_del_func.pack(pady=10, anchor="w", padx=20)

    def configurar_aba_cadastro_ativo(self):
        aba = self.tabview.tab("2. Cadastrar Ativo")
        ctk.CTkLabel(aba, text="Nome do Ativo:").grid(row=0, column=0, padx=20, pady=10, sticky="w")
        self.entry_nome = ctk.CTkEntry(aba, width=250)
        self.entry_nome.grid(row=0, column=1, padx=20, pady=10)

        ctk.CTkLabel(aba, text="Tipo:").grid(row=1, column=0, padx=20, pady=10, sticky="w")
        self.combo_tipo = ctk.CTkComboBox(aba, values=["Hardware", "Software"], width=250)
        self.combo_tipo.grid(row=1, column=1, padx=20, pady=10)

        ctk.CTkLabel(aba, text="Número de Série:").grid(row=2, column=0, padx=20, pady=10, sticky="w")
        self.entry_serie = ctk.CTkEntry(aba, width=250)
        self.entry_serie.grid(row=2, column=1, padx=20, pady=10)

        ctk.CTkLabel(aba, text="Valor de Custo (R$):").grid(row=3, column=0, padx=20, pady=10, sticky="w")
        self.entry_valor = ctk.CTkEntry(aba, width=250)
        self.entry_valor.grid(row=3, column=1, padx=20, pady=10)

        ctk.CTkLabel(aba, text="Responsável (Funcionário):").grid(row=4, column=0, padx=20, pady=10, sticky="w")
        self.combo_responsavel = ctk.CTkComboBox(aba, values=["Nenhum (Inativo/Disponível)"], width=250)
        self.combo_responsavel.grid(row=4, column=1, padx=20, pady=10)

        self.btn_salvar_ativo = ctk.CTkButton(aba, text="Gravar Ativo no Banco", command=self.salvar_ativo_interface)
        self.btn_salvar_ativo.grid(row=5, column=0, columnspan=2, pady=15)
        self.lbl_status_ativo = ctk.CTkLabel(aba, text="")
        self.lbl_status_ativo.grid(row=6, column=0, columnspan=2)
        self.atualizar_dropdown_funcionarios()

    def configurar_aba_hardware(self):
        aba = self.tabview.tab("3. Hardware/Config")
        ctk.CTkLabel(aba, text="Vincular/Editar Hardware", font=ctk.CTkFont(size=16, weight="bold")).grid(row=0, column=0, columnspan=2, pady=10)

        ctk.CTkLabel(aba, text="ID do Ativo Criado:").grid(row=1, column=0, padx=20, pady=8, sticky="w")
        self.entry_hw_id = ctk.CTkEntry(aba, width=100)
        self.entry_hw_id.grid(row=1, column=1, padx=20, pady=8, sticky="w")

        ctk.CTkLabel(aba, text="Tipo de Equipamento:").grid(row=2, column=0, padx=20, pady=8, sticky="w")
        self.combo_hw_tipo = ctk.CTkComboBox(aba, values=["Notebook", "Desktop", "Servidor"], width=200)
        self.combo_hw_tipo.grid(row=2, column=1, padx=20, pady=8, sticky="w")

        ctk.CTkLabel(aba, text="Processador:").grid(row=3, column=0, padx=20, pady=8, sticky="w")
        self.entry_hw_proc = ctk.CTkEntry(aba, width=200)
        self.entry_hw_proc.grid(row=3, column=1, padx=20, pady=8, sticky="w")

        ctk.CTkLabel(aba, text="Memória RAM:").grid(row=4, column=0, padx=20, pady=8, sticky="w")
        self.entry_hw_ram = ctk.CTkEntry(aba, width=200)
        self.entry_hw_ram.grid(row=4, column=1, padx=20, pady=8, sticky="w")

        ctk.CTkLabel(aba, text="Armazenamento (GB):").grid(row=5, column=0, padx=20, pady=8, sticky="w")
        self.entry_hw_storage = ctk.CTkEntry(aba, width=200)
        self.entry_hw_storage.grid(row=5, column=1, padx=20, pady=8, sticky="w")

        ctk.CTkLabel(aba, text="Tipo Armazenamento:").grid(row=6, column=0, padx=20, pady=8, sticky="w")
        self.combo_hw_st_tipo = ctk.CTkComboBox(aba, values=["SSD", "HDD", "NVMe"], width=200)
        self.combo_hw_st_tipo.grid(row=6, column=1, padx=20, pady=8, sticky="w")

        self.btn_salvar_hw = ctk.CTkButton(aba, text="Salvar Configuração", fg_color="purple", hover_color="darkpurple", command=self.salvar_hardware_interface)
        self.btn_salvar_hw.grid(row=7, column=0, columnspan=2, pady=15)
        self.lbl_status_hw = ctk.CTkLabel(aba, text="")
        self.lbl_status_hw.grid(row=8, column=0, columnspan=2)

    def configurar_aba_relatorio(self):
        aba = self.tabview.tab("4. Relatório Geral")
        frame_topo = ctk.CTkFrame(aba, fg_color="transparent")
        frame_topo.pack(pady=10, fill="x", padx=15)

        self.btn_atualizar = ctk.CTkButton(frame_topo, text="🔄 Atualizar Relatório", command=self.carregar_relatorio)
        self.btn_atualizar.pack(side="left", padx=5)

        # NOVO BOTÃO DE EXPORTAÇÃO INTEGRADO NA TELA
        self.btn_exportar = ctk.CTkButton(frame_topo, text="📊 Exportar Planilha", fg_color="green", hover_color="darkgreen", command=self.exportar_planilha_interface)
        self.btn_exportar.pack(side="left", padx=5)

        self.entry_del_ativo_id = ctk.CTkEntry(frame_topo, width=80, placeholder_text="ID Ativo")
        self.entry_del_ativo_id.pack(side="right", padx=5)

        self.btn_del_ativo = ctk.CTkButton(frame_topo, text="🗑️ Deletar Ativo", fg_color="red", hover_color="darkred", command=self.remover_ativo_interface)
        self.btn_del_ativo.pack(side="right", padx=5)

        self.txt_relatorio = ctk.CTkTextbox(aba, width=850, height=350, font=ctk.CTkFont(family="monospace", size=12))
        self.txt_relatorio.pack(padx=15, pady=5)

        self.lbl_status_relatorio = ctk.CTkLabel(aba, text="")
        self.lbl_status_relatorio.pack()

    def atualizar_dropdown_funcionarios(self):
        lista_db = listar_funcionarios()
        opcoes = ["Nenhum (Inativo/Disponível)"]
        self.mapa_funcionarios = {"Nenhum (Inativo/Disponível)": None}
        for f_id, f_nome in lista_db:
            texto_opcao = f"{f_nome} (ID: {f_id})"
            opcoes.append(texto_opcao)
            self.mapa_funcionarios[texto_opcao] = f_id
        self.combo_responsavel.configure(values=opcoes)
        self.combo_responsavel.set("Nenhum (Inativo/Disponível)")

    def salvar_funcionario_interface(self):
        nome = self.entry_func_nome.get()
        cpf = self.entry_func_cpf.get()
        end = self.entry_func_end.get()
        if not nome or not cpf or not end:
            self.lbl_status_func.configure(text="❌ Preencha todos os campos!", text_color="red")
            return
        f_id = cadastrar_funcionario(nome, cpf, end)
        if f_id:
            self.lbl_status_func.configure(text=f"✔️ Funcionário '{nome}' criado (ID: {f_id})!", text_color="green")
            self.entry_func_nome.delete(0, 'end')
            self.entry_func_cpf.delete(0, 'end')
            self.entry_func_end.delete(0, 'end')
            self.atualizar_dropdown_funcionarios()
        else:
            self.lbl_status_func.configure(text="❌ Erro ao cadastrar (CPF duplicado?).", text_color="red")

    def remover_funcionario_interface(self):
        id_str = self.entry_del_func_id.get()
        if not id_str: return
        try:
            f_id = int(id_str)
            if deletar_funcionario(f_id):
                self.lbl_status_func.configure(text=f"🗑️ Funcionário ID {f_id} removido!", text_color="orange")
                self.entry_del_func_id.delete(0, 'end')
                self.atualizar_dropdown_funcionarios()
            else:
                self.lbl_status_func.configure(text="❌ Funcionário não localizado.", text_color="red")
        except ValueError:
            self.lbl_status_func.configure(text="❌ ID inválido.", text_color="red")

    def salvar_ativo_interface(self):
        nome = self.entry_nome.get()
        tipo = self.combo_tipo.get()
        serie = self.entry_serie.get()
        valor_str = self.entry_valor.get()
        opcao_func = self.combo_responsavel.get()

        if not nome or not serie or not valor_str:
            self.lbl_status_ativo.configure(text="❌ Preencha os campos!", text_color="red")
            return
        try:
            valor = float(valor_str)
            f_id = self.mapa_funcionarios.get(opcao_func)
            cadastrar_ativo_completo(nome, tipo, serie, valor, "2026-05-15", funcionario_id=f_id)
            self.lbl_status_ativo.configure(text=f"✔️ Ativo '{nome}' salvo!", text_color="green")
            self.entry_nome.delete(0, 'end')
            self.entry_serie.delete(0, 'end')
            self.entry_valor.delete(0, 'end')
        except ValueError:
            self.lbl_status_ativo.configure(text="❌ Valor numérico inválido!", text_color="red")

    def remover_ativo_interface(self):
        id_str = self.entry_del_ativo_id.get()
        if not id_str: return
        try:
            a_id = int(id_str)
            if deletar_ativo(a_id):
                self.lbl_status_relatorio.configure(text=f"🗑️ Ativo ID {a_id} deletado!", text_color="orange")
                self.entry_del_ativo_id.delete(0, 'end')
                self.carregar_relatorio()
            else:
                self.lbl_status_relatorio.configure(text="❌ Ativo não localizado.", text_color="red")
        except ValueError:
            self.lbl_status_relatorio.configure(text="❌ ID inválido.", text_color="red")

    def salvar_hardware_interface(self):
        id_str = self.entry_hw_id.get()
        tipo = self.combo_hw_tipo.get()
        proc = self.entry_hw_proc.get()
        ram = self.entry_hw_ram.get()
        storage_str = self.entry_hw_storage.get()
        st_tipo = self.combo_hw_st_tipo.get()

        if not id_str or not proc or not ram or not storage_str:
            self.lbl_status_hw.configure(text="❌ Preencha os campos obrigatórios!", text_color="red")
            return
        try:
            ativo_id = int(id_str)
            storage = int(storage_str)
            if salvar_ou_atualizar_configuracao(ativo_id, tipo, proc, ram, storage, st_tipo, 15.6, "Integrado"):
                self.lbl_status_hw.configure(text="✔️ Especificações salvas!", text_color="green")
            else:
                self.lbl_status_hw.configure(text="❌ ID do ativo existe no banco?", text_color="red")
        except ValueError:
            self.lbl_status_hw.configure(text="❌ Verifique os campos numéricos.", text_color="red")

    def carregar_relatorio(self):
        df = obter_relatorio_geral()
        self.txt_relatorio.delete("0.0", "end")
        self.txt_relatorio.insert("0.0", df.to_string(index=False))

    def exportar_planilha_interface(self):
        # Dispara a função do Pandas e exibe o feedback na tela
        resultado_msg = exportar_relatorio_csv()
        self.lbl_status_relatorio.configure(text=resultado_msg, text_color="green" if "sucesso" in resultado_msg else "red")

if __name__ == "__main__":
    app = AppAtivos()
    app.mainloop()