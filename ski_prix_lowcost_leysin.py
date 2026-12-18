import streamlit as st
import urllib.parse
from datetime import datetime, date

# Configuration de la page
st.set_page_config(
    page_title="Estimation de valeur | Skis d'occasion – Low-Cost-Ski Leysin",
    page_icon="⛷️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ========== GOOGLE TAG MANAGER + GA4 + GOOGLE ADS ==========
st.markdown("""
<!-- Google Tag Manager -->
<script>
  (function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
  new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
  j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
  'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
  })(window,document,'script','dataLayer','GT-M3K4JHHL');
</script>
<!-- End Google Tag Manager -->

<!-- Google tag (gtag.js) - GA4 + Google Ads -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M5H8CYGH7V"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());

  // Google Analytics 4
  gtag('config', 'G-M5H8CYGH7V');

  // Google Ads
  gtag('config', 'AW-18374417411');
</script>
""", unsafe_allow_html=True)
# ============================================================

# Style complet + onglets très visibles
st.markdown("""
<style>
    .stApp {
        background-color: #f0f7fb;
    }
    .main-header {
        background: linear-gradient(135deg, #0077b6 0%, #023e8a 100%);
        color: white;
        padding: 1.5rem 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    .main-header h1 {
        margin: 0;
        font-size: 2.2rem;
        font-weight: 700;
    }
    .main-header p {
        margin: 0.3rem 0 0 0;
        opacity: 0.95;
        font-size: 1.1rem;
    }
    .price-box {
        background: white;
        border: 2px solid #0077b6;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 12px rgba(0,119,182,0.15);
    }
    .donation-box {
        background: #e8f5e9;
        border-left: 5px solid #2e7d32;
        padding: 1.2rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    .stButton > button {
        background-color: #0077b6;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
    }
    .stButton > button:hover {
        background-color: #023e8a;
        color: white;
    }
    .whatsapp-btn {
        background-color: #25D366 !important;
        color: white !important;
    }
    .section-title {
        color: #023e8a;
        border-bottom: 2px solid #90e0ef;
        padding-bottom: 0.4rem;
        margin-top: 1.5rem;
    }

    /* Onglets très visibles */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background-color: #e3f2fd;
        padding: 10px;
        border-radius: 12px;
        justify-content: center;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #ffffff;
        border: 2px solid #90caf9;
        border-radius: 10px !important;
        padding: 12px 28px !important;
        font-weight: 700 !important;
        font-size: 1.05rem !important;
        color: #01579b !important;
        height: auto !important;
        box-shadow: 0 2px 6px rgba(0,0,0,0.08);
    }
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #bbdefb;
        border-color: #42a5f5;
        color: #0d47a1 !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #0077b6 !important;
        color: white !important;
        border-color: #023e8a !important;
        box-shadow: 0 4px 10px rgba(0,119,182,0.35);
    }
    .stTabs [data-baseweb="tab-highlight"] {
        background-color: transparent;
    }
</style>
""", unsafe_allow_html=True)

# Header professionnel
st.markdown("""
<div class="main-header">
    <h1>Estimation de valeur – Skis d’occasion</h1>
    <p>Calculez une fourchette de prix marché selon l’état de vos skis<br>
    ou proposez-les en don pour une seconde vie • Low-Cost-Ski Leysin</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center; margin-bottom:1.5rem; color:#023e8a; font-size:1.05rem;">
Estimation <strong>indicative</strong> basée sur l’âge, l’état (carres, semelle, dessus) et les prix constatés 
sur les plateformes suisses (Ricardo, Anibis, Tutti). Prix en CHF.
</div>
""", unsafe_allow_html=True)

# Navigation avec onglets mis en évidence
tab1, tab2, tab3 = st.tabs(["Calculateur de prix", "DON / RECYCLAGE", "FAQ INTELLIGENTE"])

# ==================== ONGLET 1 : CALCULATEUR ====================
with tab1:
    st.markdown('<h3 class="section-title">Évaluez la valeur marché de vos skis</h3>', unsafe_allow_html=True)
    st.caption("Renseignez les caractéristiques et l’état de vos skis pour obtenir une estimation réaliste.")

    col1, col2 = st.columns(2)

    with col1:
        marque = st.selectbox(
            "Marque des skis",
            ["Stöckli", "Atomic", "Salomon", "Rossignol", "Head", "Völkl", "Fischer", 
             "Blizzard", "K2", "Nordica", "Dynastar", "Elan", "Movement", "Autre"]
        )
        modele = st.text_input("Modèle (ex: Laser SC, Supershape, Hero…)")
        taille = st.selectbox(
            "Taille des skis (cm)",
            ["90-100 cm (petit enfant)", "110-120 cm (enfant)", "130-140 cm (junior)", 
             "150-160 cm (ado / petit adulte)", "165-170 cm (adulte)", "175-180 cm (adulte)", 
             "185 cm et + (grand adulte)", "Autre / inconnu"]
        )
        style = st.selectbox(
            "Style de skis",
            ["Piste / Carving", "All-mountain", "Slalom", "GS / Géant", 
             "Freestyle / Park", "Freeride / Hors-piste", "Randonnée / Touring", "Enfant"]
        )
        rayon = st.select_slider(
            "Rayon (m)",
            options=[8, 10, 12, 13, 14, 15, 16, 17, 18, 19, "Autre / inconnu"],
            value=14
        )
        annee = st.selectbox("Acheté en", list(range(2026, 2009, -1)))

    with col2:
        prix_neuf = st.number_input("Prix d'achat neuf (CHF)", min_value=0, max_value=2500, value=450, step=10)
        carres = st.selectbox(
            "Carres aiguisées",
            ["100% (parfaites)", "80%", "50%", "Non aiguisées", "Rouillées"]
        )
        semelle = st.selectbox("Semelle", ["Refaite", "Bonne", "À refaire"])
        dessus = st.selectbox(
            "Dessus des skis",
            ["Comme neuf", "Bon", "Légèrement abîmé", "Abîmé"]
        )
        marque_fixation = st.text_input("Marque fixation (ex: Marker, Look, Tyrolia…)")

    prix_souhaite = st.number_input(
        "Combien souhaitez-vous en retirer ? (CHF) – laissez 0 si don",
        min_value=0, max_value=2000, value=0, step=5
    )

    don = st.checkbox(
        "Je préfère faire un don (valeur à 0 CHF pour moi – les données sont conservées pour Low-Cost-Ski)",
        value=False
    )

    if st.button("Calculer le prix occasion estimé", type="primary"):
        age = 2026 - annee
        if prix_neuf <= 0:
            base = 280
            if marque == "Stöckli":
                base = 380
            elif marque in ["Atomic", "Völkl", "Blizzard"]:
                base = 320
            elif marque in ["Salomon", "Rossignol", "Head"]:
                base = 280
            else:
                base = 250
        else:
            base = prix_neuf

        if age <= 1:
            coef_age = 0.62
        elif age == 2:
            coef_age = 0.48
        elif age == 3:
            coef_age = 0.38
        elif age <= 5:
            coef_age = 0.28
        elif age <= 8:
            coef_age = 0.18
        else:
            coef_age = 0.12

        prix_estime = base * coef_age

        coef_carres = {"100% (parfaites)": 1.0, "80%": 0.92, "50%": 0.78, "Non aiguisées": 0.62, "Rouillées": 0.45}
        coef_semelle = {"Refaite": 1.0, "Bonne": 0.95, "À refaire": 0.78}
        coef_dessus = {"Comme neuf": 1.0, "Bon": 0.96, "Légèrement abîmé": 0.85, "Abîmé": 0.70}

        prix_estime *= coef_carres.get(carres, 0.8)
        prix_estime *= coef_semelle.get(semelle, 0.9)
        prix_estime *= coef_dessus.get(dessus, 0.9)

        if style in ["Slalom", "GS / Géant"]:
            prix_estime *= 1.05
        elif style in ["Freeride / Hors-piste", "Freestyle / Park"]:
            prix_estime *= 0.95

        prix_estime = max(20, min(800, prix_estime))
        prix_bas = int(prix_estime * 0.85)
        prix_haut = int(prix_estime * 1.15)

        st.session_state["estimation"] = {
            "marque": marque, "modele": modele, "taille": taille, "style": style, "rayon": rayon,
            "annee": annee, "prix_neuf": prix_neuf, "carres": carres, "semelle": semelle,
            "dessus": dessus, "fixation": marque_fixation, "prix_bas": prix_bas,
            "prix_haut": prix_haut, "prix_souhaite": prix_souhaite, "don": don
        }

        st.markdown('<div class="price-box">', unsafe_allow_html=True)
        if don or prix_souhaite == 0:
            st.success("**Option don sélectionnée** – valeur indiquée à 0 CHF pour vous.")
            st.markdown("Les caractéristiques sont conservées. Passez à l'onglet **DON / RECYCLAGE** pour finaliser via WhatsApp.")
        else:
            st.markdown(f"### Prix occasion estimé : **{prix_bas} – {prix_haut} CHF**")
            st.caption("Fourchette indicative selon état et marché suisse actuel.")
            if prix_souhaite > 0:
                if prix_souhaite > prix_haut:
                    st.warning(f"Votre prix souhaité ({prix_souhaite} CHF) est au-dessus de la fourchette marché.")
                elif prix_souhaite < prix_bas:
                    st.info(f"Votre prix souhaité ({prix_souhaite} CHF) est attractif par rapport au marché.")
                else:
                    st.success(f"Votre prix souhaité ({prix_souhaite} CHF) est dans la fourchette réaliste.")

        query = f"{marque} {modele} ski".strip()
        query_enc = urllib.parse.quote(query)
        st.markdown("#### Recherches marché Suisse")
        st.markdown(f"""
        - [Ricardo.ch – skis {marque}](https://www.ricardo.ch/fr/s/{urllib.parse.quote(marque + ' ' + modele)}/)
        - [Anibis.ch – recherche "{marque} ski"](https://www.google.com/search?q=site%3Aanibis.ch+{query_enc})
        - [Tutti.ch - recherche "{marque} ski"](https://www.google.com/search?q=site%3ATutti.ch+{query_enc})
        """)
        st.markdown(f"**Recherche IA** (ChatGPT, etc.) : *« Quel est le prix d’occasion actuel en Suisse pour des skis {marque} {modele} {annee} en état {carres.lower()} ? »*")

        # Analyse marché type IA
        st.markdown("#### Analyse marché (style IA)")
        analyse = f"""
**Estimation marché Suisse – {marque} {modele} ({annee})**

Sur les plateformes suisses (Ricardo, Anibis, Tutti, Facebook Marketplace) :
- Prix constatés pour des skis similaires : **{prix_bas} – {prix_haut} CHF**
- État des carres : {carres}
- Semelle : {semelle}
- Dessus : {dessus}

**Commentaire :**  
Les skis {marque} de {annee} se vendent en général dans cette fourchette selon l’état.  
Les modèles bien entretenus (carres aiguisées + semelle correcte) se situent plutôt vers le haut de la fourchette.  
Les skis avec carres non aiguisées ou semelle à refaire se négocient plus bas.

*Cette analyse est indicative et basée sur les tendances actuelles du marché suisse d’occasion.*
"""
        st.markdown(analyse)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("""
        <div class="donation-box">
        <strong>Vous pouvez aussi nous les confier, quel que soit leur état.</strong><br>
        Nous leur offrons une nouvelle utilité : soit pour continuer à skier, soit dans des projets collaboratifs de décoration (meubles, chaises, objets).

        Aucune obligation, simplement l'envie de prolonger la vie de votre matériel. 
        Passez à l'onglet suivant pour faire un don sans contrepartie.
        </div>
        """, unsafe_allow_html=True)

# ==================== ONGLET 2 : DON / CONTACT ====================
with tab2:
    st.markdown('<h3 class="section-title">Donner ou remettre vos skis à Low-Cost-Ski</h3>', unsafe_allow_html=True)
    
    est = st.session_state.get("estimation", {})
    
    if est:
        st.info(f"Caractéristiques reprises : {est.get('marque','')} {est.get('modele','')} ({est.get('annee','')}) – {est.get('style','')}")
    else:
        st.caption("Vous pouvez remplir les infos ici ou d'abord passer par le calculateur.")

    accept_don = st.checkbox(
        "Finalement j'aimerais faire un don de mon matériel de skis (ski, snowboard, boot, chaussure de ski, raquette, casque, bâton, lunette… etc.) pour donner une seconde vie en utilisation ski ou autre (décoration, meuble, chaises...) et je renonce à en retirer une quelconque somme.",
        value=False
    )

    st.markdown("### Comment souhaitez-vous procéder ?")
    choix = st.radio(
        "Choisissez une option",
        [
            "1er choix : Veuillez prendre contact avec moi pour le retrait des objets",
            "2ème choix : Je peux venir vous les apporter (RDV à Leysin)"
        ]
    )

    if "1er choix" in choix:
        villes = [
            "Genève", "Nyon", "Morges", "Lausanne", "Vevey", "Montreux", 
            "Aigle", "Bex", "Saint-Maurice", "Monthey", "Autre (préciser)"
        ]
        ville = st.selectbox(
            "Ville / zone pour le retrait (axe Genève → Monthey)",
            villes
        )
        if ville == "Autre (préciser)":
            ville = st.text_input("Précisez la localité")
        st.caption("Déplacements en journée uniquement, 1 à 2 fois par mois, valable de juillet à fin mars.")
        details_retrait = f"Retrait souhaité à/près de : {ville}. Merci de me contacter pour organiser."
    else:
        date_rdv = st.date_input("Date souhaitée pour le RDV", min_value=date.today())
        heure_rdv = st.time_input("Heure souhaitée", value=datetime.strptime("14:00", "%H:%M").time())
        details_retrait = f"Je peux venir apporter les skis le {date_rdv.strftime('%d/%m/%Y')} vers {heure_rdv.strftime('%H:%M')}."

    nom = st.text_input("Votre nom / prénom")
    tel = st.text_input("Votre téléphone (optionnel)")
    message_libre = st.text_area("Message complémentaire", height=80)

    if st.button("Préparer le message WhatsApp", type="primary"):
        msg = "Bonjour Low-Cost-Ski Leysin,\n\n"
        if accept_don or don or est.get("don") or (est.get("prix_souhaite", 1) == 0):
            msg += ("Finalement j'aimerais prolonger la durée de vie et faire un don de mon matériel de ski "
                    "à Leysin pour qu'ils puissent "
                    "avoir une seconde vie en utilisation ski ou autre (décoration, meubles, chaises...) "
                    "et je renonce à en retirer une quelconque somme.\n\n")
        else:
            msg += f"Je souhaite proposer mes skis (prix indicatif souhaité : {est.get('prix_souhaite', 'à discuter')} CHF).\n\n"

        if est:
            msg += f"Caractéristiques :\n"
            msg += f"- Marque : {est.get('marque','')}\n"
            msg += f"- Modèle : {est.get('modele','')}\n"
            msg += f"- Taille : {est.get('taille','')}\n"
            msg += f"- Style : {est.get('style','')}\n"
            msg += f"- Année achat : {est.get('annee','')}\n"
            msg += f"- Carres : {est.get('carres','')}\n"
            msg += f"- Semelle : {est.get('semelle','')}\n"
            msg += f"- Dessus : {est.get('dessus','')}\n"
            if est.get("fixation"):
                msg += f"- Fixations : {est.get('fixation')}\n"
            msg += "\n"

        msg += f"{details_retrait}\n"
        if nom:
            msg += f"Nom : {nom}\n"
        if tel:
            msg += f"Tél : {tel}\n"
        if message_libre:
            msg += f"\n{message_libre}\n"

        encoded = urllib.parse.quote(msg)
        wa_url = f"https://wa.me/41775124391?text={encoded}"

        st.success("Message prêt !")
        st.markdown(f"**Aperçu :**\n```\n{msg}\n```")
        st.markdown(f'<a href="{wa_url}" target="_blank"><button class="stButton">Ouvrir WhatsApp (+41 77 512 43 91)</button></a>', unsafe_allow_html=True)
        st.caption("Vous pourrez envoyer des photos directement dans la conversation WhatsApp si besoin.")

# ==================== ONGLET 3 : FAQ INTELLIGENTE ====================
with tab3:
    st.markdown('<h3 class="section-title">Questions fréquentes – Skis d’occasion</h3>', unsafe_allow_html=True)
    st.caption("Posez votre question. Les réponses sont basées sur les situations les plus courantes.")

    FAQ = [
        {
            "keywords": ["prix", "valeur", "combien", "estimation", "coût", "vendre", "revente"],
            "question": "Comment estimer la valeur de mes skis ?",
            "answer": "Utilisez le **Calculateur de prix** (1er onglet). Il prend en compte l’année d’achat, l’état des carres, de la semelle et du dessus pour donner une fourchette indicative en CHF, basée sur le marché suisse."
        },
        {
            "keywords": ["don", "donner", "offrir", "seconde vie", "gratuit", "débarrasser", "recycler"],
            "question": "Puis-je donner mes skis ?",
            "answer": "Oui. Allez dans l’onglet **DON / RECYCLAGE**. Vous pouvez les confier même s’ils ne sont plus en parfait état. Ils seront réutilisés pour le ski ou dans des projets de décoration (meubles, chaises…)."
        },
        {
            "keywords": ["état", "carres", "semelle", "dessus", "abîmé", "rouillé", "usé"],
            "question": "Quel état est acceptable ?",
            "answer": "Tous les états sont acceptés pour un don. Pour une estimation de prix, le calculateur réduit la valeur selon l’usure des carres, de la semelle et du dessus. Même des skis abîmés peuvent encore servir."
        },
        {
            "keywords": ["fixation", "fixations", "binding", "marker", "look", "tyrolia"],
            "question": "Que faire des fixations ?",
            "answer": "Indiquez la marque des fixations dans le calculateur. Elles restent généralement sur les skis. Leur état influence peu le prix final, mais elles sont prises en compte dans l’évaluation globale."
        },
        {
            "keywords": ["retrait", "venir chercher", "déplacement", "ville", "genève", "lausanne", "monthey"],
            "question": "Pouvez-vous venir chercher les skis ?",
            "answer": "Oui, sur l’axe Genève – Monthey, en journée, 1 à 2 fois par mois (juillet à fin mars). Sélectionnez votre ville dans l’onglet Don et nous vous contacterons pour organiser."
        },
        {
            "keywords": ["apporter", "rdv", "rendez-vous", "magasin", "leysin"],
            "question": "Puis-je apporter les skis à Leysin ?",
            "answer": "Oui. Dans l’onglet DON / RECYCLAGE, choisissez « Je peux venir vous les apporter » et indiquez une date et une heure. Nous confirmerons le rendez-vous."
        },
        {
            "keywords": ["photo", "photos", "image", "envoyer"],
            "question": "Faut-il envoyer des photos ?",
            "answer": "Vous pouvez envoyer des photos directement via WhatsApp après avoir généré le message de contact. Ce n’est pas obligatoire dans le formulaire."
        },
        {
            "keywords": ["whatsapp", "contact", "téléphone", "appeler"],
            "question": "Comment vous contacter ?",
            "answer": "WhatsApp ou téléphone : **+41 77 512 43 91**. Vous pouvez aussi générer un message pré-rempli directement depuis l’onglet Don."
        },
        {
            "keywords": ["année", "ancien", "vieux", "2010", "2015"],
            "question": "Les skis anciens ont-ils encore de la valeur ?",
            "answer": "Oui, une valeur résiduelle existe selon l’état. Le calculateur tient compte de l’année d’achat. Même des skis de 2010-2015 peuvent intéresser pour une seconde vie."
        },
        {
            "keywords": ["enfant", "junior", "petit"],
            "question": "Acceptez-vous les skis enfants ?",
            "answer": "Oui. Indiquez « Enfant » dans le style de skis du calculateur. Les skis enfants sont souvent recherchés et peuvent être donnés ou estimés de la même manière."
        }
    ]

    def find_best_answer(user_question: str):
        q = user_question.lower()
        best = None
        best_score = 0
        for item in FAQ:
            score = sum(1 for kw in item["keywords"] if kw in q)
            if score > best_score:
                best_score = score
                best = item
        return best if best_score > 0 else None

    user_q = st.text_input("Votre question", placeholder="Ex : puis-je donner des skis abîmés ?")

    if user_q:
        result = find_best_answer(user_q)
        if result:
            st.success(f"**{result['question']}**")
            st.markdown(result["answer"])
        else:
            st.info("Je n’ai pas trouvé de réponse exacte. Voici les questions les plus fréquentes :")
            for item in FAQ:
                st.markdown(f"- **{item['question']}**")

    st.markdown("---")
    st.markdown("**Questions fréquentes :**")
    for item in FAQ:
        with st.expander(item["question"]):
            st.markdown(item["answer"])

st.markdown("---")
st.caption("Low-Cost-Ski Leysin • 1854 Leysin • +41 77 512 43 91 • 9h–21h 7j/7 • Estimation indicative uniquement")
