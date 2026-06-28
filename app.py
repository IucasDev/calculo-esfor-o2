import streamlit as st
import math
import pandas as pd
import plotly.graph_objects as go

# ──────────────────────────────────────────────
# TABELAS DE DADOS (extraídas da planilha)
# ──────────────────────────────────────────────

# Tração AT convencional (cabo, vão) → daN
AT_TRACAO = {
    ("A50P",  10): 461, ("A50P",  15): 469, ("A50P",  20): 477, ("A50P",  25): 486,
    ("A50P",  30): 495, ("A50P",  35): 503, ("A50P",  40): 516, ("A50P",  45): 537,
    ("A50P",  50): 555, ("A50P",  55): 571, ("A50P",  60): 586, ("A50P",  65): 600,
    ("A50P",  70): 612, ("A50P",  75): 623, ("A50P",  80): 632,
    ("A70P",  10): 468, ("A70P",  15): 483, ("A70P",  20): 498, ("A70P",  25): 514,
    ("A70P",  30): 530, ("A70P",  35): 544, ("A70P",  40): 558, ("A70P",  45): 582,
    ("A70P",  50): 604, ("A70P",  55): 624, ("A70P",  60): 641, ("A70P",  65): 657,
    ("A70P",  70): 672, ("A70P",  75): 685, ("A70P",  80): 697,
    ("A120P", 10): 489, ("A120P", 15): 521, ("A120P", 20): 553, ("A120P", 25): 584,
    ("A120P", 30): 614, ("A120P", 35): 641, ("A120P", 40): 665, ("A120P", 45): 692,
    ("A120P", 50): 722, ("A120P", 55): 749, ("A120P", 60): 774, ("A120P", 65): 797,
    ("A120P", 70): 818, ("A120P", 75): 837, ("A120P", 80): 854,
    ("A180P", 10): 514, ("A180P", 15): 562, ("A180P", 20): 610, ("A180P", 25): 655,
    ("A180P", 30): 697, ("A180P", 35): 735, ("A180P", 40): 770, ("A180P", 45): 802,
    ("A180P", 50): 837, ("A180P", 55): 872, ("A180P", 60): 903, ("A180P", 65): 933,
    ("A180P", 70): 960, ("A180P", 75): 985, ("A180P", 80): 1008,
}

# Tração CAZ/CAW (cabo, vão em m de vão médio) → daN
CAZ_CAW_TRACAO = {
    ("CAZ 3,09",   50): 229, ("CAZ 3,09",  100): 256, ("CAZ 3,09",  150): 263,
    ("CAZ 3,09",  200): 282, ("CAZ 3,09",  300): 318, ("CAZ 3,09",  400): 349,
    ("CAZ 3,09",  500): 376, ("CAZ 3,09",  600): 400,
    ("CAZ 3x2,25", 50): 357, ("CAZ 3x2,25",100): 395, ("CAZ 3x2,25",150): 406,
    ("CAZ 3x2,25",200): 436, ("CAZ 3x2,25",300): 491, ("CAZ 3x2,25",400): 540,
    ("CAZ 3x2,25",500): 580, ("CAZ 3x2,25",600): 615,
    ("CAW 3,26",   50): 244, ("CAW 3,26",  100): 273, ("CAW 3,26",  150): 276,
    ("CAW 3,26",  200): 296, ("CAW 3,26",  300): 334, ("CAW 3,26",  400): 368,
    ("CAW 3,26",  500): 398, ("CAW 3,26",  600): 426,
    ("CAW 3x2,59", 50): 438, ("CAW 3x2,59",100): 492, ("CAW 3x2,59",150): 495,
    ("CAW 3x2,59",200): 524, ("CAW 3x2,59",300): 588, ("CAW 3x2,59",400): 645,
    ("CAW 3x2,59",500): 696, ("CAW 3x2,59",600): 741,
    ("CAA 04",     50): 217, ("CAA 04",    100): 269, ("CAA 04",    150): 313,
    ("CAA 04",    200): 324, ("CAA 04",    300): 324, ("CAA 04",    400): 324,
    ("CAA 04",    500): 324, ("CAA 04",    600): 324,
}

