import streamlit as st

from components.styles import load_css


st.set_page_config(
    page_title="Other Projects | Devroop Banerjee",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_css()


# Navigation
nav_brand, nav_links, nav_home = st.columns(
    [1.1, 4.5, 1.4],
    vertical_alignment="center",
)

with nav_brand:
    st.html('<a class="brand" href="/">DB<span>.</span></a>')

with nav_links:
    st.html("""
    <div class="nav-links">
        <a href="/">HOME</a>
        <a href="/#projects">FEATURED PROJECTS</a>
        <a href="/#about">ABOUT</a>
        <a href="/#contact">CONTACT</a>
    </div>
    """)

with nav_home:
    st.page_link(
        "app.py",
        label="BACK TO HOME",
        icon=None,
    )


# Page introduction
st.html("""
<section class="section" style="padding-top:55px">
    <div class="eyebrow">
        ADDITIONAL WORK · EXPERIMENTS · EXPLORATIONS
    </div>

    <h2>
        Other projects &<br>
        <span>technical explorations.</span>
    </h2>

    <p style="max-width:620px; margin-top:22px">
        A collection of smaller projects, technical experiments and
        practical exercises beyond the three featured portfolio projects.
    </p>
</section>

<div class="mini-project-promo">
    <div>
        <div class="eyebrow">MORE PROJECTS COMING HERE</div>
        <h3>Additional work</h3>
        <p>Project titles and descriptions will be added here.</p>
    </div>

    <span class="eyebrow">IN DEVELOPMENT</span>
</div>

<footer class="site-footer">
    <span>© 2026 DEVROOP BANERJEE</span>
    <span>ADDITIONAL PROJECTS</span>
    <a href="/">BACK TO PORTFOLIO ↑</a>
</footer>
""")