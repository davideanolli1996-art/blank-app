import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
import streamlit as st
import numpy as np
import pandas as pd

# ==============================
# Configurazione pagina
# ==============================
st.set_page_config(page_title="Dimensionamento Cavi MT", layout="centered") 
st.title("🔌 Dimensionamento Cavi Media Tensione")

# ==============================
# DATABASE CAVI
# ==============================
cavi_directly_buried = [
    {"sezione": 50, "Iz_base": 152}, {"sezione": 70, "Iz_base": 186}, {"sezione": 95, "Iz_base": 221},
    {"sezione": 120, "Iz_base": 252}, {"sezione": 150, "Iz_base": 281}, {"sezione": 185, "Iz_base": 317},
    {"sezione": 240, "Iz_base": 367}, {"sezione": 300, "Iz_base": 414}, {"sezione": 400, "Iz_base": 470},
]

cavi_in_ducts = [
    {"sezione": 50, "Iz_base": 144}, {"sezione": 70, "Iz_base": 176}, {"sezione": 95, "Iz_base": 210},
    {"sezione": 120, "Iz_base": 240}, {"sezione": 150, "Iz_base": 267}, {"sezione": 185, "Iz_base": 303},
    {"sezione": 240, "Iz_base": 351}, {"sezione": 300, "Iz_base": 397}, {"sezione": 400, "Iz_base": 451},
]

# ==============================
# TABELLE FATTORI CORRETTIVI
# ==============================

fattori_profondita = {
    0.5: {"≤185": 1.04, "≥185": 1.06},
    0.6: {"≤185": 1.02, "≥185": 1.04},
    1.0: {"≤185": 0.98, "≥185": 0.97},
    1.25: {"≤185": 0.96, "≥185": 0.95},
    1.5: {"≤185": 0.95, "≥185": 0.93},
    1.75: {"≤185": 0.94, "≥185": 0.91},
    2.0: {"≤185": 0.93, "≥185": 0.90},
    2.5: {"≤185": 0.91, "≥185": 0.88},
    3.0: {"≤185": 0.90, "≥185": 0.86},
}

fattori_rho_direct = {
    16:{0.7:1.29,0.9:1.24,1:1.07,2:0.89,2.5:0.82,3:0.75},
    25:{0.7:1.30,0.9:1.25,1:1.08,2:0.89,2.5:0.81,3:0.75},
    35:{0.7:1.30,0.9:1.25,1:1.20,2:0.89,2.5:0.81,3:0.75},
    50:{0.7:1.32,0.9:1.26,1:1.16,2:0.89,2.5:0.81,3:0.74},
    70:{0.7:1.33,0.9:1.27,1:1.17,2:0.89,2.5:0.81,3:0.74},
    95:{0.7:1.34,0.9:1.28,1:1.22,2:0.89,2.5:0.80,3:0.74},
    120:{0.7:1.34,0.9:1.28,1:1.22,2:0.88,2.5:0.80,3:0.74},
    150:{0.7:1.35,0.9:1.28,1:1.23,2:0.88,2.5:0.80,3:0.74},
    185:{0.7:1.35,0.9:1.29,1:1.23,2:0.88,2.5:0.80,3:0.74},
    240:{0.7:1.36,0.9:1.29,1:1.23,2:0.88,2.5:0.80,3:0.73},
    300:{0.7:1.36,0.9:1.30,1:1.24,2:0.88,2.5:0.80,3:0.73},
    400:{0.7:1.37,0.9:1.30,1:1.24,2:0.88,2.5:0.79,3:0.73},
}

fattori_rho_duct = {
    16:{0.7:1.20,0.8:1.17,0.9:1.14,1:1.11,2:0.92,2.5:0.85,3:0.79},
    25:{0.7:1.21,0.8:1.17,0.9:1.14,1:1.12,2:0.91,2.5:0.85,3:0.79},
    35:{0.7:1.21,0.8:1.18,0.9:1.15,1:1.12,2:0.91,2.5:0.84,3:0.79},
    50:{0.7:1.21,0.8:1.18,0.9:1.15,1:1.12,2:0.91,2.5:0.84,3:0.78},
    70:{0.7:1.22,0.8:1.19,0.9:1.15,1:1.12,2:0.91,2.5:0.84,3:0.78},
    95:{0.7:1.23,0.8:1.19,0.9:1.16,1:1.13,2:0.91,2.5:0.84,3:0.78},
    120:{0.7:1.23,0.8:1.20,0.9:1.16,1:1.13,2:0.91,2.5:0.84,3:0.78},
    150:{0.7:1.24,0.8:1.20,0.9:1.16,1:1.13,2:0.91,2.5:0.83,3:0.78},
    185:{0.7:1.24,0.8:1.20,0.9:1.17,1:1.13,2:0.91,2.5:0.83,3:0.78},
    240:{0.7:1.25,0.8:1.21,0.9:1.17,1:1.14,2:0.90,2.5:0.83,3:0.77},
    300:{0.7:1.25,0.8:1.21,0.9:1.17,1:1.14,2:0.90,2.5:0.83,3:0.77},
    400:{0.7:1.25,0.8:1.21,0.9:1.17,1:1.14,2:0.90,2.5:0.83,3:0.77},
}