# BT Pré-reunido (cabo, vão) → daN
BT_PRE_REUNIDO = {
    ("PB35",  5): 4,  ("PB35", 10): 14, ("PB35", 15): 32, ("PB35", 20): 56,
    ("PB35", 25): 88, ("PB35", 30): 127,("PB35", 35): 172,("PB35", 40): 225,
    ("PB50",  5): 6,  ("PB50", 10): 24, ("PB50", 15): 51, ("PB50", 20): 91,
    ("PB50", 25): 142,("PB50", 30): 204,("PB50", 35): 278,("PB50", 40): 363,
    ("PB70",  5): 7,  ("PB70", 10): 30, ("PB70", 15): 67, ("PB70", 20): 119,
    ("PB70", 25): 186,("PB70", 30): 267,("PB70", 35): 364,("PB70", 40): 475,
    ("PB120", 5): 8,  ("PB120",10): 33, ("PB120",15): 74, ("PB120",20): 132,
    ("PB120",25): 206,("PB120",30): 296,("PB120",35): 403,("PB120",40): 527,
}

# Cabos convencionais (AT) tração fixa (col A:B da planilha)
CABO_PA_TRACAO = {
    "PA50": 311, "PA70": 375, "PA95": 469, "PA120": 527,
    "PA185": 683, "PA240": 795,
    "A02": 86,  "A04": 60,  "A20": 173, "A336": 436,
    "A40": 274, "A477": 619,"C02": 171, "C04": 107,
    "C06": 60,  "C120": 568,"C20": 342, "C25": 106,
    "C35": 155, "C40": 544, "C70": 296,
    "S04": 219, "S02": 347, "S20": 696, "S40": 1108,
    "S336": 1388,"S477": 2497,
    "A50P": 245,"A70P": 268,"A120P": 317,"A180P": 359,
    "A02P": 129,"A20P": 266,"A40P": 417,"A33P": 691,"A47P": 941,
}

# Rede protegida unitário (local+tensão+cabo) → tração
REDE_PROTEGIDA = {
    "URBANO15KVA50P": 240, "URBANO15KVA70P": 321, "URBANO15KVA120P": 510,
    "RURAL15KVA50P": 334,  "RURAL15KVA70P": 407,  "RURAL15KVA120P": 584,
    "URBANO36,2KVA70P": 426,"URBANO36,2KVA120P": 581,"RURAL36,2KVA70P": 524,
    "RURAL36,2KVA120P": 779,"URBANO15KVA185P": 400,"RURAL15KVA185P": 400,
    "RURAL>80m15KVA35P": 640,"RURAL>80m15KVA50P": 805,
    "RURAL>80m15KVA70P": 822,"RURAL>80m15KVA120P": 1312,
    "RURAL>80m15KVA185P": 1577,"RURAL>80m15KVA240P": 1584,
}

# Rede compacta (local+tensão+cabo) → tração
REDE_COMPACTA = {
    "URBANO15KVA35P": 405,  "URBANO15KVA50P": 516,  "URBANO15KVA70P": 468,
    "URBANO15KVA120P": 665, "URBANO15KVA185P": 643, "URBANO15KVA240P": 720,
    "RURAL15KVA35P": 872,   "RURAL15KVA50P": 1035,  "RURAL15KVA70P": 978,
    "RURAL15KVA120P": 1257, "RURAL15KVA185P": 1248, "RURAL15KVA240P": 1366,
    "URBANO36,2KVA70P": 640,"URBANO36,2KVA120P": 805,"URBANO36,2KVA185P": 822,
    "RURAL36,2KVA70P": 1312,"RURAL36,2KVA120P": 1577,"RURAL36,2KVA185P": 1584,
    "RURAL>80m15KVA35P": 945,"RURAL>80m15KVA50P": 1795,"RURAL>80m15KVA70P": 1067,
    "RURAL>80m15KVA120P": 1797,"RURAL>80m15KVA185P": 1375,"RURAL>80m15KVA240P": 1510,
}

