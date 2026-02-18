import streamlit as st
from fpdf import FPDF
import base64
import textwrap
from st_keyup import st_keyup

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(page_title="Générateur de CV AI 🚀", layout="wide")

# --- CSS PERSONNALISÉ ---
st.markdown("""
<style>
    .main { background-color: #f4f7f6; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #6C5CE7; color: white; font-weight: bold; }
    .stButton>button:hover { background-color: #a29bfe; border-color: #a29bfe; }
    .section-header { color: #2d3436; border-bottom: 2px solid #6C5CE7; padding-bottom: 5px; margin-top: 20px; font-weight: bold; }
    .cv-preview { background-color: white; padding: 40px; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); min-height: 800px; color: #2d3436; font-family: 'Arial', sans-serif; }
    .cv-header { text-align: center; margin-bottom: 30px; }
    .cv-name { font-size: 28px; font-weight: bold; color: #2d3436; text-transform: uppercase; }
    .cv-contact { font-size: 14px; color: #636e72; }
    .cv-section-title { font-size: 18px; font-weight: bold; color: #6C5CE7; border-bottom: 1px solid #dfe6e9; margin-top: 20px; margin-bottom: 10px; text-transform: uppercase; }
    .cv-item-title { font-weight: bold; font-size: 15px; }
    .cv-item-date { font-style: italic; color: #636e72; font-size: 13px; }
    .cv-item-desc { font-size: 14px; margin-bottom: 10px; }
</style>
""", unsafe_allow_html=True)

# --- CLASSES DE GÉNÉRATION PDF ---
class PDF(FPDF):
    def header_section(self, name, email, phone, address, title):
        self.set_font('Arial', 'B', 24)
        self.set_text_color(45, 52, 54)
        self.cell(0, 10, name.upper(), ln=True, align='C')
        self.set_font('Arial', '', 14)
        self.set_text_color(108, 92, 231)
        self.cell(0, 10, title, ln=True, align='C')
        self.set_font('Arial', '', 10)
        self.set_text_color(99, 110, 114)
        contact = f"{email} | {phone} | {address}"
        self.cell(0, 10, contact, ln=True, align='C')
        self.ln(10)

    def section_title(self, label):
        self.set_font('Arial', 'B', 14)
        self.set_text_color(108, 92, 231)
        self.cell(0, 10, label.upper(), ln=True)
        self.set_draw_color(223, 230, 233)
        self.line(self.get_x(), self.get_y(), self.get_x() + 190, self.get_y())
        self.ln(5)

    def cv_item(self, title, subtitle, dates, description):
        self.set_font('Arial', 'B', 11)
        self.set_text_color(45, 52, 54)
        self.cell(0, 7, f"{title} - {subtitle}", ln=True)
        self.set_font('Arial', 'I', 10)
        self.set_text_color(99, 110, 114)
        self.cell(0, 7, dates, ln=True)
        self.set_font('Arial', '', 10)
        self.set_text_color(45, 52, 54)
        self.multi_cell(0, 7, description)
        self.ln(3)

