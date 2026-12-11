import streamlit as st


def load_css():
    st.html("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Inter:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #080D0B;
        --surface: #0E1712;
        --surface2: #142019;
        --border: rgba(139, 177, 150, .17);
        --border-hover: rgba(67, 201, 133, .42);
        --green: #43C985;
        --green-soft: #8AD9AD;
        --text: #EDF5F0;
        --muted: #B6C4BB;
        --muted-dim: #82958A;
        --amber: #F59E0B;
        --sans: 'Inter', sans-serif;
        --mono: 'IBM Plex Mono', monospace;
    }

    * {
        box-sizing: border-box;
    }

    html {
        scroll-behavior: smooth;
        scroll-padding-top: 35px;
    }

    body {
        background: var(--bg);
    }

    .stApp {
        background:
            radial-gradient(ellipse at 78% 5%, rgba(37, 91, 58, .16), transparent 34%),
            radial-gradient(ellipse at 8% 55%, rgba(28, 65, 43, .08), transparent 38%),
            var(--bg);
        color: var(--text);
        font-family: var(--sans);
    }

    [data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    [data-testid="stSidebar"],
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="stSidebarNav"],
    #MainMenu,
    footer {
        display: none !important;
    }

    .block-container {
        max-width: 1240px;
        padding: 0 3rem 2rem;
    }

    p {
        color: var(--muted);
        line-height: 1.85;
    }

    a {
        text-decoration: none !important;
    }

    a:focus-visible,
    button:focus-visible,
    .project-card:focus-visible {
        outline: 2px solid var(--green-soft) !important;
        outline-offset: 4px !important;
    }

    /* Navigation */

    .brand {
        font-family: var(--sans);
        font-size: 20px;
        font-weight: 700;
        color: var(--text) !important;
        letter-spacing: -.8px;
        white-space: nowrap;
    }

    .brand span {
        color: var(--green);
    }

    .nav-links {
        display: flex;
        align-items: center;
        justify-content: flex-end;
        gap: 22px;
    }

    .nav-links a {
        position: relative;
        color: var(--muted) !important;
        font: 500 9px var(--sans);
        letter-spacing: .8px;
        white-space: nowrap;
        transition: color .25s ease;
    }

    .nav-links a::after,
    div[data-testid="stPageLink"] a::after {
        content: "";
        position: absolute;
        bottom: -7px;
        left: 0;
        width: 0;
        height: 1px;
        background: var(--green);
        transition: width .25s ease;
    }

    .nav-links a:hover,
    div[data-testid="stPageLink"] a:hover {
        color: var(--green-soft) !important;
    }

    .nav-links a:hover::after,
    div[data-testid="stPageLink"] a:hover::after {
        width: 100%;
    }

    div[data-testid="stPageLink"] {
        margin: 0 !important;
        padding: 0 !important;
    }

    div[data-testid="stPageLink"] a {
        position: relative;
        display: inline-flex !important;
        color: var(--muted) !important;
        font: 500 10px var(--sans) !important;
        letter-spacing: 1px;
        text-decoration: none !important;
        padding: 0 !important;
        min-height: 0 !important;
        background: transparent !important;
        border: 0 !important;
        transition: color .25s ease;
    }

    div[data-testid="stPageLink"] a:hover {
        background: transparent !important;
    }

    div[data-testid="stPageLink"] a svg {
        display: none !important;
    }

    div[data-testid="stDownloadButton"] {
        margin: 0 !important;
        width: auto !important;
    }

    div[data-testid="stDownloadButton"] button {
        min-height: 0 !important;
        padding: 10px 15px !important;
        border: 1px solid rgba(67, 201, 133, .45) !important;
        border-radius: 2px !important;
        color: var(--green-soft) !important;
        background: rgba(13, 27, 18, .55) !important;
        font: 500 10px var(--sans) !important;
        letter-spacing: 1px;
        white-space: nowrap;
        box-shadow: 0 0 12px rgba(67, 201, 133, .16),
                    0 0 24px rgba(67, 201, 133, .07);
        transition: background .25s ease, border-color .25s ease,
                    color .25s ease, box-shadow .25s ease;
    }

    div[data-testid="stDownloadButton"] button:hover {
        background: rgba(36, 79, 51, .4) !important;
        border-color: var(--green) !important;
        color: white !important;
        box-shadow: 0 0 16px rgba(67, 201, 133, .28),
                    0 0 30px rgba(67, 201, 133, .12);
    }

    /* Shared typography */

    .eyebrow {
        font: 10px var(--mono);
        letter-spacing: 1.5px;
        color: var(--green-soft);
        text-transform: uppercase;
    }

    h2 {
        font: 700 clamp(34px, 4vw, 50px)/1.15 var(--sans);
        letter-spacing: -2px;
        color: var(--text);
        margin: 18px 0 0;
    }

    h2 span {
        color: var(--green-soft);
    }

    /* Hero */

    .hero {
        min-height: 510px;
        display: grid;
        grid-template-columns: 1fr 1fr;
        align-items: center;
        gap: 20px;
        padding: 28px 0 65px;
    }

    .hero-copy {
        position: relative;
        z-index: 2;
    }

    .hero-eyebrow {
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .status-dot {
        width: 7px;
        height: 7px;
        flex: 0 0 7px;
        border-radius: 50%;
        background: var(--green);
        box-shadow: 0 0 12px rgba(67, 201, 133, .65);
        animation: status-pulse 3s ease-in-out infinite;
    }

    @keyframes status-pulse {
        0%, 100% { box-shadow: 0 0 7px rgba(67, 201, 133, .35); }
        50% { box-shadow: 0 0 15px rgba(67, 201, 133, .8); }
    }

    .hero h1 {
        font: 700 clamp(46px, 5.4vw, 74px)/1.08 var(--sans);
        letter-spacing: -3.8px;
        color: var(--text);
        margin: 27px 0 20px;
    }

    .hero h1 span {
        color: var(--green-soft);
    }

    .hero-description {
        max-width: 530px;
        font-size: 14px;
        line-height: 1.9;
    }

    .hero-actions {
        display: flex;
        align-items: center;
        gap: 30px;
        margin-top: 32px;
    }

    .primary-button {
        position: relative;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        padding: 15px 21px;
        color: #07110b !important;
        background: var(--green);
        border: 1px solid var(--green);
        font: 600 10px var(--sans);
        letter-spacing: 1px;
        transition: background .25s ease, border-color .25s ease,
                    transform .25s ease, box-shadow .25s ease;
    }

    .primary-button:hover {
        background: var(--green-soft);
        border-color: var(--green-soft);
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(67, 201, 133, .12);
    }

    .text-button {
        position: relative;
        display: inline-block;
        color: var(--muted) !important;
        font: 600 10px var(--sans);
        letter-spacing: 1px;
        padding: 8px 0;
        transition: color .25s ease;
    }

    .text-button::after,
    .project-footer a::after,
    .contact-links a::after,
    .site-footer a::after,
    .case-links a::after,
    .case-back-link::after {
        content: "";
        position: absolute;
        bottom: 2px;
        left: 0;
        width: 0;
        height: 1px;
        background: var(--green);
        transition: width .25s ease;
    }

    .text-button:hover {
        color: var(--green-soft) !important;
    }

    .text-button:hover::after,
    .project-footer a:hover::after,
    .contact-links a:hover::after,
    .site-footer a:hover::after,
    .case-links a:hover::after,
    .case-back-link:hover::after {
        width: 100%;
    }

    .hero-location {
        margin-top: 48px;
        color: var(--muted);
        font: 9px var(--mono);
        letter-spacing: 1.2px;
    }

    .hero-location span {
        color: var(--green);
        padding: 0 8px;
    }

    .hero-art {
        height: 440px;
        position: relative;
        overflow: hidden;
        display: flex;
        align-items: center;
        justify-content: center;
        isolation: isolate;
        background: transparent;
    }

    .hero-art img {
        display: block;
        width: 100%;
        height: 100%;
        object-fit: contain;
        object-position: center;
        position: relative;
        z-index: 1;
        filter: brightness(1.06) contrast(1.04);
        -webkit-mask-image:
            radial-gradient(ellipse at center, #000 58%, rgba(0, 0, 0, .55) 78%, transparent 98%);
        mask-image:
            radial-gradient(ellipse at center, #000 58%, rgba(0, 0, 0, .55) 78%, transparent 98%);
    }

    .hero-glow {
        position: absolute;
        width: 320px;
        height: 320px;
        right: 12%;
        top: 12%;
        border-radius: 50%;
        background: rgba(67, 201, 133, .14);
        filter: blur(70px);
        pointer-events: none;
        z-index: 0;
    }

    .hero-art-caption {
        position: absolute;
        bottom: 22px;
        right: 15px;
        z-index: 2;
        color: var(--muted);
        font: 9px var(--mono);
        letter-spacing: 1.5px;
    }

    /* Skills */

    .skills-strip {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
        padding: 23px 0;
        border-top: 1px solid var(--border);
        border-bottom: 1px solid var(--border);
        color: var(--muted);
        font: 9px var(--mono);
        letter-spacing: 1.1px;
        flex-wrap: wrap;
    }

    .skills-strip i {
        width: 4px;
        height: 4px;
        background: var(--green);
        border-radius: 50%;
    }

    /* Sections */

    .section {
        padding: 100px 0 45px;
    }

    .section-heading {
        display: grid;
        grid-template-columns: 1.2fr .8fr;
        align-items: end;
        gap: 50px;
        margin-bottom: 38px;
    }

    .section-heading .eyebrow,
    .about-section > .eyebrow {
        font-family: var(--sans);
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 1.1px;
    }

    .section-heading p {
        max-width: 390px;
        margin-bottom: 6px;
        font-size: 13px;
    }

    /* Featured project cards */

    .projects-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 19px;
        align-items: stretch;
    }

    .project-card {
        min-width: 0;
        min-height: 390px;
        position: relative;
        display: flex;
        flex-direction: column;
        overflow: hidden;
        isolation: isolate;
        background: linear-gradient(145deg, rgba(17, 29, 21, .98), rgba(10, 18, 13, .98));
        border: 1px solid var(--border);
        transition: border-color .3s ease, transform .3s ease, box-shadow .3s ease;
    }

    .project-card:hover,
    .project-card:focus-within {
        border-color: var(--border-hover);
        transform: translateY(-4px);
        box-shadow: 0 18px 45px rgba(0, 0, 0, .2);
    }

    .project-art {
        height: 175px;
        flex: 0 0 175px;
        position: relative;
        overflow: hidden;
        background:
            radial-gradient(ellipse at 50% 45%, rgba(46, 112, 70, .35), transparent 60%),
            linear-gradient(145deg, #12251a, #0a100d 75%);
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .project-art::before {
        content: "";
        position: absolute;
        inset: 0;
        opacity: .13;
        background-image:
            linear-gradient(rgba(139, 190, 151, .2) 1px, transparent 1px),
            linear-gradient(90deg, rgba(139, 190, 151, .2) 1px, transparent 1px);
        background-size: 34px 34px;
        mask-image: linear-gradient(to bottom, black, transparent 90%);
    }

    .project-art::after {
        content: "";
        position: absolute;
        inset: 0;
        background: linear-gradient(90deg, transparent 65%, rgba(8, 13, 11, .2));
        pointer-events: none;
    }

    .project-number {
        position: absolute;
        top: 15px;
        left: 17px;
        color: var(--green-soft);
        font: 10px var(--mono);
        letter-spacing: 2px;
        z-index: 3;
    }

    .project-art-index {
        position: absolute;
        bottom: 13px;
        left: 17px;
        color: rgba(182, 196, 187, .65);
        font: 8px var(--mono);
        letter-spacing: 1.3px;
        z-index: 3;
    }

    .project-content {
        flex: 1;
        padding: 21px 21px 15px;
    }

    .project-content > .eyebrow {
        font-size: 9px;
        letter-spacing: 1.25px;
    }

    .project-content h3 {
        color: var(--text);
        font: 650 19px/1.35 var(--sans);
        letter-spacing: -.5px;
        margin: 10px 0 8px;
    }

    .project-description {
        color: #C7D4CC !important;
        font-size: 11.5px !important;
        line-height: 1.7 !important;
        margin: 0 !important;
    }

    .project-card-hint {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-top: 17px;
        color: var(--muted-dim);
        font: 8px var(--sans);
        font-weight: 600;
        letter-spacing: 1px;
    }

    .hint-line {
        width: 25px;
        height: 1px;
        background: var(--green);
        opacity: .65;
        transition: width .25s ease;
    }

    .project-card:hover .hint-line,
    .project-card:focus-within .hint-line {
        width: 42px;
    }

    .project-footer {
        min-height: 52px;
        position: relative;
        z-index: 4;
        display: flex !important;
        flex-direction: row !important;
        align-items: center !important;
        justify-content: flex-start !important;
        gap: 24px !important;
        padding: 0 21px;
        border-top: 1px solid rgba(139, 177, 150, .11);
        background: rgba(8, 13, 11, .96);
    }

    .project-footer a {
        position: relative;
        display: inline-block !important;
        flex: 0 0 auto !important;
        width: auto !important;
        margin: 0 !important;
        padding-bottom: 5px;
        color: var(--green-soft) !important;
        font: 600 8.5px var(--sans);
        letter-spacing: .8px;
        white-space: nowrap;
        text-align: left;
        transition: color .25s ease;
    }

    .project-footer a:hover {
        color: white !important;
    }

    .project-reveal {
        position: absolute;
        inset: 0 0 52px;
        z-index: 3;
        display: flex;
        flex-direction: column;
        padding: 20px 21px 17px;
        background: linear-gradient(150deg, rgba(15, 29, 20, .985), rgba(7, 14, 10, .99));
        opacity: 0;
        visibility: hidden;
        transform: translateY(7px);
        transition: opacity .25s ease, visibility .25s ease, transform .25s ease;
    }

    .project-card:hover .project-reveal,
    .project-card:focus-within .project-reveal {
        opacity: 1;
        visibility: visible;
        transform: translateY(0);
    }

    .project-reveal-heading {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding-bottom: 12px;
        border-bottom: 1px solid var(--border);
    }

    .project-reveal-heading .eyebrow {
        font-size: 9px;
    }

    .project-reveal-number {
        color: var(--muted-dim);
        font: 9px var(--mono);
    }

    .project-reveal-content {
        min-height: 0;
        overflow-y: auto;
        padding: 5px 4px 5px 0;
        scrollbar-width: thin;
        scrollbar-color: rgba(67, 201, 133, .35) transparent;
    }

    .project-reveal-section {
        padding: 11px 0;
        border-bottom: 1px solid rgba(139, 177, 150, .1);
    }

    .project-detail-label {
        display: block;
        color: var(--green-soft);
        font: 8px var(--mono);
        letter-spacing: 1px;
        margin-bottom: 5px;
    }

    .project-reveal-section p {
        color: var(--muted);
        font-size: 10.5px;
        line-height: 1.65;
        margin: 0;
    }

    .project-data-note {
        display: flex;
        align-items: center;
        gap: 7px;
        padding: 9px 10px;
        margin-top: 12px;
        background: rgba(245, 158, 11, .055);
        border: 1px solid rgba(245, 158, 11, .18);
        color: #D7B77D;
        font: 8px var(--mono);
        letter-spacing: .5px;
    }

    .data-note-dot {
        width: 5px;
        height: 5px;
        border-radius: 50%;
        background: var(--amber);
        flex: 0 0 5px;
    }

    .project-reveal-tags {
        display: flex;
        flex-wrap: wrap;
        gap: 5px;
        padding-top: 12px;
    }

    .tech-tag {
        border: 1px solid var(--border);
        color: var(--muted);
        background: rgba(255, 255, 255, .012);
        padding: 5px 7px;
        font: 8px var(--mono);
    }

    /* Project artwork */

    .visual {
        width: 82%;
        height: 135px;
        position: relative;
        z-index: 1;
    }

    .visual-label,
    .visual-foot,
    .pipeline-caption {
        color: var(--muted);
        font: 7px var(--mono);
        letter-spacing: 1.1px;
    }

    .retail-visual {
        padding: 11px 12px;
        border: 1px solid rgba(141, 194, 153, .25);
        background: linear-gradient(145deg, rgba(23, 54, 35, .9), rgba(8, 19, 12, .85));
        box-shadow: 0 18px 55px rgba(0, 0, 0, .28);
    }

    .retail-kpis {
        display: flex;
        gap: 6px;
        margin-top: 10px;
    }

    .retail-kpi {
        flex: 1;
        min-width: 0;
        padding: 6px 5px;
        background: rgba(151, 205, 164, .07);
        border: 1px solid rgba(151, 205, 164, .12);
    }

    .retail-kpi small {
        display: block;
        color: var(--muted);
        font: 6px var(--mono);
        letter-spacing: .4px;
    }

    .retail-kpi strong {
        display: block;
        color: var(--text);
        font: 10px var(--mono);
        margin-top: 4px;
    }

    .chart-bars {
        position: absolute;
        bottom: 19px;
        left: 7%;
        right: 7%;
        height: 47px;
        display: flex;
        align-items: end;
        gap: 8px;
        border-bottom: 1px solid rgba(138, 217, 173, .35);
    }

    .chart-bars i {
        flex: 1;
        display: block;
        background: linear-gradient(0deg, #1d5838, #70c58e);
        opacity: .9;
        border-radius: 2px 2px 0 0;
    }

    .chart-bars i:nth-child(even) {
        background: linear-gradient(0deg, #9A6208, var(--amber));
    }

    .chart-line {
        position: absolute;
        left: 8%;
        right: 8%;
        top: 83px;
        height: 20px;
        border-top: 2px solid var(--green-soft);
        transform: skewY(-13deg);
        opacity: .85;
    }

    .visual-foot {
        position: absolute;
        bottom: 5px;
        left: 0;
    }

    .document-visual {
        display: flex;
        justify-content: center;
        align-items: center;
    }

    .document-orbit {
        position: absolute;
        width: 165px;
        height: 165px;
        border: 1px solid rgba(113, 183, 133, .35);
        border-radius: 50%;
        box-shadow: 0 0 45px rgba(53, 130, 76, .1);
    }

    .document-sheet {
        width: 115px;
        height: 137px;
        padding: 13px;
        background: linear-gradient(145deg, #e2ebe3, #b9cdbd);
        color: #173322;
        box-shadow: 0 20px 55px #0009;
        transform: rotate(-3deg);
        position: relative;
        z-index: 2;
    }

    .document-top {
        font: 7px var(--mono);
        letter-spacing: .7px;
    }

    .document-rule {
        height: 2px;
        background: #54876a;
        margin: 7px 0;
    }

    .document-line {
        height: 3px;
        background: #91a996;
        margin: 7px 0;
    }

    .document-line.long { width: 100%; }
    .document-line.medium { width: 75%; }
    .document-line.short { width: 48%; }

    .document-highlight {
        background: #b5d9c0;
        padding: 5px 4px;
        margin: 9px 0;
        font: 6px var(--mono);
        color: #245239;
    }

    .pipeline-visual {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 4px;
        flex-wrap: wrap;
    }

    .pipeline-node {
        width: 65px;
        height: 52px;
        display: flex;
        align-items: center;
        justify-content: center;
        border: 1px solid #4d9667;
        background: rgba(19, 39, 26, .92);
        color: var(--green-soft);
        font: 7px var(--mono);
        letter-spacing: .6px;
        box-shadow: 0 8px 25px rgba(0, 0, 0, .2);
    }

    .process-node {
        background: rgba(28, 57, 39, .95);
        border-color: #75b98b;
    }

    .pipeline-connector {
        width: 13px;
        height: 1px;
        background: #70b889;
    }

    .pipeline-caption {
        position: absolute;
        bottom: 8px;
        width: 100%;
        text-align: center;
    }

    /* Case study page */

    .case-page-top {
        padding: 28px 0 5px;
    }

    .case-back-link {
        position: relative;
        display: inline-block;
        padding-bottom: 6px;
        color: var(--green-soft) !important;
        font: 600 9px var(--sans);
        letter-spacing: 1px;
    }

    .case-page-section {
        padding-top: 65px;
        padding-bottom: 25px;
    }

    .case-page-section h2 {
        max-width: 900px;
        margin-top: 17px;
    }

    .case-page-intro {
        max-width: 760px;
        margin-top: 20px;
        font-size: 14px;
        line-height: 1.85;
    }

    .case-page-bottom {
        padding: 35px 0 70px;
        border-top: 1px solid var(--border);
        margin-top: 55px;
    }

    .case-study {
        padding: 35px;
        background: linear-gradient(145deg, rgba(16, 28, 20, .82), rgba(9, 16, 12, .92));
        border: 1px solid var(--border);
        scroll-margin-top: 30px;
    }

    .case-studies-list {
        display: flex;
        flex-direction: column;
        gap: 28px;
    }

    .case-study-top {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        gap: 20px;
    }

    .case-study-top h3 {
        color: var(--text);
        font: 650 clamp(23px, 2.8vw, 32px)/1.25 var(--sans);
        letter-spacing: -.9px;
        margin: 12px 0 0;
    }

    .case-number {
        color: rgba(138, 217, 173, .45);
        font: 500 27px var(--mono);
    }

    .case-intro {
        max-width: 780px;
        color: #C7D4CC;
        font-size: 14px;
        line-height: 1.8;
        margin: 17px 0 26px;
    }

    /* Horizontal screenshot gallery */

    .gallery-wrap {
        margin: 0 0 35px;
        scroll-margin-top: 25px;
    }

    .gallery-heading {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 15px;
        margin-bottom: 12px;
    }

    .gallery-heading .case-label {
        margin: 0;
    }

    .gallery-hint {
        color: var(--muted-dim);
        font: 8px var(--mono);
        letter-spacing: .8px;
    }

    .case-gallery {
        display: flex;
        flex-wrap: nowrap;
        gap: 13px;
        width: 100%;
        overflow-x: auto;
        overflow-y: hidden;
        padding: 2px 2px 12px;
        scroll-snap-type: x mandatory;
        scrollbar-width: thin;
        scrollbar-color: rgba(67, 201, 133, .35) rgba(255, 255, 255, .03);
    }

    .gallery-thumb {
        display: block;
        flex: 0 0 calc((100% - 26px) / 3);
        min-width: 220px;
        overflow: hidden;
        scroll-snap-align: start;
        background: #0b120e;
        border: 1px solid rgba(139, 177, 150, .15);
        transition: border-color .25s ease, transform .25s ease;
    }

    .gallery-thumb:hover {
        border-color: var(--border-hover);
        transform: translateY(-2px);
    }

    .gallery-thumb img {
        display: block;
        width: 100%;
        aspect-ratio: 16 / 10;
        object-fit: contain;
        object-position: center;
        background: #080d0b;
        transition: filter .3s ease;
    }

    .gallery-thumb:hover img {
        filter: brightness(1.1);
    }

    .gallery-thumb span {
        display: block;
        padding: 10px 12px;
        color: var(--muted);
        font: 9px var(--sans);
        letter-spacing: .3px;
        border-top: 1px solid rgba(139, 177, 150, .1);
    }

    /* Full-screen image viewer */

    .gallery-lightbox {
        display: none;
        position: fixed;
        inset: 0;
        z-index: 999999;
        width: 100vw;
        height: 100dvh;
        padding: 25px;
        align-items: center;
        justify-content: center;
        background: rgba(2, 6, 4, .97);
    }

    .gallery-lightbox:target {
        display: flex;
    }

    .lightbox-backdrop {
        position: absolute;
        inset: 0;
        background: rgba(2, 6, 4, .97);
        cursor: zoom-out;
    }

    .lightbox-content {
        position: relative;
        z-index: 2;
        width: min(1200px, 94vw);
        height: 92dvh;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: space-between;
        gap: 15px;
    }

    .lightbox-top {
        width: 100%;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 20px;
        color: var(--muted);
        font: 10px var(--mono);
        letter-spacing: .7px;
    }

    .lightbox-close {
        color: var(--green-soft) !important;
        font: 600 9px var(--sans);
        letter-spacing: 1px;
        padding: 8px 0;
    }

    .lightbox-content > img {
        display: block;
        max-width: 100%;
        max-height: calc(92dvh - 100px);
        width: auto;
        height: auto;
        object-fit: contain;
        margin: auto;
        box-shadow: 0 15px 70px rgba(0, 0, 0, .4);
    }

    .lightbox-controls {
        width: 100%;
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 10px 0;
        color: var(--muted-dim);
        font: 9px var(--mono);
        letter-spacing: .8px;
    }

    .lightbox-controls a {
        color: var(--green-soft) !important;
        padding: 8px 0;
        transition: color .2s ease;
    }

    .lightbox-controls a:hover,
    .lightbox-close:hover {
        color: white !important;
    }

    /* Case study content */

    .case-content-grid {
        display: grid;
        grid-template-columns: 1.5fr .8fr;
        gap: 42px;
        align-items: start;
    }

    .case-section {
        padding: 0 0 21px;
        margin: 0 0 21px;
        border-bottom: 1px solid rgba(139, 177, 150, .12);
    }

    .case-label {
        display: block;
        color: var(--green-soft);
        font: 9px var(--mono);
        letter-spacing: 1.1px;
        margin-bottom: 10px;
    }

    .case-section > p,
    .case-side-block p {
        color: var(--muted);
        font-size: 12px;
        line-height: 1.85;
        margin: 0;
    }

    .method-item {
        padding: 10px 0;
        border-top: 1px solid rgba(139, 177, 150, .09);
    }

    .method-heading {
        display: block;
        color: var(--text);
        font-size: 12px;
        font-weight: 600;
        margin-bottom: 4px;
    }

    .method-item p {
        color: var(--muted);
        font-size: 11.5px;
        line-height: 1.75;
        margin: 0;
    }

    .case-sidebar {
        padding: 21px;
        background: rgba(5, 12, 8, .45);
        border: 1px solid rgba(139, 177, 150, .12);
    }

    .case-side-block {
        padding-bottom: 19px;
        margin-bottom: 19px;
        border-bottom: 1px solid rgba(139, 177, 150, .12);
    }

    .case-side-block p {
        font-size: 11px;
        line-height: 1.8;
    }

    .case-side-block .case-stack {
        color: #C7D4CC;
        font: 10px/1.9 var(--mono);
    }

    .case-links {
        display: flex;
        gap: 22px;
        flex-wrap: wrap;
    }

    .case-links a {
        position: relative;
        display: inline-block;
        padding-bottom: 5px;
        color: var(--green-soft) !important;
        font: 600 9px var(--sans);
        letter-spacing: .8px;
        transition: color .25s ease;
    }

    .case-links a:hover {
        color: white !important;
    }

    /* Other projects */

    .mini-project-promo {
        margin: 45px 0 20px;
        padding: 30px 34px;
        border: 1px solid var(--border);
        background:
            radial-gradient(ellipse at 85% 50%, rgba(43, 102, 62, .13), transparent 55%),
            #0d1711;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 20px;
        transition: border-color .25s ease;
    }

    .mini-project-promo:hover {
        border-color: rgba(67, 201, 133, .3);
    }

    .mini-project-promo h3 {
        color: var(--text);
        font-size: 17px;
        font-weight: 600;
        letter-spacing: -.3px;
        margin: 10px 0 4px;
    }

    .mini-project-promo p {
        margin: 0;
        font-size: 12px;
    }

    /* About */

    .about-section {
        border-top: 1px solid var(--border);
        margin-top: 70px;
    }

    .about-grid {
        display: grid;
        grid-template-columns: .9fr 1.1fr;
        gap: 65px;
        align-items: center;
        margin-top: 36px;
    }

    .about-visual-column {
        min-width: 0;
        display: flex;
        justify-content: center;
        align-items: center;
    }

    .about-portrait {
        width: 100%;
        max-width: 440px;
        position: relative;
        display: flex;
        justify-content: center;
        align-items: center;
        isolation: isolate;
        background: transparent;
    }

    .about-portrait img {
        display: block;
        width: 100%;
        height: auto;
        max-height: 540px;
        object-fit: contain;
        object-position: center;
        filter: brightness(1.08) contrast(1.04);
        -webkit-mask-image:
            linear-gradient(to right, transparent 0%, #000 12%, #000 88%, transparent 100%),
            linear-gradient(to bottom, transparent 0%, #000 9%, #000 88%, transparent 100%);
        -webkit-mask-composite: source-in;
        mask-image:
            linear-gradient(to right, transparent 0%, #000 12%, #000 88%, transparent 100%),
            linear-gradient(to bottom, transparent 0%, #000 9%, #000 88%, transparent 100%);
        mask-composite: intersect;
        transition: filter .35s ease;
    }

    .about-portrait:hover img {
        filter: brightness(1.13) contrast(1.05);
    }

    .about-photo-placeholder {
        width: 100%;
        min-height: 300px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        gap: 10px;
        border: 1px dashed var(--border-hover);
        background: var(--surface);
        color: var(--green-soft);
        font: 10px var(--mono);
        letter-spacing: 1px;
    }

    .about-photo-placeholder small {
        color: var(--muted-dim);
        font-size: 9px;
    }

    .about-copy-column h2 {
        font-size: clamp(32px, 3.6vw, 46px);
        margin: 0 0 28px;
    }

    .about-copy p {
        font-size: 13px;
        line-height: 1.9;
        margin: 0 0 17px;
    }

    .about-facts {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 20px;
        margin-top: 55px;
        padding-top: 25px;
        border-top: 1px solid var(--border);
    }

    .about-facts div {
        display: flex;
        flex-direction: column;
        gap: 8px;
    }

    .about-facts span {
        color: var(--green-soft);
        font: 9px var(--mono);
        letter-spacing: 1.3px;
    }

    .about-facts strong {
        color: var(--text);
        font-size: 13px;
        font-weight: 600;
    }

    .about-facts small {
        color: var(--muted);
        font-size: 11px;
        line-height: 1.6;
    }

    /* Contact */

    .contact-section {
        border-top: 1px solid var(--border);
        margin-top: 100px;
        padding-bottom: 75px;
    }

    .contact-section h2 {
        font-size: clamp(38px, 5vw, 60px);
    }

    .contact-intro {
        max-width: 480px;
        font-size: 13px;
        margin: 22px 0 25px;
    }

    .contact-email {
        position: relative;
        z-index: 2;
        margin-top: 5px;
        pointer-events: auto;
    }

    .contact-links {
        position: relative;
        z-index: 2;
        display: flex;
        gap: 30px;
        margin-top: 45px;
    }

    .contact-links a,
    .site-footer a {
        position: relative;
        display: inline-block;
        padding-bottom: 5px;
        color: var(--green-soft) !important;
        font: 600 10px var(--sans);
        letter-spacing: 1px;
        transition: color .25s ease;
    }

    .contact-links a:hover,
    .site-footer a:hover {
        color: white !important;
    }

    .phone-list {
        display: flex;
        gap: 24px;
        margin-top: 20px;
        color: var(--muted);
        font: 10px var(--mono);
    }

    /* Footer */

    .site-footer {
        border-top: 1px solid var(--border);
        padding: 25px 0;
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 15px;
        color: var(--muted);
        font: 9px var(--mono);
        letter-spacing: .8px;
    }

    /* Responsive */

    @media (max-width: 1100px) {
        .block-container {
            padding: 0 2rem 2rem;
        }

        .nav-links {
            gap: 14px;
        }

        .nav-links a {
            font-size: 8px;
        }

        .projects-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }

        .about-grid {
            gap: 40px;
        }

        .case-content-grid {
            gap: 25px;
        }
    }

    @media (max-width: 800px) {
        .block-container {
            padding: 0 1.2rem 2rem;
        }

        .nav-links {
            gap: 16px;
            flex-wrap: wrap;
        }

        .hero {
            grid-template-columns: 1fr;
            padding-top: 45px;
            gap: 0;
        }

        .hero-art {
            height: 300px;
        }

        .hero h1 {
            letter-spacing: -2px;
        }

        .section-heading {
            grid-template-columns: 1fr;
            gap: 15px;
        }

        .about-grid {
            grid-template-columns: 1fr;
            gap: 30px;
        }

        .about-visual-column {
            justify-content: center;
        }

        .about-portrait {
            max-width: 500px;
        }

        .mini-project-promo {
            flex-direction: column;
            align-items: flex-start;
        }

        .case-content-grid {
            grid-template-columns: 1fr;
        }

        .case-sidebar {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 20px;
        }

        .case-side-block {
            margin: 0;
        }

        .gallery-thumb {
            flex-basis: 48%;
        }
    }

    @media (max-width: 560px) {
        .block-container {
            padding: 0 1rem 2rem;
        }

        .nav-links {
            gap: 12px;
        }

        .nav-links a {
            font-size: 8px;
            letter-spacing: .4px;
        }

        .hero-actions {
            flex-wrap: wrap;
            gap: 18px;
        }

        .hero-location {
            line-height: 2;
        }

        .skills-strip {
            justify-content: flex-start;
            gap: 11px;
            line-height: 1.8;
        }

        .skills-strip i {
            margin: 0 2px;
        }

        .section {
            padding-top: 75px;
        }

        .projects-grid {
            grid-template-columns: 1fr;
            gap: 17px;
        }

        .project-card {
            min-height: 380px;
        }

        .project-art {
            height: 175px;
            flex-basis: 175px;
        }

        .project-content {
            padding: 20px 21px 15px;
        }

        .project-content h3 {
            font-size: 21px;
        }

        .case-study {
            padding: 22px 17px;
        }

        .case-study-top h3 {
            font-size: 23px;
        }

        .gallery-heading {
            align-items: flex-start;
            flex-direction: column;
            gap: 6px;
        }

        .gallery-thumb {
            flex: 0 0 82%;
            min-width: 0;
        }

        .gallery-lightbox {
            padding: 12px;
        }

        .lightbox-content {
            width: 96vw;
            height: 94dvh;
        }

        .lightbox-content > img {
            max-height: calc(94dvh - 100px);
        }

        .lightbox-top {
            font-size: 9px;
        }

        .case-sidebar {
            grid-template-columns: 1fr;
            padding: 17px;
        }

        .about-facts {
            grid-template-columns: 1fr;
            gap: 24px;
        }

        .contact-links {
            flex-wrap: wrap;
            gap: 20px;
        }

        .phone-list {
            flex-direction: column;
            gap: 10px;
        }

        .site-footer {
            flex-direction: column;
            align-items: flex-start;
            line-height: 1.8;
        }
    }

    @media (hover: none) {
        .project-reveal {
            position: relative;
            inset: auto;
            z-index: 1;
            flex: 1;
            min-height: 0;
            opacity: 1;
            visibility: visible;
            transform: none;
            border-top: 1px solid var(--border);
        }

        .project-card {
            min-height: 0;
        }

        .project-reveal-content {
            overflow: visible;
        }
    }

    @media (prefers-reduced-motion: reduce) {
        *,
        *::before,
        *::after {
            scroll-behavior: auto !important;
            animation-duration: .01ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: .01ms !important;
        }
    }
    </style>
    """)