# Capacidade dos postes (daN) - referência DIS-NOR-014
POSTES = {
    "200 daN": 200, "300 daN": 300, "400 daN": 400, "600 daN": 600,
    "800 daN": 800, "1000 daN": 1000, "1500 daN": 1500, "2000 daN": 2000,
}

ALTURAS_POSTE = [7, 8, 9, 10, 11, 12, 13, 14, 16, 18]

# ──────────────────────────────────────────────
# FUNÇÕES DE CÁLCULO
# ──────────────────────────────────────────────

def altura_util(h_poste: float) -> float:
    """Altura útil = H - 10% - 0.7m (plantar + sobra)"""
    return h_poste - h_poste * 0.1 - 0.7

def tracao_transformada(tracao: float, h_montagem: float, h_util: float) -> float:
    """Transforma a tração para o ponto de aplicação no topo do poste."""
    if h_util <= 0:
        return 0
    return tracao / h_util * h_montagem

def buscar_tracao_caz_caw(cabo: str, vao: int) -> float:
    """Busca a tração do cabo CAZ/CAW com interpolação para vãos intermediários."""
    vaos_disponiveis = sorted({v for (c, v) in CAZ_CAW_TRACAO if c == cabo})
    if not vaos_disponiveis:
        return 0
    # Clamp
    if vao <= vaos_disponiveis[0]:
        return CAZ_CAW_TRACAO.get((cabo, vaos_disponiveis[0]), 0)
    if vao >= vaos_disponiveis[-1]:
        return CAZ_CAW_TRACAO.get((cabo, vaos_disponiveis[-1]), 0)
    # Interpolação linear
    for i in range(len(vaos_disponiveis) - 1):
        v1, v2 = vaos_disponiveis[i], vaos_disponiveis[i + 1]
        if v1 <= vao <= v2:
            t1 = CAZ_CAW_TRACAO[(cabo, v1)]
            t2 = CAZ_CAW_TRACAO[(cabo, v2)]
            return t1 + (t2 - t1) * (vao - v1) / (v2 - v1)
    return 0

def buscar_tracao_at(cabo: str, vao: int) -> float:
    """Busca tração AT com interpolação."""
    vaos = sorted({v for (c, v) in AT_TRACAO if c == cabo})
    if not vaos:
        return 0
    if vao <= vaos[0]:
        return AT_TRACAO.get((cabo, vaos[0]), 0)
    if vao >= vaos[-1]:
        return AT_TRACAO.get((cabo, vaos[-1]), 0)
    for i in range(len(vaos) - 1):
        v1, v2 = vaos[i], vaos[i + 1]
        if v1 <= vao <= v2:
            t1 = AT_TRACAO[(cabo, v1)]
            t2 = AT_TRACAO[(cabo, v2)]
            return t1 + (t2 - t1) * (vao - v1) / (v2 - v1)
    return 0

def buscar_tracao_bt(cabo: str, vao: int) -> float:
    """Busca tração BT pré-reunido."""
    vaos = sorted({v for (c, v) in BT_PRE_REUNIDO if c == cabo})
    if not vaos:
        return 0
    if vao <= vaos[0]:
        return BT_PRE_REUNIDO.get((cabo, vaos[0]), 0)
    if vao >= vaos[-1]:
        return BT_PRE_REUNIDO.get((cabo, vaos[-1]), 0)
    for i in range(len(vaos) - 1):
        v1, v2 = vaos[i], vaos[i + 1]
        if v1 <= vao <= v2:
            t1 = BT_PRE_REUNIDO[(cabo, v1)]
            t2 = BT_PRE_REUNIDO[(cabo, v2)]
            return t1 + (t2 - t1) * (vao - v1) / (v2 - v1)
    return 0