fattori_circuiti_direct = {
    3:{"touch":0.78,"200":0.83,"400":0.88,"600":0.90,"800":0.92},
    4:{"touch":0.60,"200":0.73,"400":0.79,"600":0.83,"800":0.86},
    5:{"touch":0.54,"200":0.68,"400":0.75,"600":0.80,"800":0.84},
    6:{"touch":0.46,"200":0.61,"400":0.72,"600":0.78,"800":0.82},
    7:{"touch":0.43,"200":0.58,"400":0.68,"600":0.75,"800":0.80},
    8:{"touch":0.41,"200":0.57,"400":0.67,"600":0.74},
    9:{"touch":0.39,"200":0.55,"400":0.66,"600":0.73},
    10:{"touch":0.37,"200":0.54,"400":0.65},
    11:{"touch":0.36,"200":0.53,"400":0.64},
    12:{"touch":0.35,"200":0.52,"400":0.64},
}

fattori_circuiti_duct = {
    2:{"touch":0.78,"200":0.85,"400":0.89,"600":0.91,"800":0.93},
    3:{"touch":0.66,"200":0.75,"400":0.81,"600":0.85,"800":0.88},
    4:{"touch":0.59,"200":0.70,"400":0.77,"600":0.82,"800":0.86},
    5:{"touch":0.55,"200":0.66,"400":0.74,"600":0.80,"800":0.84},
    6:{"touch":0.51,"200":0.64,"400":0.72,"600":0.78,"800":0.83},
    7:{"touch":0.48,"200":0.61,"400":0.71,"600":0.77,"800":0.82},
    8:{"touch":0.46,"200":0.60,"400":0.70,"600":0.76},
    9:{"touch":0.44,"200":0.58,"400":0.69,"600":0.76},
    10:{"touch":0.43,"200":0.57,"400":0.68},
    11:{"touch":0.42,"200":0.56,"400":0.67},
    12:{"touch":0.40,"200":0.55,"400":0.67},
}

# ==============================
# FUNZIONI DI CALCOLO
# ==============================
def K_profondita(h, sezione):
    h_key = min(fattori_profondita.keys(), key=lambda x: abs(x-h))
    return fattori_profondita[h_key]["≤185"] if sezione <= 185 else fattori_profondita[h_key]["≥185"]

def K_rho(sezione, rho, posa):
    tab = fattori_rho_direct if posa == "Interrato" else fattori_rho_duct
    rho_key = min(tab[sezione].keys(), key=lambda x: abs(x-rho))
    return tab[sezione][rho_key]

def K_circuiti(n, spacing, posa):
    tab = fattori_circuiti_direct if posa == "Interrato" else fattori_circuiti_duct
    # fallback numero circuiti più vicino
    n_key = min(tab.keys(), key=lambda x: abs(x - n))
    spacing_key = spacing if spacing in ["touch","200","400","600","800"] else "touch"
    return tab[n_key][spacing_key]

# ==============================
# INPUT UTENTE
# ==============================
col1, col2 = st.columns(2)

with col1:
    st.subheader("Parametri di progetto")
    L = st.number_input("Lunghezza linea [m]", min_value=1.0, value=1000.0)
    P = st.number_input("Potenza attiva [kW]", min_value=1.0, value=3300.0)
    V = st.number_input("Tensione nominale [kV]", min_value=1.0, value=30.0)
    cosphi = st.number_input("Fattore di potenza cosφ", min_value=0.1, max_value=1.0, value=1.0)
    posa = st.selectbox("Modalità di posa", ["Interrato", "Duct"])
    materiale = st.selectbox("Materiale cavo", ["Rame", "Alluminio"])
    spacing = st.selectbox("Distanza tra i cavi", ["touch","200","400","600","800"])

