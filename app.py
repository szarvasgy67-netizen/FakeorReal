import streamlit as st
import json

# Oldal alapbeállításai
st.set_page_config(
    page_title="Konteó Cáfoló - Tények és Bizonyítékok",
    page_icon="🔍",
    layout="wide"
)

# Adatok betöltése (60 másodpercenként frissül a gyorsítótár)
@st.cache_data(ttl=60)
def adatok_betoltese():
    with open("konteok.json", "r", encoding="utf-8") as f:
        return json.load(f)


adatok = adatok_betoltese()

# Fejléc
st.title("🔍 Konteó Cáfoló Adatbázis")
st.markdown("Összeesküvés-elméletek vizsgálata tudományos, történelmi és hatósági bizonyítékok alapján.")
st.divider()

# Oldalsáv - Témaválasztás és keresés
st.sidebar.header("Navigáció és Szűrés")
tema_lista = list(adatok.keys())
valasztott_tema = st.sidebar.selectbox("Válassz témakört:", tema_lista)

keresoszo = st.sidebar.text_input("Keresés az állítások között:", placeholder="pl. termit, HAARP, Rothschild...")

# Tartalom megjelenítése
st.header(f"📂 Téma: {valasztott_tema}")

kivalasztott_lista = adatok[valasztott_tema]
talalatok_szama = 0

for elem in kivalasztott_lista:
    # Keresési feltétel ellenőrzése
    if (keresoszo.lower() in elem["cim"].lower() or 
        keresoszo.lower() in elem["konteó"].lower() or 
        keresoszo.lower() in elem["tenyek"].lower()):
        
        talalatok_szama += 1
        
        # Kártyaszerű megjelenítés expanderrel
        with st.expander(f"📌 {elem['cim']}", expanded=True):
            col1, col2 = st.columns(2)
            
            with col1:
                st.error(f"**❌ A Konteó (Állítás):**\n\n{elem['konteó']}")
                
            with col2:
                st.success(f"**✅ A Tények (Bizonyítékok):**\n\n{elem['tenyek']}")
            
            # Opcionális kép vagy videó megjelenítése, ha szerepel a JSON-ban
            if "kep_url" in elem and elem["kep_url"]:
                st.image(elem["kep_url"], caption="Vizuális bizonyíték / illusztráció", use_container_width=True)
            
            if "video_url" in elem and elem["video_url"]:
                st.video(elem["video_url"])
                
            st.markdown(f"🔗 **Hiteles forrás:** [{elem['forras_nev']}]({elem['forras_url']})")

if talalatok_szama == 0:
    st.warning("Nincs találat a megadott keresési feltételre.")

# Lábléc
st.sidebar.divider()
st.sidebar.caption("Az alkalmazás nyílt forráskódú. Új cáfolatok a `konteok.json` fájl bővítésével adhatók hozzá.")
