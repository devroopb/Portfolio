from pathlib import Path
import base64
import mimetypes
from html import escape

import streamlit as st

from components.styles import load_css


st.set_page_config(
    page_title="Devroop Banerjee | Data Analyst",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_css()

ASSETS_PATH = Path("assets")
RESUME_PATH = ASSETS_PATH / "Devroop_Banerjee_Resume.pdf"
PHOTO_PATH = ASSETS_PATH / "profile.jpeg"
HERO_VISUAL_PATH = ASSETS_PATH / "hero_data_visual.png"

GITHUB = "https://github.com/devroopb"
LINKEDIN = "https://www.linkedin.com/in/devroopb/"
EMAIL = "indroneil20@gmail.com"
OTHER_PROJECTS_PAGE = "pages/other_projects.py"


def image_as_data_uri(path):
    if not path.exists():
        return ""

    mime_type = mimetypes.guess_type(path.name)[0] or "image/jpeg"
    encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:{mime_type};base64,{encoded}"


PROJECTS = [
    {
        "number": "01",
        "name": "Retail Intelligence Dashboard",
        "type": "BUSINESS INTELLIGENCE",
        "description": (
            "An interactive analytics application demonstrating how "
            "retail data can be transformed into actionable business insights."
        ),
        "problem": (
            "Retail businesses need to understand how revenue, margins, "
            "product performance and inventory waste change over time."
        ),
        "solution": (
            "Uses a synthetic retail dataset to demonstrate KPI monitoring, "
            "period comparisons, trend analysis, anomaly detection, revenue "
            "forecasting and AI-assisted management reporting."
        ),
        "demonstrates": (
            "Exploratory analysis, performance measurement, data visualisation, "
            "forecasting and AI integration."
        ),
        "future": (
            "The longer-term goal is to accept different datasets and adapt "
            "the analysis, visualisations and management reports to the "
            "information provided."
        ),
        "data_note": "DEMONSTRATION DATASET · SYNTHETIC RETAIL DATA",
        "stack": ["Python", "Pandas", "Streamlit", "Gemini API"],
        "github": "https://github.com/devroopb/Retail-Intelligence",
        "demo": (
            "https://retail-intelligence-8pxmwhvzbtmiauvbx9ugp4.streamlit.app"
        ),
        "visual": "retail",
    },
    {
        "number": "02",
        "name": "Business Document Assistant",
        "type": "AI & DOCUMENT INTELLIGENCE",
        "description": (
            "An AI-powered document analysis application that retrieves "
            "information from PDF reports, answers questions with source "
            "citations and extracts structured financial data."
        ),
        "problem": (
            "Reviewing lengthy business and financial documents manually "
            "makes it difficult to locate relevant evidence and extract "
            "information consistently."
        ),
        "solution": (
            "Combines document processing, semantic search and retrieval-"
            "augmented generation to find relevant passages, answer "
            "questions with citations and support financial analysis."
        ),
        "demonstrates": (
            "Document processing, semantic search, RAG architecture, "
            "evidence-based AI responses, data extraction and validation."
        ),
        "future": (
            "Expand document coverage and support more flexible analytical "
            "workflows and comparisons across multiple reports."
        ),
        "data_note": "",
        "stack": [
            "Python",
            "RAG",
            "FAISS",
            "Sentence Transformers",
            "Gemini API",
            "Pandas",
        ],
        "github": "https://github.com/devroopb/Business-Document-Assistant",
        "demo": (
            "https://business-document-assistant-as4ynmoah6imxpznmsdjwa.streamlit.app"
        ),
        "visual": "document",
    },
    {
        "number": "03",
        "name": "Reporting Pipeline Legacy Modernisation",
        "type": "DATA ENGINEERING",
        "description": (
            "A modular data migration and modernisation pipeline designed "
            "to move data from legacy sources into structured databases "
            "while validating and reconciling migration results."
        ),
        "problem": (
            "Legacy data workflows can be difficult to maintain, standardise "
            "and validate when information comes from different sources "
            "and formats."
        ),
        "solution": (
            "Implements a modular workflow for data ingestion, schema "
            "discovery, transformation, database migration, validation "
            "and duplicate-aware reconciliation."
        ),
        "demonstrates": (
            "Data integration, database operations, modular architecture, "
            "data quality checks, reconciliation and automated testing."
        ),
        "future": (
            "Extend connector support and migration workflows to make "
            "the architecture more adaptable across database systems."
        ),
        "data_note": "",
        "stack": [
            "Python",
            "Pandas",
            "SQLAlchemy",
            "SQLite",
            "Streamlit",
            "Pytest",
        ],
        "github": (
            "https://github.com/devroopb/Reporting-Pipeline-Legacy-Modernisation"
        ),
        "demo": (
            "https://reporting-pipeline-legacy-modernisation-pdrwcpualekxht3u4czrge.streamlit.app"
        ),
        "visual": "pipeline",
    },
]


CASE_STUDIES = [
    {
        "number": "01",
        "category": "BUSINESS INTELLIGENCE",
        "title": "Retail Intelligence Dashboard",
        "intro": (
            "Turning retail performance data into a clearer picture of "
            "financial health, operational trends and potential business concerns."
        ),
        "business_problem": (
            "Retail managers need to understand more than total sales. "
            "Revenue, cost of goods sold, gross profit, margins and inventory "
            "waste all influence operational performance. Looking at these "
            "measures independently can make it harder to identify developing "
            "problems or understand where performance is changing."
        ),
        "approach": (
            "I developed an interactive Streamlit dashboard that brings "
            "financial, product, regional and waste analysis into one place. "
            "Users can filter by date range, region and category, compare "
            "complete calendar months, investigate consecutive declines "
            "and examine performance across different parts of the business."
        ),
        "methodology": [
            (
                "Performance measurement",
                "Calculated revenue, COGS, gross profit, gross margin, "
                "waste costs and waste rates."
            ),
            (
                "Trend analysis",
                "Compared complete calendar months and identified "
                "consecutive declines across products, categories and regions."
            ),
            (
                "Anomaly detection",
                "Applied the Interquartile Range method to daily revenue, "
                "gross profit and waste costs to flag unusual observations."
            ),
            (
                "Forecasting",
                "Used Holt's linear trend or Holt-Winters exponential "
                "smoothing, depending on available historical data, to "
                "estimate revenue for the following three months."
            ),
            (
                "AI-assisted reporting",
                "Integrated Gemini to generate management reports from "
                "the dashboard's calculated metrics and analytical results."
            ),
        ],
        "business_value": (
            "The dashboard demonstrates how managers could monitor financial "
            "performance, investigate changing margins, identify unusual "
            "waste patterns and use forecasts as an additional planning input. "
            "It brings several analytical workflows together rather than "
            "requiring separate manual reviews."
        ),
        "findings": (
            "In the synthetic 2025 demonstration data, the dashboard reports "
            "28,196.4 in revenue, 11,134.2 in gross profit and a 39.49% gross "
            "margin. Pantry is the highest-revenue category in this example, "
            "and Nanaimo is the highest-revenue region. These figures "
            "illustrate the dashboard's analytical outputs, not the results "
            "of a real retail business."
        ),
        "limitations": (
            "The dataset is fictional and programmatically generated. "
            "The results are illustrative and do not represent an actual "
            "retail business. Currency is unspecified. Forecasts are estimates, "
            "anomalies are unusual observations rather than confirmed "
            "operational problems, and AI-generated reports require human review."
        ),
        "stack": (
            "Python · Pandas · Streamlit · Statsmodels · Google Gemini API"
        ),
        "images": [
            (
                "rid/main.png",
                "Dashboard overview",
                "Retail Intelligence Dashboard overview",
            ),
            (
                "rid/financial performance.jpg",
                "Financial performance",
                "Retail financial performance analysis",
            ),
            (
                "rid/monthly revenue trend forecast.jpg",
                "Revenue trends and forecasting",
                "Retail monthly revenue trend forecast",
            ),
        ],
        "github": "https://github.com/devroopb/Retail-Intelligence",
        "demo": (
            "https://retail-intelligence-8pxmwhvzbtmiauvbx9ugp4.streamlit.app"
        ),
    },
    {
        "number": "02",
        "category": "AI & DOCUMENT INTELLIGENCE",
        "title": "Business Document Assistant",
        "intro": (
            "Making large document collections easier to search, understand "
            "and analyse, with answers grounded in source material."
        ),
        "business_problem": (
            "Business and financial documents can contain hundreds of pages "
            "of information. Manually locating relevant passages, checking "
            "figures and extracting comparable information takes time and "
            "can make consistent analysis difficult."
        ),
        "approach": (
            "I built a document analysis application that processes PDFs, "
            "creates searchable semantic representations and uses retrieved "
            "document passages to support AI-generated answers. It also "
            "extracts structured financial information and calculates "
            "financial measures using Python."
        ),
        "methodology": [
            (
                "Document processing",
                "Extracted PDF text with PyPDF and divided it into overlapping "
                "chunks to preserve context."
            ),
            (
                "Semantic retrieval",
                "Generated local embeddings with Sentence Transformers "
                "and indexed them with FAISS for similarity search."
            ),
            (
                "Evidence-based answers",
                "Used Gemini to answer questions from retrieved passages, "
                "including document names and page references, with "
                "insufficient-evidence handling."
            ),
            (
                "Duplicate detection",
                "Applied SHA-256 content hashing to identify byte-identical "
                "PDFs and exclude subsequent copies from analysis."
            ),
            (
                "Financial analysis",
                "Extracted financial figures, standardised and checked "
                "the resulting data with Pandas, and calculated financial "
                "ratios and measures using Python."
            ),
        ],
        "business_value": (
            "The application demonstrates how teams could locate information "
            "across lengthy reports, inspect supporting passages and organise "
            "financial figures for further analysis. Keeping source references "
            "visible makes it easier to review the evidence behind an answer."
        ),
        "findings": (
            "The application uses SHA-256 hashing to identify byte-identical "
            "PDFs, preventing repeated copies from being included in the "
            "document collection more than once. It also supports multilingual "
            "document retrieval: questions can be asked in a different language "
            "from the source document, with answers grounded in retrieved "
            "passages and their document/page references. Retrieval quality "
            "can vary with the language and document structure."
        ),
        "limitations": (
            "Scanned and handwritten PDFs require OCR, which is not currently "
            "implemented. Retrieval quality varies with document structure "
            "and language. Financial extraction primarily targets common "
            "US and Canadian reporting conventions. Exact duplicate detection "
            "does not necessarily identify visually identical PDFs with "
            "different underlying file contents. Calculated results should "
            "be checked against source documents."
        ),
        "stack": (
            "Python · Streamlit · PyPDF · Sentence Transformers · FAISS · "
            "Google Gemini API · Pandas · NumPy"
        ),
        "images": [
            (
                "bda/Homescreen.jpg",
                "Application overview",
                "Business Document Assistant home screen",
            ),
            (
                "bda/RAG Question-Answer Interface.jpg",
                "Document question answering with source evidence",
                "Business Document Assistant RAG question answering interface",
            ),
            (
                "bda/Calculated Metrics 1.jpg",
                "Calculated financial metrics",
                "Business Document Assistant calculated financial metrics",
            ),
        ],
        "github": "https://github.com/devroopb/Business-Document-Assistant",
        "demo": (
            "https://business-document-assistant-as4ynmoah6imxpznmsdjwa.streamlit.app"
        ),
    },
    {
        "number": "03",
        "category": "DATA ENGINEERING",
        "title": "Reporting Pipeline – Legacy Modernisation",
        "intro": (
            "A modular approach to modernising legacy data workflows, "
            "with data quality checks and post-migration reconciliation."
        ),
        "business_problem": (
            "Legacy systems often contain inconsistent schemas, incomplete "
            "records, duplicates and varying data formats. Simply transferring "
            "records into a new database does not establish that the data "
            "is complete, valid or correctly migrated."
        ),
        "approach": (
            "I developed a modular pipeline that separates reusable "
            "processing engines from the Streamlit interface. Dataset-specific "
            "configuration is kept separate from the underlying ingestion, "
            "profiling, mapping, transformation, validation and migration logic."
        ),
        "methodology": [
            (
                "Ingestion and profiling",
                "Import data from supported file and database sources, "
                "discover schemas, inspect data types and assess completeness, "
                "uniqueness and data quality."
            ),
            (
                "Mapping and transformation",
                "Use configurable schema mappings and deterministic "
                "transformations to standardise source records."
            ),
            (
                "Validation",
                "Apply configurable quality checks and separate accepted "
                "records from rejected or quarantined records."
            ),
            (
                "Controlled migration",
                "Use parameterised SQL and batched inserts, transaction "
                "management, rollback, savepoints and individual record "
                "retries to isolate failures."
            ),
            (
                "Reconciliation",
                "Compare accepted source records with destination records, "
                "accounting for duplicates and identifying missing records."
            ),
        ],
        "business_value": (
            "The pipeline demonstrates a controlled migration workflow "
            "where data quality and record-level outcomes remain visible. "
            "Migration accounting and reconciliation help identify missing "
            "records and isolate failures instead of treating a completed "
            "transfer as proof of a successful migration."
        ),
        "findings": (
            "The pipeline was tested with the NASA July 1995 web server log, "
            "containing approximately 1.5 million log records. Processing a "
            "dataset of this size called for a more memory-conscious approach: "
            "records are handled in batches, while reconciliation uses "
            "SQLite-side grouped comparisons to account for duplicates and "
            "identify missing records without loading the full destination "
            "into Python memory."
        ),
        "limitations": (
            "The current application workflow generates a SQLite database "
            "export. The architecture is modular and designed to allow "
            "additional database connectors, but SQLite is the currently "
            "supported application workflow."
        ),
        "stack": (
            "Python · Pandas · SQLAlchemy · SQLite · Streamlit · Plotly · Pytest"
        ),
        "images": [
            (
                "rplm/Homepage.jpg",
                "Pipeline overview",
                "Reporting Pipeline homepage",
            ),
            (
                "rplm/Database Migration.jpg",
                "Database migration",
                "Reporting Pipeline database migration",
            ),
            (
                "rplm/Migration + Reconciliation.jpg",
                "Migration and reconciliation results",
                "Reporting Pipeline migration and reconciliation",
            ),
        ],
        "github": (
            "https://github.com/devroopb/Reporting-Pipeline-Legacy-Modernisation"
        ),
        "demo": (
            "https://reporting-pipeline-legacy-modernisation-pdrwcpualekxht3u4czrge.streamlit.app"
        ),
    },
]


def project_visual(kind):
    visuals = {
        "retail": """
        <div class="visual retail-visual">
            <div class="visual-label">PERFORMANCE OVERVIEW</div>
            <div class="retail-kpis">
                <div class="retail-kpi">
                    <small>REVENUE</small>
                    <strong>28.2K</strong>
                </div>
                <div class="retail-kpi">
                    <small>GROSS MARGIN</small>
                    <strong>39.5%</strong>
                </div>
                <div class="retail-kpi">
                    <small>WASTE</small>
                    <strong>2.4K</strong>
                </div>
            </div>
            <div class="chart-bars">
                <i style="height:35%"></i>
                <i style="height:52%"></i>
                <i style="height:43%"></i>
                <i style="height:70%"></i>
                <i style="height:61%"></i>
                <i style="height:88%"></i>
                <i style="height:76%"></i>
                <i style="height:100%"></i>
            </div>
            <div class="chart-line"></div>
            <div class="visual-foot">REVENUE · MARGIN · INVENTORY</div>
        </div>
        """,
        "document": """
        <div class="visual document-visual">
            <div class="document-orbit"></div>
            <div class="document-sheet">
                <div class="document-top">FINANCIAL REPORT</div>
                <div class="document-rule"></div>
                <div class="document-line long"></div>
                <div class="document-line medium"></div>
                <div class="document-line short"></div>
                <div class="document-highlight">AI-ASSISTED ANALYSIS</div>
                <div class="document-line medium"></div>
                <div class="document-line long"></div>
                <div class="document-line short"></div>
            </div>
        </div>
        """,
        "pipeline": """
        <div class="visual pipeline-visual">
            <div class="pipeline-node source-node">SOURCE</div>
            <div class="pipeline-connector"></div>
            <div class="pipeline-node process-node">TRANSFORM</div>
            <div class="pipeline-connector"></div>
            <div class="pipeline-node target-node">DATABASE</div>
            <div class="pipeline-caption">INGEST · VALIDATE · RECONCILE</div>
        </div>
        """,
    }

    return visuals[kind]


def render_project(project):
    tags = "".join(
        f'<span class="tech-tag">{escape(tag)}</span>'
        for tag in project["stack"]
    )

    data_note = ""

    if project["data_note"]:
        data_note = f"""
        <div class="project-data-note">
            <span class="data-note-dot"></span>
            {escape(project["data_note"])}
        </div>
        """

    details = f"""
        <div class="project-reveal-section">
            <span class="project-detail-label">THE BUSINESS PROBLEM</span>
            <p>{escape(project["problem"])}</p>
        </div>
        <div class="project-reveal-section">
            <span class="project-detail-label">THE APPROACH</span>
            <p>{escape(project["solution"])}</p>
        </div>
        <div class="project-reveal-section">
            <span class="project-detail-label">WHAT IT DEMONSTRATES</span>
            <p>{escape(project["demonstrates"])}</p>
        </div>
        <div class="project-reveal-section">
            <span class="project-detail-label">FUTURE DEVELOPMENT</span>
            <p>{escape(project["future"])}</p>
        </div>
        {data_note}
        <div class="project-reveal-tags">{tags}</div>
    """

    return f"""
    <article class="project-card" tabindex="0">
        <div class="project-art">
            {project_visual(project["visual"])}
            <span class="project-number">{project["number"]}</span>
            <span class="project-art-index">FEATURED PROJECT</span>
        </div>

        <div class="project-content">
            <div class="eyebrow">{escape(project["type"])}</div>
            <h3>{escape(project["name"])}</h3>
            <p class="project-description">
                {escape(project["description"])}
            </p>
            <div class="project-card-hint">
                <span>EXPLORE PROJECT DETAILS</span>
                <span class="hint-line"></span>
            </div>
        </div>

        <div class="project-footer">
            <a href="{project["demo"]}" target="_blank"
               rel="noopener noreferrer">LIVE DEMO</a>
            <a href="{project["github"]}" target="_blank"
               rel="noopener noreferrer">SOURCE CODE</a>
        </div>

        <div class="project-reveal">
            <div class="project-reveal-heading">
                <span class="eyebrow">PROJECT OVERVIEW</span>
                <span class="project-reveal-number">{project["number"]}</span>
            </div>
            <div class="project-reveal-content">{details}</div>
        </div>
    </article>
    """


def render_methodology(items):
    return "".join(
        f"""
        <div class="method-item">
            <span class="method-heading">{escape(heading)}</span>
            <p>{escape(description)}</p>
        </div>
        """
        for heading, description in items
    )


def render_gallery(study):
    images = []

    for index, (image_path, caption, alt) in enumerate(
        study["images"], start=1
    ):
        image_uri = image_as_data_uri(ASSETS_PATH / image_path)

        if image_uri:
            images.append({
                "index": index,
                "uri": image_uri,
                "caption": caption,
                "alt": alt,
            })

    if not images:
        return ""

    gallery_id = f'gallery-{study["number"]}'
    thumbnails = []
    lightboxes = []

    for position, image in enumerate(images):
        image_id = f'image-{study["number"]}-{image["index"]}'

        previous_image = images[position - 1] if position > 0 else images[-1]
        next_image = (
            images[position + 1]
            if position < len(images) - 1
            else images[0]
        )

        previous_id = (
            f'image-{study["number"]}-{previous_image["index"]}'
        )
        next_id = f'image-{study["number"]}-{next_image["index"]}'

        thumbnails.append(
            f"""
            <a class="gallery-thumb" href="#{image_id}"
               aria-label="View {escape(image["caption"])}">
                <img src="{image["uri"]}" alt="{escape(image["alt"])}">
                <span>{escape(image["caption"])}</span>
            </a>
            """
        )

        lightboxes.append(
            f"""
            <div class="gallery-lightbox" id="{image_id}">
                <a class="lightbox-backdrop" href="#{gallery_id}"
                   aria-label="Close image viewer"></a>

                <div class="lightbox-content">
                    <div class="lightbox-top">
                        <span>{escape(image["caption"])}</span>
                        <a class="lightbox-close" href="#{gallery_id}"
                           aria-label="Close image viewer">CLOSE</a>
                    </div>

                    <img src="{image["uri"]}" alt="{escape(image["alt"])}">

                    <div class="lightbox-controls">
                        <a href="#{previous_id}">PREVIOUS</a>
                        <span>{position + 1:02d} / {len(images):02d}</span>
                        <a href="#{next_id}">NEXT</a>
                    </div>
                </div>
            </div>
            """
        )

    return f"""
    <div class="gallery-wrap" id="{gallery_id}">
        <div class="gallery-heading">
            <span class="case-label">PROJECT SCREENSHOTS</span>
            <span class="gallery-hint">SELECT AN IMAGE TO ENLARGE</span>
        </div>

        <div class="case-gallery">
            {"".join(thumbnails)}
        </div>

        {"".join(lightboxes)}
    </div>
    """


def render_case_study(study):
    gallery = render_gallery(study)
    methodology = render_methodology(study["methodology"])

    return f"""
    <article class="case-study" id="case-{study["number"]}">
        <div class="case-study-top">
            <div>
                <div class="eyebrow">{escape(study["category"])}</div>
                <h3>{escape(study["title"])}</h3>
            </div>
            <span class="case-number">{study["number"]}</span>
        </div>

        <p class="case-intro">{escape(study["intro"])}</p>

        {gallery}

        <div class="case-content-grid">
            <div class="case-main">
                <div class="case-section">
                    <span class="case-label">THE BUSINESS PROBLEM</span>
                    <p>{escape(study["business_problem"])}</p>
                </div>

                <div class="case-section">
                    <span class="case-label">THE SOLUTION</span>
                    <p>{escape(study["approach"])}</p>
                </div>

                <div class="case-section">
                    <span class="case-label">ANALYTICAL & TECHNICAL APPROACH</span>
                    {methodology}
                </div>

                <div class="case-section">
                    <span class="case-label">RESULTS & OBSERVATIONS</span>
                    <p>{escape(study["findings"])}</p>
                </div>
            </div>

            <aside class="case-sidebar">
                <div class="case-side-block">
                    <span class="case-label">BUSINESS RELEVANCE</span>
                    <p>{escape(study["business_value"])}</p>
                </div>

                <div class="case-side-block">
                    <span class="case-label">DATA & LIMITATIONS</span>
                    <p>{escape(study["limitations"])}</p>
                </div>

                <div class="case-side-block">
                    <span class="case-label">TECHNOLOGY</span>
                    <p class="case-stack">{escape(study["stack"])}</p>
                </div>

                <div class="case-links">
                    <a href="{study["demo"]}" target="_blank"
                       rel="noopener noreferrer">LIVE DEMO</a>
                    <a href="{study["github"]}" target="_blank"
                       rel="noopener noreferrer">SOURCE CODE</a>
                </div>
            </aside>
        </div>
    </article>
    """


def render_navigation():
    nav_brand, nav_links, nav_other, nav_resume = st.columns(
        [1.1, 4.5, 1.4, 1.2],
        vertical_alignment="center",
    )

    with nav_brand:
        st.html(
            '<div class="brand">Devroop <span>Banerjee.</span></div>'
        )

    with nav_links:
        st.html("""
        <div class="nav-links">
            <a href="#projects">FEATURED PROJECTS</a>
            <a href="#case-studies">CASE STUDIES</a>
            <a href="#about">ABOUT</a>
            <a href="#contact">CONTACT</a>
        </div>
        """)

    with nav_other:
        st.page_link(
            OTHER_PROJECTS_PAGE,
            label="OTHER PROJECTS",
            icon=None,
        )

    with nav_resume:
        if RESUME_PATH.exists():
            st.download_button(
                "RESUME",
                data=RESUME_PATH.read_bytes(),
                file_name="Devroop_Banerjee_Resume.pdf",
                mime="application/pdf",
                key="nav_resume_download",
            )


def render_homepage():
    render_navigation()

    hero_uri = image_as_data_uri(HERO_VISUAL_PATH)
    if hero_uri:
        hero_art_media = f"""
            <img
                src="{hero_uri}"
                alt="Translucent 3D emerald data analytics visualization"
            >
        """
    else:
        hero_art_media = """
            <div class="about-photo-placeholder">
                <span>HERO VISUAL NOT FOUND</span>
                <small>Expected: assets/hero_data_visual.jpg</small>
            </div>
        """

    st.html(f"""
    <section class="hero" id="home">
        <div class="hero-copy">
            <div class="eyebrow hero-eyebrow">
                <span class="status-dot"></span>
                DATA ANALYST · BI & ANALYTICS
            </div>

            <h1>Making data<br>work for <span>business.</span></h1>

            <p class="hero-description">
                I turn business and operational data into clear insights,
                reliable reporting and practical solutions. Combining hands-on
                business experience with Python, SQL, Excel and analytical
                development, I help organisations understand performance,
                improve processes and make better-informed decisions.
            </p>

            <div class="hero-actions">
                <a class="primary-button" href="#projects">
                    EXPLORE MY WORK
                </a>
                <a class="text-button" href="#about">
                    ABOUT ME
                </a>
            </div>

            <div class="hero-location">
                VICTORIA, BC, CANADA
                <span>·</span>
                OPEN TO OPPORTUNITIES
            </div>
        </div>

        <div class="hero-art">
            <div class="hero-glow"></div>
            {hero_art_media}
            <div class="hero-art-caption">
                A CLEARER VIEW OF THE BIGGER PICTURE.
            </div>
        </div>
    </section>
    """)

    st.html("""
    <div class="skills-strip">
        <span>PYTHON</span><i></i>
        <span>SQL</span><i></i>
        <span>EXCEL</span><i></i>
        <span>DATA ANALYTICS</span><i></i>
        <span>DATA VISUALISATION</span><i></i>
        <span>BUSINESS INTELLIGENCE</span><i></i>
        <span>AI INTEGRATION</span>
    </div>
    """)

    project_cards = "".join(
        render_project(project)
        for project in PROJECTS
    )

    st.html(f"""
    <section class="section projects-section" id="projects">
        <div class="section-heading">
            <div>
                <div class="eyebrow">FEATURED PROJECTS · 01—03</div>
                <h2>Projects that turn<br>
                    <span>ideas into outcomes.</span>
                </h2>
            </div>

            <p>
                Three end-to-end applications exploring business intelligence,
                AI-powered document analysis and data engineering.
            </p>
        </div>

        <div class="projects-grid">
            {project_cards}
        </div>
    </section>
    """)

    case_studies = "".join(
        render_case_study(study)
        for study in CASE_STUDIES
    )

    st.html(f"""
    <section class="section case-studies-section" id="case-studies">
        <div class="section-heading">
            <div>
                <div class="eyebrow">BEHIND THE PROJECTS · 01—03</div>
                <h2>From analysis<br>
                    <span>to application.</span>
                </h2>
            </div>

            <p>
                A closer look at the business problems, analytical methods,
                technical decisions and results behind each project.
            </p>
        </div>

        <div class="case-studies-list">
            {case_studies}
        </div>
    </section>
    """)

    st.html("""
    <div class="mini-project-promo">
        <div>
            <div class="eyebrow">BEYOND THE FEATURED WORK</div>
            <h3>More experiments. Smaller builds. Other ideas.</h3>
            <p>A collection of additional projects and practical explorations.</p>
        </div>
    </div>
    """)

    other_link_col, _ = st.columns([1.5, 5])

    with other_link_col:
        st.page_link(
            OTHER_PROJECTS_PAGE,
            label="EXPLORE OTHER PROJECTS",
            icon=None,
        )

    photo_uri = image_as_data_uri(PHOTO_PATH)

    if photo_uri:
        photo_markup = f"""
        <div class="about-portrait">
            <img
                src="{photo_uri}"
                alt="Devroop Banerjee speaking at a conference podium"
            >
        </div>
        """
    else:
        photo_markup = """
        <div class="about-photo-placeholder">
            <span>PHOTO NOT FOUND</span>
            <small>Expected: assets/profile.jpeg</small>
        </div>
        """

    st.html(f"""
    <section class="section about-section" id="about">
        <div class="eyebrow">ABOUT ME</div>

        <div class="about-grid">
            <div class="about-visual-column">
                {photo_markup}
            </div>

            <div class="about-copy-column">
                <h2>
                    Business understanding<br>
                    meets <span>technical thinking.</span>
                </h2>

                <div class="about-copy">
                    <p>
                        I studied Computer Science at the University of
                        Victoria, with a minor in Mathematics. I got interested
                        in analytics through the practical side of business:
                        understanding what the numbers are saying and using
                        them to make better decisions.
                    </p>

                    <p>
                        At Pepper's Foods, I worked with sales, purchasing,
                        inventory and waste data as part of day-to-day
                        operations. Using Excel and a close understanding of
                        the business, I helped support work that contributed
                        to a 15% increase in revenue and a 30% reduction in
                        produce waste.
                    </p>

                    <p>
                        At Blockcerts, I worked on an ESG scoring system and
                        AI-integrated functionality. That experience involved
                        working through requirements, checking calculations
                        and system behaviour, investigating issues and helping
                        turn technical decisions into something useful.
                    </p>

                    <p>
                        Since then, I've built projects in business intelligence,
                        document analysis and data engineering. I enjoy taking
                        a messy or time-consuming problem, working out what the
                        data can tell us, and building something practical
                        around it.
                    </p>

                    <p>
                        I'm now looking for opportunities in data analytics,
                        business intelligence, business analysis and reporting.
                    </p>
                </div>
            </div>
        </div>

        <div class="about-facts">
            <div>
                <span>EDUCATION</span>
                <strong>BSc Computer Science · Mathematics minor</strong>
                <small>University of Victoria</small>
                <strong></strong>
                <strong>Google Data Analytics Professional Certificate</strong>
                <small>Coursera</small>
            </div>

            <div>
                <span>BUSINESS EXPERIENCE</span>
                <strong>Business Operations</strong>
                <small>Sales, inventory, purchasing and waste analysis</small>
            </div>

            <div>
                <span>TECHNICAL EXPERIENCE</span>
                <strong>Analytics & Development</strong>
                <small>SQL, Excel, Python, Power BI/Tableau, data cleaning, exploratory data analysis, statistical analysis, data visualisation, dashboard development and KPI analysis</small>
            </div>
        </div>
    </section>
    """)

    st.html("""
    <section class="section contact-section" id="contact">
        <div class="eyebrow">GET IN TOUCH</div>

        <h2>
            Let's make something<br>
            <span>meaningful with data.</span>
        </h2>

        <p class="contact-intro">
            I'm open to Data Analyst, Business Intelligence, Business Analyst,
            Reporting and related opportunities in Canada.
        </p>

        <a class="primary-button contact-email"
           href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=indroneil20%40gmail.com"
           target="_blank" rel="noopener noreferrer">
            GET IN TOUCH
        </a>

        <div class="contact-links">
            <a href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=indroneil20%40gmail.com"
               target="_blank" rel="noopener noreferrer">EMAIL</a>
            <a href="https://www.linkedin.com/in/devroopb/"
               target="_blank" rel="noopener noreferrer">LINKEDIN</a>
            <a href="https://github.com/devroopb"
               target="_blank" rel="noopener noreferrer">GITHUB</a>
        </div>

        <div class="phone-list">
            <span>250-986-7114</span>
            <span>778-650-7114</span>
            <span>+91 8777 3444 28</span>
        </div>
    </section>
    """)

    st.html("""
    <footer class="site-footer">
        <span>© 2026 DEVROOP BANERJEE</span>
        <span>BUILT WITH PURPOSE · POWERED BY DATA</span>
        <a href="#home">BACK TO TOP</a>
    </footer>
    """)


render_homepage()