with col2:
    st.subheader("Parametri posa")
    profondita = st.number_input("Profondità posa [m]", min_value=0.5, value=0.8)
    rho = st.number_input("Resistività termica terreno [K·m/W]", min_value=0.5, value=1.0)
    # numero circuiti limitato a chiavi disponibili
    if posa == "Interrato":
        n_circuiti = st.number_input("Numero circuiti per trincea", min_value=3, max_value=12, value=3)
    else:
        n_circuiti = st.number_input("Numero circuiti per trincea", min_value=2, max_value=12, value=2)
    limite_dv = st.number_input("Limite caduta tensione [%]", min_value=0.5, value=1.0)

# ==============================
# Selezione cavi
# ==============================
cavi = cavi_directly_buried if posa == "Interrato" else cavi_in_ducts

# ==============================
# CALCOLO CORRENTE
# ==============================
V_v = V * 1000
P_w = P * 1000
I_corrente = P_w / (np.sqrt(3) * V_v * cosphi)
st.info(f"**Corrente calcolata automaticamente: {I_corrente:.2f} A**")

# ==============================
# TABELLE PARZIALI K
# ==============================
param_table = pd.DataFrame({
    "Parametro": ["Profondità posa [m]", "Numero circuiti", "Resistività terreno [K·m/W]", "Distanza tra cavi"],
    "Valore attuale": [profondita, n_circuiti, rho, spacing],
    "Effetto su K": [
        f"{K_profondita(profondita, 50):.3f}",
        f"{K_circuiti(n_circuiti, spacing, posa):.3f}",
        f"{K_rho(50, rho, posa):.3f}",
        "-"
    ]
})
st.subheader("💡 Impatto dei parametri sul coefficiente K")
st.table(param_table)

# ==============================
# CALCOLO SEZIONE MINIMA
# ==============================
rho_20 = 0.0180 if materiale == "Rame" else 0.0282
R90_factor = 1 + 0.004*(90-20)

soluzione = None
for cavo in cavi:
    sezione = cavo["sezione"]
    Iz_orig = cavo["Iz_base"]
    K_tot = K_profondita(profondita, sezione) * K_rho(sezione, rho, posa) * K_circuiti(n_circuiti, spacing, posa)
    Iz_corr = Iz_orig * K_tot
    R90 = (rho_20 * R90_factor) / sezione
    deltaV_perc = (np.sqrt(3) * I_corrente * R90 * L) / V_v * 100
    if Iz_corr >= I_corrente and deltaV_perc <= limite_dv:
        P_loss_kw = (I_corrente**2 * R90 * L) / 1000
        P_loss_perc = P_loss_kw / P * 100
        fattore_carico = I_corrente / Iz_orig
        soluzione = {
            "Sezione": sezione,
            "Portata_orig": Iz_orig,
            "Portata_corr": Iz_corr,
            "DeltaV_perc": deltaV_perc,
            "P_loss_kw": P_loss_kw,
            "P_loss_perc": P_loss_perc,
            "Fattore_carico": fattore_carico
        }
        break

# ==============================
# MOSTRA RISULTATI
# ==============================
st.subheader("📊 Risultati dimensionamento")
if soluzione:
    st.success("✅ Sezione minima selezionata")
    st.write(f"**Sezione:** {soluzione['Sezione']} mm²")
    st.write(f"**Materiale:** {materiale}")
    st.write(f"Corrente di progetto: {I_corrente:.2f} A")
    st.write(f"Portata originale: {soluzione['Portata_orig']:.1f} A")
    st.write(f"Portata corretta: {soluzione['Portata_corr']:.1f} A")
    st.write(f"Caduta tensione percentuale: {soluzione['DeltaV_perc']:.2f} %")
    st.write(f"Perdita potenza: {soluzione['P_loss_kw']:.2f} kW ({soluzione['P_loss_perc']:.2f} %)")
    st.write(f"Fattore di carico: {soluzione['Fattore_carico']:.2f}")

    # INFAGRAFICA FATT. DI CARICO
    st.subheader("📊 Fattore di carico")
    st.progress(min(soluzione['Fattore_carico'], 1.0))  # limita a 100%
    st.write(f"{soluzione['Fattore_carico']:.2f}")

else:
    st.error("❌ Nessuna sezione soddisfa i criteri di portata o caduta tensione")