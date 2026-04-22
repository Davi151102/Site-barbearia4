import streamlit as st
from datetime import datetime, date

# Configuração da página
st.set_page_config(page_title="BARGEND - Sistema de Agendamento", page_icon="✂️")

# --- INICIALIZAÇÃO DO ESTOQUE (Simulado) ---
if 'estoque' not in st.session_state:
    st.session_state.estoque = {
        "Pomada Modeladora": 10,
        "Creme de Barbear": 5,
        "Shampoo para Barba": 8,
        "Óleo para Barba": 3
    }

# --- ESTILIZAÇÃO ---
st.markdown("""
    <style>
    .main { background-color: #0E1117; color: white; }
    .stButton>button { width: 100%; border-radius: 8px; background-color: #EAB308; color: black; font-weight: bold; }
    .stTextInput>div>div>input { background-color: #1E1E1E; color: white; }
    </style>
    """, unsafe_allow_html=True)

# --- DADOS DO SISTEMA ---
TELEFONE_CONTATO = "5531991927401"

UNIDADES = {
    "Unidade 1 - Bairro Ipê (Rua Herculano Soares, 657)": ["Thailo", "Jefferson", "Junior"],
    "Unidade 2 - Bairro Boa Vista (Rua Elvira Augusta, 203)": ["Davi", "Cabral"]
}

SERVICOS = {
    "Corte Simples": 40.00,
    "Degradê": 50.00,
    "Barba": 30.00,
    "Combo": 75.00
}

# --- MENU LATERAL (Navegação) ---
menu = st.sidebar.selectbox("Ir para:", ["Agendamento", "Loja de Produtos", "Área do Desenvolvedor (ADM)"])

# ---------------------------------------------------------
# INTERFACE DE AGENDAMENTO
# ---------------------------------------------------------
if menu == "Agendamento":
    st.title("✂️ BARGEND")
    st.subheader("Agendamento Online")

    unidade_sel = st.selectbox("Selecione a Unidade", list(UNIDADES.keys()))
    barbeiro_sel = st.selectbox("Selecione o Barbeiro", UNIDADES[unidade_sel])
    servico_sel = st.selectbox("Selecione o Serviço", list(SERVICOS.keys()))
    
    col1, col2 = st.columns(2)
    data_sel = col1.date_input("Data", min_value=date.today())
    hora_sel = col2.selectbox("Hora", ["09:00", "10:00", "11:00", "14:00", "15:00", "16:00", "17:00"])

    nome = st.text_input("Seu Nome")
    
    if st.button("FINALIZAR AGENDAMENTO"):
        if nome:
            resumo = f"*BARGEND - NOVO AGENDAMENTO*\n\n" \
                     f"📍 Unidade: {unidade_sel}\n" \
                     f"🧔 Barbeiro: {barbeiro_sel}\n" \
                     f"✂️ Serviço: {servico_sel}\n" \
                     f"📅 Data: {data_sel.strftime('%d/%m/%Y')}\n" \
                     f"⏰ Hora: {hora_sel}\n" \
                     f"👤 Cliente: {nome}"
            
            st.success("Agendamento solicitado!")
            link = f"https://wa.me/{TELEFONE_CONTATO}?text={resumo.replace(' ', '%20')}"
            st.markdown(f"[Confirmar via WhatsApp]({link})")
        else:
            st.error("Por favor, digite seu nome.")

# ---------------------------------------------------------
# INTERFACE DA LOJA
# ---------------------------------------------------------
elif menu == "Loja de Produtos":
    st.title("🛍️ Nossa Loja")
    st.write("Produtos exclusivos para sua barba e cabelo.")

    for produto, qtd in st.session_state.estoque.items():
        col_p, col_b = st.columns([3, 1])
        if qtd > 0:
            col_p.write(f"**{produto}** (Em estoque: {qtd})")
            if col_b.button(f"Comprar {produto.split()[0]}", key=produto):
                st.session_state.estoque[produto] -= 1
                
                # Aviso de estoque baixo
                if st.session_state.estoque[produto] <= 2:
                    msg_aviso = f"ALERTA: Estoque baixo de {produto} (Apenas {st.session_state.estoque[produto]} restantes)!"
                    st.warning(msg_aviso)
                
                resumo_venda = f"*BARGEND - COMPRA DE PRODUTO*\n\nProduto: {produto}\nStatus: Saída de estoque efetuada."
                link_venda = f"https://wa.me/{TELEFONE_CONTATO}?text={resumo_venda.replace(' ', '%20')}"
                st.success(f"Você comprou {produto}!")
                st.markdown(f"[Enviar comprovante de compra]({link_venda})")
        else:
            col_p.write(f"~~{produto}~~ (ESGOTADO)")

# ---------------------------------------------------------
# ÁREA DO DESENVOLVEDOR (ADM)
# ---------------------------------------------------------
elif menu == "Área do Desenvolvedor (ADM)":
    st.title("⚙️ Painel do Desenvolvedor")
    
    # Login Simples
    senha = st.text_input("Senha de Acesso", type="password")
    if senha == "admin123":
        st.success("Acesso Liberado")
        
        st.subheader("📦 Gerenciamento de Estoque")
        for produto, qtd in st.session_state.estoque.items():
            nova_qtd = st.number_input(f"Ajustar {produto}", value=qtd, min_value=0)
            st.session_state.estoque[produto] = nova_qtd
        
        st.subheader("📊 Resumo do Sistema")
        st.write(f"Total de Unidades: {len(UNIDADES)}")
        st.write(f"WhatsApp de Contato: {TELEFONE_CONTATO}")
        
        if any(q <= 2 for q in st.session_state.estoque.values()):
            st.error("⚠️ ATENÇÃO: Existem produtos com estoque crítico!")
            
    elif senha != "":
        st.error("Senha incorreta.")
