
import base64
from pathlib import Path
from html import escape

import streamlit as st

from components.styles import load_css


st.set_page_config(
    page_title="Other Projects | Devroop Banerjee",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_css()


ASSET_DIR = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "other_projects"
)

RESUME_PATH = Path("assets") / "Devroop_Banerjee_Resume.pdf"


def render_navigation():
    nav_brand, nav_spacer, nav_home, nav_resume = st.columns(
        [1.1, 4.5, 1.4, 1.2],
        vertical_alignment="center",
    )

    with nav_brand:
        st.html(
            '<a class="brand" href="../" '
            'style="text-decoration:none;">'
            'Devroop <span>Banerjee.</span></a>'
        )

    with nav_home:
        st.page_link(
            "app.py",
            label="BACK TO HOME",
            icon=None,
        )

    with nav_resume:
        if RESUME_PATH.exists():
            st.download_button(
                "RESUME",
                data=RESUME_PATH.read_bytes(),
                file_name="Devroop_Banerjee_Resume.pdf",
                mime="application/pdf",
                key="other_projects_page_resume_download",
            )


def load_image(filename):
    image_path = ASSET_DIR / filename

    if not image_path.exists():
        return None

    encoded = base64.b64encode(
        image_path.read_bytes()
    ).decode("utf-8")

    return f"data:image/png;base64,{encoded}"


PROJECTS = [
    {
        "title": "Auto Insurance – Predictive Modelling",
        "description": (
            "Predictive modelling using the Porto Seguro insurance dataset. "
            "Explores classification techniques and model evaluation "
            "for identifying potential insurance claims."
        ),
        "image": "auto_insurance.png",
        "tags": [
            "Python",
            "Pandas",
            "Scikit-learn",
            "Classification",
        ],
        "github": "https://github.com/devroopb/Auto_Insurance",
    },
    {
        "title": "Cab Booking System",
        "description": (
            "A regression-based machine learning project comparing "
            "predictive models for cab booking data, with performance "
            "evaluated using RMSE."
        ),
        "image": "cab_booking.png",
        "tags": [
            "Python",
            "Pandas",
            "Regression",
            "Machine Learning",
        ],
        "github": "https://github.com/devroopb/Cab_Booking_System",
    },
    {
        "title": "COVID-19 Data Exploration",
        "description": (
            "SQL-based exploration of global COVID-19 cases, deaths, "
            "and vaccination data, supported by an interactive "
            "Tableau dashboard."
        ),
        "image": "covid.png",
        "tags": [
            "SQL Server",
            "T-SQL",
            "Tableau",
            "Data Analysis",
        ],
        "github": (
            "https://github.com/devroopb/"
            "Covid-Deaths-Vaccinations-SSMS-and-Tableau"
        ),
    },
    {
        "title": "Cyclistic Bike-Share Analysis",
        "description": (
            "An analysis of 12 months of bike-share data comparing "
            "annual members and casual riders to identify differences "
            "in usage patterns."
        ),
        "image": "cyclistic.png",
        "tags": [
            "R",
            "R Markdown",
            "Data Analysis",
            "Visualisation",
        ],
        "github": (
            "https://github.com/devroopb/"
            "Google-Data-Analytics-Capstone-Project---Cyclistic-Bike-Sharing"
        ),
    },
    {
        "title": "FiveThirtyEight Comic Book Analysis",
        "description": (
            "Exploration of Marvel and DC comic book character data, "
            "examining character attributes, appearances, and "
            "first appearance years."
        ),
        "image": "comic.png",
        "tags": [
            "Python",
            "Pandas",
            "Jupyter Notebook",
            "Data Analysis",
        ],
        "github": (
            "https://github.com/devroopb/"
            "FiveThirtyEight-Comicbook-Dataset"
        ),
    },
    {
        "title": "Movies Feature Correlation",
        "description": (
            "Exploratory analysis of movie industry data, examining "
            "correlations between financial and other film features, "
            "with a focus on budget relationships."
        ),
        "image": "movies.png",
        "tags": [
            "Python",
            "Pandas",
            "Correlation Analysis",
            "Data Visualisation",
        ],
        "github": (
            "https://github.com/devroopb/"
            "Movies-Feature-Correlation"
        ),
    },
    {
        "title": "Nashville Housing Data Cleaning",
        "description": (
            "A SQL-based data cleaning project using Nashville housing "
            "data, applying transformation and standardisation techniques "
            "to prepare the dataset for analysis."
        ),
        "image": "nashville_housing.png",
        "tags": [
            "SQL Server",
            "T-SQL",
            "Data Cleaning",
            "Data Preparation",
        ],
        "github": (
            "https://github.com/devroopb/"
            "Nashville-Housing-Data-Cleaning"
        ),
    },
]


cards_html = ""

for project in PROJECTS:
    image_uri = load_image(project["image"])

    if image_uri:
        image_html = f"""
            <img
                src="{image_uri}"
                alt="{escape(project["title"])} thumbnail"
                loading="lazy"
            >
        """
    else:
        image_html = """
            <div class="missing-image">
                IMAGE NOT FOUND
            </div>
        """

    tags_html = "".join(
        f'<span class="project-tag">{escape(tag)}</span>'
        for tag in project["tags"]
    )

    github_url = escape(project["github"], quote=True)

    cards_html += f"""
        <a
            class="project-card-link"
            href="{github_url}"
            target="_blank"
            rel="noopener noreferrer"
            aria-label="View {escape(project["title"])} on GitHub"
        >
            <article class="other-project-card">

                <div class="project-art">
                    {image_html}
                </div>

                <div class="project-content">

                    <h2>{escape(project["title"])}</h2>

                    <p class="project-description">
                        {escape(project["description"])}
                    </p>

                    <div class="project-tags">
                        {tags_html}
                    </div>

                    <div class="project-link">
                        <span>VIEW ON GITHUB</span>
                        <span class="project-link-line"></span>
                    </div>

                </div>

            </article>
        </a>
    """


