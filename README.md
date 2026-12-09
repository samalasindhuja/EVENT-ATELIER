# EVENT ATELIER
*Thoughtfully Planned. Beautifully Celebrated.* — Powered by **The Agent Trio**

A Streamlit event-planning app where three cooperating agents (Mastermind, Workhorse, Devil's Advocate) turn a brief into a reviewed plan: strategy, schedule, budget (₹), checklist and risks, with a PDF export.

## Status: about 80% built, UI not yet verified in a real browser

### Quick start
```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                    # then add your GEMINI_API_KEY (optional)
streamlit run app.py
```
Without a key the app still works: plans come from the offline rules engine and are labelled **Demo data**.

### Verified (actually run)
- Core engine: `python tests/test_core.py` (7 tests pass): all three sample events (College Fest ₹50,000/200; Birthday ₹15,000/50; Workshop ₹30,000/100), budget sums never exceed total, schedule conflict detection and fixing, budget-overrun detection and fixing, the 3-round review loop, input validation, Indian rupee formatting.
- PDF report generation for all three samples (rendered and inspected). PDF uses "Rs." because built-in PDF fonts have no ₹ glyph.
- `python tests/smoke_ui_mocked.py`: runs every page function against **mocked** Streamlit/Plotly. It proves the Python logic runs, not that the pages look right.

### NOT yet verified (could not be run where this was built: no network, so Streamlit/Plotly/Gemini were not installable)
- The real Streamlit app: layout, CSS, navigation highlighting, responsive/mobile behaviour, Plotly charts.
- Live Gemini calls (`core/gemini_client.py`, prompts in `core/agents.py`). Failures fall back to the rules engine and are shown in the agent timeline, but the happy path is untested. Check the model name in `.env` (`GEMINI_MODEL`).
- Pydantic is listed in requirements but not used; models are dataclasses in `core/models.py`.

### Completed
- Brand, palette, Playfair Display + DM Sans, custom CSS (`ui/styles.py`)
- Pages: Home, About, Our AI Agents, Create Event, AI Agents Dashboard, Schedule, Budget, Checklist, Risks, Final Plan, Download Report
- Multi-agent workflow with shared state, feedback loop, max 3 reviews (`core/agents.py`)
- Gemini integration with env-var key, graceful fallback, AI vs demo labelling
- Validation with clear error messages, ₹ formatting, interactive checklist with progress
- PDF export, JSON export, `make_zip.py` packager

### Pending
1. Install deps, run `streamlit run app.py`, and fix any visual/runtime issues (highest priority).
2. Add real photography to `assets/images/` (names: hero, tablescape, wedding, birthday, festival, dinner, workshop, florals, toast; .jpg/.png/.webp). Until then, palette-gradient tiles are shown.
3. Test with a real Gemini key; tune prompts and the model name.
4. Mobile check at ~390px; tweak the nav (9 links) and hero collage for small screens.
5. Persist plans/checklist ticks across browser refresh (currently in `st.session_state`).
6. Optional: subtle entrance animation on more sections, custom PDF fonts (Playfair) so ₹ can be shown.

### Layout
```
app.py            router + top navigation
core/             models, rules engine, Gemini client, agents + pipeline, PDF
ui/               styles, components, home pages, plan pages
tests/            test_core.py, smoke_ui_mocked.py
make_zip.py       package a clean ZIP (excludes .env, .venv, caches)
```
Never commit `.env`. API keys are read from environment variables only.
