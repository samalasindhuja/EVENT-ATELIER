"""EVENT ATELIER - Thoughtfully Planned. Beautifully Celebrated.  Powered by The Agent Trio.

Run:  streamlit run app.py
"""
import streamlit as st

st.set_page_config(page_title="EVENT ATELIER", page_icon="🌸", layout="wide", initial_sidebar_state="collapsed")

from ui.components import go, html  # noqa: E402
from ui.home import about, agents_page, home  # noqa: E402
from ui.styles import CSS  # noqa: E402
from ui import views  # noqa: E402

PAGES = {
    "home": ("Home", home), "about": ("About", about), "agents": ("Our AI Agents", agents_page),
    "create": ("Create Event", views.create_event), "dashboard": ("Dashboard", views.dashboard),
    "schedule": ("Schedule", views.schedule), "budget": ("Budget", views.budget),
    "checklist": ("Checklist", views.checklist), "risks": ("Risks", views.risks),
    "final": ("Final Plan", views.final_plan), "report": ("Download Report", views.report),
}
MAIN_NAV = ["home", "about", "agents", "create", "dashboard"]
PLAN_NAV = ["dashboard", "schedule", "budget", "checklist", "risks", "final", "report"]

st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
st.session_state.setdefault("page", "home")
current = st.session_state["page"]
if current not in PAGES:
    current = st.session_state["page"] = "home"

cols = st.columns([2.2, 1, 1, 1.5, 1.4, 1.3, 1.5])
with cols[0]:
    html('<div class="ea-brand">EVENT ATELIER<small>Powered by The Agent Trio</small></div>')
for col, key in zip(cols[1:6], MAIN_NAV):
    prefix = "nav_active_" if key == current else "nav_"
    col.button(PAGES[key][0], key=f"{prefix}{key}", on_click=go, args=(key,), use_container_width=True)
cols[6].button("Get Started", type="primary", key="get_started", on_click=go, args=("create",), use_container_width=True)
html('<hr class="ea-rule">')

if current in PLAN_NAV:
    sub = st.columns(len(PLAN_NAV))
    for col, key in zip(sub, PLAN_NAV):
        prefix = "sub_active_" if key == current else "sub_"
        col.button(PAGES[key][0], key=f"{prefix}{key}", on_click=go, args=(key,), use_container_width=True)

PAGES[current][1]()

if current not in ("home", "about", "agents"):
    from ui.home import footer
    footer()
