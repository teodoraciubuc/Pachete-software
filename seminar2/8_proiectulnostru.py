import streamlit as st
import requests

st.title("Vibe Check: Cautare Muzica & Playback 🎧")

st.markdown("""
### Prezentare generala
Aceasta aplicatie foloseste **iTunes Search API** pentru a cauta melodiile sau artistii tai preferati.
Poti asculta un preview audio direct din aplicatie! Nu necesita nicio cheie API.

- `st.text_input` pentru a cauta o piesa sau un artist
- `st.audio` pentru a reda muzica direct in pagina
- `st.image` pentru coperta albumului
- `st.columns` pentru organizarea vizuala
""")

st.markdown("---")

@st.cache_data
def search_music(query):
    url = f"https://itunes.apple.com/search?term={query}&entity=song&limit=3"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        if "results" in data and len(data["results"]) > 0:
            return data["results"]
    return None

search_query = st.text_input(
    "Cauta un artist sau o piesa (ex: The Weeknd, Drake, Kendrick)",
    value="The Weeknd"
)

if st.button("Cauta Hit-ul 🔥"):
    with st.spinner("Se cauta in baza de date Apple Music..."):
        tracks = search_music(search_query)

    if tracks is None:
        st.error(f"Nu am gasit nimic pentru '{search_query}'. Incearca altceva!")
    else:
        st.success("Am gasit urmatoarele piese!")
        st.divider()

        for track in tracks:
            col1, col2 = st.columns([1, 3])

            with col1:
                artwork = track.get("artworkUrl100", "").replace("100x100", "400x400")
                if artwork:
                    st.image(artwork, use_container_width=True)

            with col2:
                st.subheader(track.get("trackName", "Piesa necunoscuta"))
                st.write(f"**Artist:** {track.get('artistName', 'Necunoscut')}")
                st.write(f"**Album:** {track.get('collectionName', 'Single')}")

                preview_url = track.get("previewUrl", "")
                if preview_url:
                    st.audio(preview_url, format="audio/mp4")
                else:
                    st.warning("Preview audio indisponibil pentru aceasta piesa.")

            st.markdown("---")

        with st.expander("Vezi raspunsul brut API (JSON)"):
            st.json(tracks)

st.markdown("---")
st.markdown("""
### Cum functioneaza
1. Utilizatorul introduce numele unui artist, care este pus in URL: `https://itunes.apple.com/search?term={query}&entity=song`.
2. API-ul returneaza un JSON cu lista `"results"`. Noi trecem prin rezultate cu `for`.
3. `st.audio()` foloseste `previewUrl` si afiseaza player audio direct in Streamlit.
""")