page_html = f"""
<style>
.other-projects-page {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 1.5rem 0 4rem;
    font-family: 'Inter', sans-serif;
    color: #EDF5F0;
}}

.other-eyebrow {{
    color: #8AD9AD;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    margin-bottom: 0.9rem;
}}

.other-heading {{
    color: #EDF5F0;
    font-family: 'Inter', sans-serif;
    font-size: clamp(2rem, 4vw, 3rem);
    font-weight: 650;
    letter-spacing: -0.045em;
    line-height: 1.1;
    margin: 0 0 1rem;
}}

.other-intro {{
    max-width: 680px;
    color: #B6C4BB;
    font-family: 'Inter', sans-serif;
    font-size: 0.95rem;
    line-height: 1.75;
    margin: 0 0 2.8rem;
}}

.project-grid {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.35rem;
}}

.project-card-link {{
    display: block;
    min-width: 0;
    color: inherit;
    text-decoration: none !important;
    border-radius: 13px;
    outline: none;
}}

.other-project-card {{
    height: 100%;
    min-width: 0;
    overflow: hidden;
    border: 1px solid rgba(139, 177, 150, .17);
    border-radius: 13px;
    background: #0E1712;
    transition:
        transform 220ms ease,
        border-color 220ms ease,
        box-shadow 220ms ease;
}}

.project-card-link:hover .other-project-card,
.project-card-link:focus-visible .other-project-card {{
    transform: translateY(-4px);
    border-color: rgba(67, 201, 133, .48);
    box-shadow: 0 12px 32px rgba(0, 0, 0, .18);
}}

.project-card-link:focus-visible {{
    outline: 2px solid #43C985;
    outline-offset: 4px;
}}

.project-art {{
    height: 190px;
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 1rem;
    background: #142019;
}}

.project-art img {{
    display: block;
    width: 100%;
    height: 100%;
    object-fit: contain;
    transition: transform 300ms ease;
}}

.project-card-link:hover .project-art img {{
    transform: scale(1.045);
}}

.missing-image {{
    color: #82958A;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.08em;
}}

.project-content {{
    min-height: 220px;
    padding: 1.25rem 1.3rem 1.4rem;
    border-top: 1px solid rgba(139, 177, 150, .17);
    display: flex;
    flex-direction: column;
}}

.project-content h2 {{
    color: #EDF5F0;
    font-family: 'Inter', sans-serif;
    font-size: 1rem;
    font-weight: 600;
    line-height: 1.4;
    letter-spacing: -0.02em;
    margin: 0 0 0.65rem;
    transition: color 180ms ease;
}}

.project-card-link:hover .project-content h2 {{
    color: #8AD9AD;
}}

.project-description {{
    color: #B6C4BB;
    font-family: 'Inter', sans-serif;
    font-size: 0.82rem;
    line-height: 1.7;
    margin: 0 0 1rem;
}}

.project-tags {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    margin-top: auto;
    margin-bottom: 1.2rem;
}}

.project-tag {{
    color: #B6C4BB;
    background: #142019;
    border: 1px solid rgba(139, 177, 150, .17);
    border-radius: 4px;
    padding: 0.28rem 0.48rem;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.61rem;
    letter-spacing: 0.01em;
}}

.project-link {{
    display: inline-flex;
    flex-direction: column;
    align-items: flex-start;
    align-self: flex-start;
    gap: 0.35rem;
    color: #8AD9AD;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.68rem;
    font-weight: 500;
    letter-spacing: 0.07em;
    text-decoration: none;
    transition: color 180ms ease;
}}

.project-link-line {{
    display: block;
    width: 100%;
    height: 1px;
    background: #43C985;
    transform: scaleX(0.35);
    transform-origin: left;
    transition: transform 220ms ease;
}}

.project-card-link:hover .project-link {{
    color: #EDF5F0;
}}

.project-card-link:hover .project-link-line {{
    transform: scaleX(1);
}}

@media (max-width: 1000px) {{
    .project-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }}
}}

@media (max-width: 650px) {{
    .other-projects-page {{
        padding-top: 1rem;
    }}

    .project-grid {{
        grid-template-columns: 1fr;
    }}

    .project-art {{
        height: 210px;
    }}

    .project-content {{
        min-height: auto;
    }}
}}

@media (prefers-reduced-motion: reduce) {{
    .other-project-card,
    .project-art img,
    .project-content h2,
    .project-link,
    .project-link-line {{
        transition: none;
    }}
}}
</style>

<div class="other-projects-page">

    <div class="other-eyebrow">
        Additional Work / 01—07
    </div>

    <h1 class="other-heading">Other Projects</h1>

    <p class="other-intro">
        A collection of additional projects spanning data analysis,
        predictive modelling, SQL, and visualisation. These projects
        explore different datasets and analytical approaches beyond
        the three featured portfolio projects.
    </p>

    <div class="project-grid">
        {cards_html}
    </div>

</div>
"""


render_navigation()
st.html(page_html)