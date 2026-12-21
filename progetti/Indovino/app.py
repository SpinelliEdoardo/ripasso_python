import random
import streamlit as st

st.set_page_config(page_title="Il Gioco dell'Enigmista", page_icon="🧩")

def inizializza_gioco():
    st.session_state.numero_segreto = random.randint(1, 100)
    st.session_state.vite = 5
    st.session_state.aiuti = 2
    st.session_state.aiuto_1_usato = False
    st.session_state.aiuto_2_usato = False
    st.session_state.messaggio = ""
    st.session_state.tipo_messaggio = "info"
    st.session_state.game_over = False
    st.session_state.vittoria = False
    st.session_state.indizi = []

# Inizializza lo stato alla prima apertura
if "numero_segreto" not in st.session_state:
    inizializza_gioco()

# --- Titolo e Istruzioni ---
st.title("🧩 Il Gioco dell'Enigmista")
st.write(
    "Il tuo obiettivo oggi è indovinare il numero da me scelto (tra **1 e 100**). "
    "Hai a disposizione **5 vite**: ogni volta che sbaglierai ti verrà tolta una vita. "
    "Se non sei in grado, puoi usare i tuoi **2 aiuti**."
)

# --- Barra di stato (Vite e Aiuti) ---
col_vite, col_aiuti = st.columns(2)
with col_vite:
    st.metric("Vite rimaste", f"{st.session_state.vite} ❤️")
with col_aiuti:
    st.metric("Aiuti rimasti", f"{st.session_state.aiuti} 💡")

st.divider()

# --- Sezione Indizi / Aiuti ---
if not st.session_state.game_over:
    st.subheader("Hai bisogno di un aiuto?")
    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "Aiuto 1: Pari o Dispari",
            disabled=st.session_state.aiuto_1_usato or st.session_state.aiuti == 0,
            use_container_width=True,
        ):
            tipo = "pari" if st.session_state.numero_segreto % 2 == 0 else "dispari"
            st.session_state.indizi.append(f"**Aiuto 1:** Il numero è **{tipo}**.")
            st.session_state.aiuto_1_usato = True
            st.session_state.aiuti -= 1
            st.rerun()

    with col2:
        if st.button(
            "Aiuto 2: Decina",
            disabled=st.session_state.aiuto_2_usato or st.session_state.aiuti == 0,
            use_container_width=True,
        ):
            minimo = ((st.session_state.numero_segreto - 1) // 10) * 10 + 1
            massimo = min(minimo + 9, 100)
            st.session_state.indizi.append(
                f"**Aiuto 2:** Il numero si trova tra **{minimo} e {massimo}**."
            )
            st.session_state.aiuto_2_usato = True
            st.session_state.aiuti -= 1
            st.rerun()

# Mostra gli aiuti già sbloccati
for indizio in st.session_state.indizi:
    st.info(indizio)

st.divider()

# --- Input del Giocatore ---
if not st.session_state.game_over:
    with st.form("form_tentativo", clear_on_submit=False):
        numero_utente = st.number_input(
            "Inserisci un numero da 1 a 100:",
            min_value=1,
            max_value=100,
            step=1,
            value=50,
        )
        invia = st.form_submit_button("Prova!", use_container_width=True, type="primary")

    if invia:
        if numero_utente == st.session_state.numero_segreto:
            st.session_state.vittoria = True
            st.session_state.game_over = True
            st.session_state.messaggio = "Risposta corretta, bravissimo!"
            st.rerun()
        else:
            st.session_state.vite -= 1
            if st.session_state.vite == 0:
                st.session_state.game_over = True
                st.session_state.messaggio = (
                    f"Sei un Fallimento!!! Riprova (il numero era {st.session_state.numero_segreto})."
                )
            else:
                suggerimento = (
                    "più alto"
                    if numero_utente < st.session_state.numero_segreto
                    else "più basso"
                )
                st.session_state.messaggio = (
                    f"Failed!!! Il numero segreto è **{suggerimento}**."
                )
                st.session_state.tipo_messaggio = "warning"
            st.rerun()

# --- Messaggi di esito ---
if st.session_state.messaggio:
    if st.session_state.vittoria:
        st.success(st.session_state.messaggio)
        st.balloons()
    elif st.session_state.game_over:
        st.error(st.session_state.messaggio)
    else:
        st.warning(st.session_state.messaggio)

# --- Pulsante per ricominciare ---
if st.session_state.game_over:
    if st.button("Gioca ancora", use_container_width=True, type="primary"):
        inizializza_gioco()
        st.rerun()