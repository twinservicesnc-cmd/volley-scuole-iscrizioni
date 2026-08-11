import os
import sqlite3
import streamlit as st

# Configurazione pagina
st.set_page_config(
    page_title="Iscrizione Progetto Scuole Volley", page_icon="🏐", layout="centered"
)

st.title("🏐 Modulo Iscrizione - Progetto Scuole Volley")
st.write(
    "Compila il modulo sottostante per registrare l'iscrizione di tuo/a"
    " figlio/a."
)

# Connessione al database SQLite condiviso con l'app desktop
DB_NAME = "volley_scuole_anagrafica.db"


def salva_su_db(dati):
  conn = sqlite3.connect(DB_NAME)
  cursor = conn.cursor()
  cursor.execute(
      """
        INSERT INTO atlete_scuole (
            cognome, nome, sesso, cf, data_nascita, luogo_nascita, prov_nascita, 
            indirizzo, citta, provincia, scuola, classe, scadenza_visita, 
            genitore_cognome, genitore_nome, genitore_telefono, genitore_mail, 
            genitore2_cognome, genitore2_nome, genitore2_telefono, genitore2_mail, 
            num_rate, quota_totale, rata_1, data_r1, rata_2, data_r2
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0.0, '', 0.0, '')
    """,
      dati,
  )
  conn.commit()
  conn.close()


# Form di inserimento dati per i genitori
with st.form("form_iscrizione"):
  st.subheader("1. Dati Partecipante")
  col1, col2 = st.columns(2)
  with col1:
    cognome = st.text_input("Cognome Atleta *").strip().upper()
    sesso = st.selectbox("Sesso", ["M", "F"])
    data_nas = st.text_input(
        "Data di Nascita (GG/MM/AAAA) *"
    )  # o st.date_input
    indirizzo = st.text_input("Indirizzo di Residenza")
  with col2:
    nome = st.text_input("Nome Atleta *").strip().upper()
    cf = st.text_input(
        "Codice Fiscale (Opzionale - calcolato se vuoto)"
    ).strip().upper()
    luogo_nas = st.text_input("Luogo di Nascita / Stato Estero")
    prov_nas = st.text_input("Provincia di Nascita (es. TO)").strip().upper()

  col3, col4 = st.columns(2)
  with col3:
    citta = st.text_input("Città di Residenza")
    scuola = st.text_input("Scuola")
  with col4:
    prov = st.text_input("Provincia di Residenza (es. TO)").strip().upper()
    classe = st.text_input("Classe (es. 3ªA)")

  st.subheader("2. Visita Medica")
  visita = st.text_input("Scadenza Visita Medica (GG/MM/AAAA)")

  st.subheader("3. Dati Genitori / Contatti")
  col5, col6 = st.columns(2)
  with col5:
    st.markdown("**Genitore 1 (Principale)**")
    g1_cog = st.text_input("Cognome Genitore 1").strip().upper()
    g1_nom = st.text_input("Nome Genitore 1").strip().upper()
    g1_tel = st.text_input("Telefono Genitore 1")
    g1_mail = st.text_input("Email Genitore 1")
  with col6:
    st.markdown("**Genitore 2 (Facoltativo)**")
    g2_cog = st.text_input("Cognome Genitore 2").strip().upper()
    g2_nom = st.text_input("Nome Genitore 2").strip().upper()
    g2_tel = st.text_input("Telefono Genitore 2")
    g2_mail = st.text_input("Email Genitore 2")

  num_rate = st.selectbox("Modalità di Pagamento", ["1 Rata", "2 Rate"])

  submit_button = st.form_submit_button(
      label="Invia Iscrizione al Sistema 🚀"
  )

  if submit_button:
    if not cognome or not nome:
      st.error("⚠️ Attenzione: Cognome e Nome dell'atleta sono obbligatori!")
    else:
      dati_tuple = (
          cognome,
          nome,
          sesso,
          cf,
          data_nas,
          luogo_nas,
          prov_nas,
          indirizzo,
          citta,
          prov,
          scuola,
          classe,
          visita,
          g1_cog,
          g1_nom,
          g1_tel,
          g1_mail,
          g2_cog,
          g2_nom,
          g2_tel,
          g2_mail,
          num_rate,
          0.0,
      )  # Quota iniziale 0 o gestibile
      salva_su_db(dati_tuple)
      st.success(
          "🎉 Iscrizione inviata con successo! I dati sono ora disponibili"
          " nell'applicazione gestionale."
      )