# --- LOGIQUE PRINCIPALE ---
def main():
    st.sidebar.title("Configuration 🛠️")
    template = st.sidebar.selectbox("Choisir un Template", ["Classique Moderne", "Minimaliste Profond"])
    
    st.title("Générateur de CV AI 🚀")
    
    # Initialisation de l'état
    if 'exp_count' not in st.session_state: st.session_state.exp_count = 1
    if 'edu_count' not in st.session_state: st.session_state.edu_count = 1

    col_input, col_preview = st.columns([1, 1])

    with col_input:
        tab1, tab2, tab3, tab4 = st.tabs(["👤 Personnel", "💼 Expérience", "🎓 Éducation", "🛠️ Compétences"])
        
        with tab1:
            st.markdown("<div class='section-header'>Informations Personnelles</div>", unsafe_allow_html=True)
            name = st_keyup("Nom Complet", value="Jean Dupont", key="name_input")
            job_title = st_keyup("Titre du Poste", value="Développeur Full Stack", key="title_input")
            email = st_keyup("Email", value="jean.dupont@email.com", key="email_input")
            phone = st_keyup("Téléphone", value="06 12 34 56 78", key="phone_input")
            address = st_keyup("Adresse", value="Paris, France", key="addr_input")
            summary = st_keyup("Résumé professionnel", value="Passionné par le développement web avec 5 ans d'expérience...", key="summary_input")

        with tab2:
            st.markdown("<div class='section-header'>Expériences Professionnelles</div>", unsafe_allow_html=True)
            experiences = []
            for i in range(st.session_state.exp_count):
                exp_col1, exp_col2 = st.columns(2)
                with exp_col1:
                    company = st_keyup(f"Entreprise {i+1}", key=f"comp_{i}")
                    pos = st_keyup(f"Poste {i+1}", key=f"pos_{i}")
                with exp_col2:
                    dates = st_keyup(f"Dates {i+1}", key=f"dates_{i}", placeholder="2020 - Présent")
                desc = st_keyup(f"Description {i+1}", key=f"desc_{i}")
                experiences.append({"company": company, "pos": pos, "dates": dates, "desc": desc})
                st.divider()
            
            if st.button("➕ Ajouter une expérience"):
                st.session_state.exp_count += 1
                st.rerun()

        with tab3:
            st.markdown("<div class='section-header'>Formation & Diplômes</div>", unsafe_allow_html=True)
            educations = []
            for i in range(st.session_state.edu_count):
                edu_col1, edu_col2 = st.columns(2)
                with edu_col1:
                    school = st_keyup(f"École/Université {i+1}", key=f"sch_{i}")
                    degree = st_keyup(f"Diplôme {i+1}", key=f"deg_{i}")
                with edu_col2:
                    e_dates = st_keyup(f"Dates {i+1}", key=f"edates_{i}", placeholder="2015 - 2018")
                educations.append({"school": school, "degree": degree, "dates": e_dates})
                st.divider()
            
            if st.button("➕ Ajouter une formation"):
                st.session_state.edu_count += 1
                st.rerun()

        with tab4:
            st.markdown("<div class='section-header'>Compétences</div>", unsafe_allow_html=True)
            skills = st_keyup("Compétences (séparées par des virgules)", value="Python, React, SQL, Docker, Git", key="skills_input")

    with col_preview:
        st.markdown("<div class='section-header'>Aperçu en Temps Réel</div>", unsafe_allow_html=True)
        
        # Construction dynamique des sections pour l'aperçu
        exp_html = "".join([
            f'<div class="cv-item-title">{e["pos"]} @ {e["company"]}</div>'
            f'<div class="cv-item-date">{e["dates"]}</div>'
            f'<div class="cv-item-desc">{e["desc"]}</div>'
            for e in experiences if e["company"]
        ])
        
        edu_html = "".join([
            f'<div class="cv-item-title">{ed["degree"]}</div>'
            f'<div class="cv-item-date">{ed["school"]} | {ed["dates"]}</div>'
            for ed in educations if ed["school"]
        ])

        preview_html = f"""<div class="cv-preview">
<div class="cv-header">
<div class="cv-name">{name}</div>
<div style="color: #6C5CE7; font-weight: bold; font-size: 18px;">{job_title}</div>
<div class="cv-contact">{email} | {phone} | {address}</div>
</div>
<div class="cv-section-title">Résumé</div>
<div class="cv-item-desc">{summary}</div>
<div class="cv-section-title">Expériences</div>
{exp_html}
<div class="cv-section-title">Formation</div>
{edu_html}
<div class="cv-section-title">Compétences</div>
<div class="cv-item-desc">{skills}</div>
</div>"""
        
        st.markdown(preview_html, unsafe_allow_html=True)

        st.divider()
        
        # GÉNÉRATION PDF
        if st.button("📥 Télécharger mon CV en PDF"):
            pdf = PDF()
            pdf.add_page()
            pdf.header_section(name, email, phone, address, job_title)
            
            pdf.section_title("Résumé Professionnel")
            pdf.set_font('Arial', '', 10)
            pdf.multi_cell(0, 7, summary)
            pdf.ln(5)
            
            pdf.section_title("Expériences Professionnelles")
            for e in experiences:
                if e["company"]:
                    pdf.cv_item(e["pos"], e["company"], e["dates"], e["desc"])
            
            pdf.section_title("Formation")
            for ed in educations:
                if ed["school"]:
                    pdf.cv_item(ed["degree"], ed["school"], ed["dates"], "")
            
            pdf.section_title("Compétences")
            pdf.set_font('Arial', '', 10)
            pdf.multi_cell(0, 7, skills)
            
            pdf_output = pdf.output()
            b64 = base64.b64encode(pdf_output).decode()
            href = f'<a href="data:application/octet-stream;base64,{b64}" download="CV_{name.replace(" ", "_")}.pdf" style="text-decoration: none; color: white; background-color: #00b894; padding: 10px 20px; border-radius: 5px; font-weight: bold;">✅ Clic ici pour confirmer le téléchargement</a>'
            st.markdown(href, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