def calcular_resultante(forcas: list[dict]) -> dict:
    """
    Calcula a resultante vetorial de todas as forças.
    Cada força: {'total_daN': float, 'angulo_graus': float, 'descricao': str}
    Retorna: {'Fx': float, 'Fy': float, 'resultante': float, 'angulo_resultante': float}
    """
    Fx = sum(f["total_daN"] * math.cos(math.radians(f["angulo_graus"])) for f in forcas)
    Fy = sum(f["total_daN"] * math.sin(math.radians(f["angulo_graus"])) for f in forcas)
    resultante = math.sqrt(Fx**2 + Fy**2)
    if resultante > 0:
        ang = math.degrees(math.acos(Fx / resultante))
        if Fy < 0:
            ang = 360 - ang
    else:
        ang = 0.0
    return {"Fx": Fx, "Fy": Fy, "resultante": resultante, "angulo_resultante": ang}


# ──────────────────────────────────────────────
# CONFIGURAÇÃO DA PÁGINA
# ──────────────────────────────────────────────

st.set_page_config(
    page_title="Cálculo de Esforços em Postes",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #1a3a5c 0%, #2e6da4 100%);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        color: white;
        margin-bottom: 1.5rem;
    }
    .result-box {
        background: #f0f4f8;
        border-left: 5px solid #2e6da4;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        margin: 0.5rem 0;
    }
    .ok-box {
        background: #e6f4ea;
        border-left: 5px solid #2e7d32;
        padding: 1rem 1.5rem;
        border-radius: 8px;
    }
    .nok-box {
        background: #fdecea;
        border-left: 5px solid #c62828;
        padding: 1rem 1.5rem;
        border-radius: 8px;
    }
    .section-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #1a3a5c;
        border-bottom: 2px solid #2e6da4;
        padding-bottom: 0.3rem;
        margin: 1.2rem 0 0.8rem 0;
    }
    div[data-testid="stMetricValue"] { font-size: 1.8rem !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h2 style="margin:0">⚡ Calculadora de Esforços em Postes</h2>
    <p style="margin:0.3rem 0 0 0; opacity:0.85">Baseada na planilha DIS-NOR-014 · Cálculo vetorial de esforços mecânicos</p>
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────
# SIDEBAR — DADOS DO POSTE
# ──────────────────────────────────────────────

with st.sidebar:
    st.markdown("## 🏗️ Dados do Poste")

    h_poste = st.selectbox(
        "Altura do poste (m)",
        options=ALTURAS_POSTE,
        index=ALTURAS_POSTE.index(12),
        key="h_poste",
    )
    h_util = altura_util(h_poste)
    st.caption(f"📐 Altura útil calculada: **{h_util:.2f} m**")

    st.markdown("---")
    st.markdown("## 📐 Ângulo de Derivação")

    tem_derivacao = st.toggle("Este é um poste de derivação?", value=False)

    angulo_resultante_forca = 0.0
    if tem_derivacao:
        tipo_derivacao = st.radio(
            "Tipo de derivação",
            ["Mesmo cabo nos dois lados", "Cabos diferentes"],
            horizontal=False,
        )
        angulo_graus = st.slider(
            "Ângulo de deflexão (°)",
            min_value=1, max_value=90, value=30,
            help="Ângulo entre os dois alinhamentos do cabo"
        )

    st.markdown("---")
    st.markdown("## 🔩 Capacidade do Poste")
    poste_sel = st.selectbox(
        "Classe do poste",
        options=list(POSTES.keys()),
        index=3,
    )
    cap_poste = POSTES[poste_sel]


# ──────────────────────────────────────────────
# LAYOUT PRINCIPAL — CABOS
# ──────────────────────────────────────────────

col_at, col_bt, col_tel = st.columns(3)

forcas: list[dict] = []

# ─── AT CONVENCIONAL ───────────────────────────
with col_at:
    st.markdown('<div class="section-title">🔴 AT Convencional (Média Tensão)</div>', unsafe_allow_html=True)

    usa_at = st.toggle("Incluir AT Convencional", value=True, key="usa_at")
    if usa_at:
        local_at = st.selectbox("Local", ["RURAL", "URBANO", "RURAL > 80m"], key="local_at")
        tensao_at = st.selectbox("Tensão", ["15KV", "36,2KV"], key="tensao_at")
        tipo_at = st.selectbox(
            "Tipo de rede AT",
            ["Cabo nu (A50P/A70P/A120P/A180P)", "Rede Protegida", "Rede Compacta"],
            key="tipo_at",
        )

        h_at = st.number_input("Altura de instalação (m)", 1.0, float(h_poste), value=min(10.5, float(h_poste)), step=0.5, key="h_at")

        if tipo_at == "Cabo nu (A50P/A70P/A120P/A180P)":
            cabo_at = st.selectbox("Cabo AT", ["A50P", "A70P", "A120P", "A180P"], key="cabo_at")
            vao_at = st.number_input("Vão médio (m)", 10, 80, value=40, step=5, key="vao_at")
            t_at = buscar_tracao_at(cabo_at, int(vao_at))
            if tem_derivacao:
                if tipo_derivacao == "Mesmo cabo nos dois lados":
                    # Força resultante = 2T × sen(α/2)
                    f_total = 2 * t_at * math.sin(math.radians(angulo_graus / 2))
                    ang_for = 90.0
                else:
                    vao_at2 = st.number_input("Vão do outro lado (m)", 10, 80, value=40, step=5, key="vao_at2")
                    cabo_at2 = st.selectbox("Cabo AT (outro lado)", ["A50P", "A70P", "A120P", "A180P"], key="cabo_at2", index=0)
                    t_at2 = buscar_tracao_at(cabo_at2, int(vao_at2))
                    # Resultante geométrica
                    f_total = math.sqrt(t_at**2 + t_at2**2 - 2*t_at*t_at2*math.cos(math.radians(180 - angulo_graus)))
                    ang_for = 90.0
            else:
                f_total = t_at
                ang_for = 0.0

            t_transf = tracao_transformada(f_total, h_at, h_util)
            forcas.append({"descricao": f"AT {cabo_at} vão {vao_at}m", "total_daN": f_total,
                           "transf_daN": t_transf, "angulo_graus": ang_for, "altura": h_at})

        elif tipo_at == "Rede Protegida":
            chave = f"{local_at}{tensao_at}{cabo_at if 'cabo_at' in st.session_state else 'A70P'}"
            cabos_prot = [c for (l, t, c) in [(k[:len(local_at)], None, None) for k in REDE_PROTEGIDA] if c]
            cabo_p = st.selectbox("Cabo protegido", ["A50P","A70P","A120P","A185P","A240P","A35P"], key="cabo_prot")
            chave = f"{local_at}{tensao_at}{cabo_p}"
            t_prot = REDE_PROTEGIDA.get(chave, 0)
            if tem_derivacao:
                f_total = 2 * t_prot * math.sin(math.radians(angulo_graus / 2))
            else:
                f_total = t_prot
            t_transf = tracao_transformada(f_total, h_at, h_util)
            forcas.append({"descricao": f"AT Protegida {cabo_p}", "total_daN": f_total,
                           "transf_daN": t_transf, "angulo_graus": 0.0, "altura": h_at})

        else:  # Rede Compacta
            cabo_c = st.selectbox("Cabo compacto", ["A35P","A50P","A70P","A120P","A185P","A240P"], key="cabo_comp")
            chave = f"{local_at}{tensao_at}{cabo_c}"
            t_comp = REDE_COMPACTA.get(chave, 0)
            if tem_derivacao:
                f_total = 2 * t_comp * math.sin(math.radians(angulo_graus / 2))
            else:
                f_total = t_comp
            t_transf = tracao_transformada(f_total, h_at, h_util)
            forcas.append({"descricao": f"AT Compacta {cabo_c}", "total_daN": f_total,
                           "transf_daN": t_transf, "angulo_graus": 0.0, "altura": h_at})

        if forcas:
            f = forcas[-1]
            st.caption(f"Tração: **{f['total_daN']:.0f} daN** → Transf.: **{f['transf_daN']:.1f} daN**")

# ─── BT PRÉ-REUNIDO / CAZ-CAW ─────────────────
with col_bt:
    st.markdown('<div class="section-title">🟡 BT / CAZ / CAW</div>', unsafe_allow_html=True)

    # BT pré-reunido
    usa_bt = st.toggle("Incluir BT Pré-reunido", value=False, key="usa_bt")
    if usa_bt:
        cabo_bt = st.selectbox("Cabo BT", ["PB35","PB50","PB70","PB120"], key="cabo_bt")
        vao_bt = st.select_slider("Vão BT (m)", options=[5,10,15,20,25,30,35,40], value=20, key="vao_bt")
        h_bt = st.number_input("Altura BT (m)", 1.0, float(h_poste), value=min(6.5, float(h_poste)), step=0.5, key="h_bt")
        t_bt = buscar_tracao_bt(cabo_bt, vao_bt)
        if tem_derivacao:
            f_bt = 2 * t_bt * math.sin(math.radians(angulo_graus / 2))
        else:
            f_bt = t_bt
        t_bt_transf = tracao_transformada(f_bt, h_bt, h_util)
        forcas.append({"descricao": f"BT {cabo_bt} vão {vao_bt}m", "total_daN": f_bt,
                       "transf_daN": t_bt_transf, "angulo_graus": 0.0, "altura": h_bt})
        st.caption(f"Tração: **{f_bt:.0f} daN** → Transf.: **{t_bt_transf:.1f} daN**")

    st.markdown("---")

    # CAZ/CAW
    usa_caz = st.toggle("Incluir CAZ / CAW", value=False, key="usa_caz")
    if usa_caz:
        cabos_caz = list({c for (c, v) in CAZ_CAW_TRACAO})
        cabo_caz = st.selectbox("Cabo CAZ/CAW", sorted(cabos_caz), key="cabo_caz")
        n_caz = st.number_input("Qtd de cabos", 1, 6, value=1, key="n_caz")
        vao_caz = st.select_slider("Vão CAZ/CAW (m)", options=[50,100,150,200,300,400,500,600], value=100, key="vao_caz")
        h_caz = st.number_input("Altura CAZ/CAW (m)", 1.0, float(h_poste), value=min(7.0, float(h_poste)), step=0.5, key="h_caz")
        t_caz_unit = buscar_tracao_caz_caw(cabo_caz, vao_caz)
        if tem_derivacao:
            f_caz = 2 * t_caz_unit * n_caz * math.sin(math.radians(angulo_graus / 2))
        else:
            f_caz = t_caz_unit * n_caz
        t_caz_transf = tracao_transformada(f_caz, h_caz, h_util)
        forcas.append({"descricao": f"{cabo_caz} × {n_caz} vão {vao_caz}m", "total_daN": f_caz,
                       "transf_daN": t_caz_transf, "angulo_graus": 0.0, "altura": h_caz})
        st.caption(f"Tração unitária: **{t_caz_unit:.0f} daN** × {n_caz} → Transf.: **{t_caz_transf:.1f} daN**")

# ─── TELEFONIA / OUTROS ────────────────────────
with col_tel:
    st.markdown('<div class="section-title">🔵 Telefonia / Outros</div>', unsafe_allow_html=True)

    usa_tel = st.toggle("Incluir cabos de telefonia", value=False, key="usa_tel")
    if usa_tel:
        for i in range(1, 3):
            st.markdown(f"**Cabo de tel. {i}**")
            col_a, col_b = st.columns(2)
            with col_a:
                h_tel = st.number_input(f"Altura (m)", 1.0, float(h_poste), value=min(5.0+i, float(h_poste)), step=0.5, key=f"h_tel{i}")
            with col_b:
                t_tel = st.number_input(f"Tração (daN)", 0.0, 5000.0, value=0.0, step=10.0, key=f"t_tel{i}")
            if t_tel > 0:
                if tem_derivacao:
                    f_t = 2 * t_tel * math.sin(math.radians(angulo_graus / 2))
                else:
                    f_t = t_tel
                t_tel_transf = tracao_transformada(f_t, h_tel, h_util)
                forcas.append({"descricao": f"Telefonia {i}", "total_daN": f_t,
                               "transf_daN": t_tel_transf, "angulo_graus": 0.0, "altura": h_tel})

    st.markdown("---")
    usa_outro = st.toggle("Outro cabo / carga", value=False, key="usa_outro")
    if usa_outro:
        desc_out = st.text_input("Descrição", value="Outro", key="desc_outro")
        h_out = st.number_input("Altura (m)", 1.0, float(h_poste), value=min(5.0, float(h_poste)), step=0.5, key="h_outro")
        t_out = st.number_input("Tração (daN)", 0.0, 5000.0, value=0.0, step=10.0, key="t_outro")
        if t_out > 0:
            if tem_derivacao:
                f_o = 2 * t_out * math.sin(math.radians(angulo_graus / 2))
            else:
                f_o = t_out
            t_out_transf = tracao_transformada(f_o, h_out, h_util)
            forcas.append({"descricao": desc_out, "total_daN": f_o,
                           "transf_daN": t_out_transf, "angulo_graus": 0.0, "altura": h_out})

# ──────────────────────────────────────────────
# CÁLCULO E RESULTADO
# ──────────────────────────────────────────────

st.markdown("---")
st.markdown("## 📊 Resultado do Cálculo")

if not forcas:
    st.info("⬆️ Ative pelo menos um tipo de cabo nas colunas acima para calcular.")
    st.stop()

# Esforço total no topo do poste (soma das trações transformadas)
esforco_total = sum(f["transf_daN"] for f in forcas)

# Resultante vetorial
res = calcular_resultante(
    [{"total_daN": f["transf_daN"], "angulo_graus": f["angulo_graus"]} for f in forcas]
)
resultante_final = res["resultante"]

aprovado = resultante_final <= cap_poste

# KPIs
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("Esforço resultante", f"{resultante_final:.1f} daN")
with c2:
    st.metric("Capacidade do poste", f"{cap_poste} daN")
with c3:
    utilizacao = resultante_final / cap_poste * 100
    st.metric("Utilização", f"{utilizacao:.1f}%", delta=f"{utilizacao - 100:.1f}%" if utilizacao > 100 else None,
              delta_color="inverse")
with c4:
    st.metric("Ângulo resultante", f"{res['angulo_resultante']:.1f}°")

# Veredicto
if aprovado:
    st.markdown(f"""
    <div class="ok-box">
        <h3 style="color:#2e7d32;margin:0">✅ POSTE ADEQUADO</h3>
        <p style="margin:0.4rem 0 0 0">O poste de <strong>{poste_sel}</strong> suporta o esforço calculado de
        <strong>{resultante_final:.1f} daN</strong> com folga de
        <strong>{cap_poste - resultante_final:.1f} daN</strong> ({100 - utilizacao:.1f}%).</p>
    </div>
    """, unsafe_allow_html=True)
else:
    # Sugerir poste adequado
    poste_sugerido = next((k for k, v in sorted(POSTES.items(), key=lambda x: x[1]) if v >= resultante_final), None)
    st.markdown(f"""
    <div class="nok-box">
        <h3 style="color:#c62828;margin:0">❌ POSTE INSUFICIENTE</h3>
        <p style="margin:0.4rem 0 0 0">O esforço de <strong>{resultante_final:.1f} daN</strong> supera a capacidade
        de <strong>{cap_poste} daN</strong> do poste selecionado.<br>
        💡 <strong>Poste mínimo recomendado: {poste_sugerido or "Verificar"}</strong></p>
    </div>
    """, unsafe_allow_html=True)

# ─── TABELA DETALHADA ─────────────────────────
st.markdown("### 📋 Detalhamento por Cabo")

rows = []
for f in forcas:
    rows.append({
        "Descrição": f["descricao"],
        "Altura (m)": f["altura"],
        "Tração (daN)": round(f["total_daN"], 1),
        "Tração Transf. (daN)": round(f["transf_daN"], 1),
        "Ângulo (°)": f["angulo_graus"],
    })
df = pd.DataFrame(rows)
df.loc[len(df)] = {"Descrição": "🔷 TOTAL / RESULTANTE", "Altura (m)": "—",
                   "Tração (daN)": round(sum(f["total_daN"] for f in forcas), 1),
                   "Tração Transf. (daN)": round(resultante_final, 1),
                   "Ângulo (°)": round(res["angulo_resultante"], 1)}
st.dataframe(df, use_container_width=True, hide_index=True)

# ─── GRÁFICO DE BARRAS ────────────────────────
st.markdown("### 📈 Esforços por Componente")

nomes = [f["descricao"] for f in forcas] + ["RESULTANTE"]
valores = [f["transf_daN"] for f in forcas] + [resultante_final]
cores = ["#2e6da4"] * len(forcas) + ["#e65100"]

fig = go.Figure()
fig.add_trace(go.Bar(
    x=nomes, y=valores, marker_color=cores,
    text=[f"{v:.1f}" for v in valores], textposition="outside",
))
fig.add_hline(y=cap_poste, line_dash="dash", line_color="red",
              annotation_text=f"Cap. poste: {cap_poste} daN", annotation_position="top right")
fig.update_layout(
    yaxis_title="Esforço transformado (daN)",
    plot_bgcolor="white", paper_bgcolor="white",
    height=360, margin=dict(t=30, b=20),
    showlegend=False,
)
fig.update_yaxes(gridcolor="#e0e0e0")
st.plotly_chart(fig, use_container_width=True)

# ─── DIAGRAMA DO POSTE ────────────────────────
st.markdown("### 🏗️ Diagrama do Poste")

fig2 = go.Figure()
# Poste
fig2.add_trace(go.Scatter(x=[0, 0], y=[0, h_poste],
    mode="lines", line=dict(color="#5d4037", width=8), name="Poste"))
# Cabos
colors_cab = ["#e53935","#fb8c00","#43a047","#1e88e5","#8e24aa","#00acc1"]
for i, f in enumerate(forcas):
    c = colors_cab[i % len(colors_cab)]
    fig2.add_trace(go.Scatter(
        x=[-1.5, 0], y=[f["altura"], f["altura"]],
        mode="lines+markers", line=dict(color=c, width=3, dash="dash"),
        marker=dict(size=8, symbol="arrow-right", color=c),
        name=f"{f['descricao']} ({f['total_daN']:.0f} daN)",
    ))
    fig2.add_annotation(x=-1.6, y=f["altura"],
        text=f"{f['descricao']}<br>{f['total_daN']:.0f} daN",
        showarrow=False, xanchor="right", font=dict(size=10, color=c))

fig2.update_layout(
    xaxis=dict(range=[-6, 4], showgrid=False, zeroline=False, visible=False),
    yaxis=dict(range=[-0.5, h_poste + 1], title="Altura (m)", gridcolor="#eeeeee"),
    plot_bgcolor="white", paper_bgcolor="white",
    height=420, showlegend=True,
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
)
st.plotly_chart(fig2, use_container_width=True)

# ─── RODAPÉ ───────────────────────────────────
st.markdown("---")
st.caption("📐 Calculadora baseada na planilha DIS-NOR-014 | Cálculo conforme NBR 8458 | Valores de tração conforme tabelas normativas")
