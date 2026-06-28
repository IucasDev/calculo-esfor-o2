# ⚡ Calculadora de Esforços em Postes

Aplicativo web para cálculo de esforços mecânicos em postes de distribuição elétrica, baseado na planilha **DIS-NOR-014**.

## 🚀 Acesse online

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://seu-app.streamlit.app)

## 📋 Funcionalidades

- Seleção da **altura do poste** (7m a 18m)
- Cálculo da **altura útil** automático (H − 10% − 0,7m)
- Configuração de **derivação** (mesmo cabo ou cabos diferentes)
- Cabos suportados:
  - **AT Convencional** (A50P, A70P, A120P, A180P) com tabela de tração × vão
  - **Rede Protegida** (urbano/rural, 15kV/36,2kV)
  - **Rede Compacta** (urbano/rural, 15kV/36,2kV)
  - **BT Pré-reunido** (PB35, PB50, PB70, PB120)
  - **CAZ / CAW** (3,09 / 3×2,25 / 3,26 / 3×2,59 / CAA 04)
  - **Telefonia** e outros cabos com tração manual
- **Tração transformada** para o ponto de aplicação no topo do poste
- **Resultante vetorial** considerando ângulos
- **Diagrama visual** do poste com todos os cabos
- **Indicação automática** do poste mínimo adequado

## 🛠️ Como rodar localmente

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/calculo-esforco-postes.git
cd calculo-esforco-postes

# Instale as dependências
pip install -r requirements.txt

# Execute o app
streamlit run app.py
```

## 📦 Deploy no Streamlit Cloud

1. Suba o repositório no GitHub
2. Acesse [share.streamlit.io](https://share.streamlit.io)
3. Conecte com sua conta GitHub
4. Selecione o repositório e o arquivo `app.py`
5. Clique em **Deploy**

## 📐 Metodologia de Cálculo

1. **Altura útil** = H_poste − 10% × H_poste − 0,70m
2. **Tração transformada** = T_cabo × H_montagem / H_útil
3. **Derivação** (mesmo cabo): F = 2 × T × sen(α/2)
4. **Derivação** (cabos diferentes): F = √(T₁² + T₂² − 2T₁T₂ × cos(180°−α))
5. **Resultante vetorial** = √(ΣFx² + ΣFy²)

## 📊 Fontes de Dados

- Tabelas de tração: **DIS-NOR-014** (Atualização 2024)
- Tensões de projeto conforme **NBR 8458**

## 📁 Estrutura do Projeto

```
calculo-esforco-postes/
├── app.py              # Aplicativo principal Streamlit
├── requirements.txt    # Dependências Python
└── README.md           # Este arquivo
```
