from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import streamlit.components.v1 as components
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="CineExtract",
    page_icon="🎬",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,400&family=DM+Mono:wght@400;500&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Root variables ── */
:root {
    --bg:        #0b0c0e;
    --surface:   #131417;
    --border:    #252628;
    --gold:      #c9a84c;
    --gold-dim:  #7a6330;
    --text:      #e8e4dc;
    --muted:     #6b6860;
    --accent:    #e05c3a;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* hide streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 2.5rem !important; max-width: 760px !important; }

/* ── Hero title ── */
.hero {
    text-align: center;
    padding: 2.5rem 0 1.2rem;
    position: relative;
}
.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.35em;
    color: var(--gold);
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 3.2rem;
    font-weight: 700;
    color: var(--text);
    line-height: 1.1;
    margin: 0;
}
.hero-title span { color: var(--gold); font-style: italic; }
.hero-sub {
    margin-top: 0.7rem;
    font-size: 0.9rem;
    color: var(--muted);
    font-weight: 300;
    letter-spacing: 0.02em;
}
.divider {
    width: 60px;
    height: 2px;
    background: linear-gradient(90deg, var(--gold), transparent);
    margin: 1.4rem auto 0;
    border: none;
}

/* ── Textarea ── */
textarea {
    background-color: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.92rem !important;
    caret-color: var(--gold) !important;
    transition: border-color 0.2s;
}
textarea:focus { border-color: var(--gold-dim) !important; outline: none !important; }

/* label above textarea */
label[data-testid="stWidgetLabel"] p {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.68rem !important;
    letter-spacing: 0.22em !important;
    color: var(--muted) !important;
    text-transform: uppercase !important;
}

/* ── Button ── */
.stButton > button {
    background: var(--gold) !important;
    color: #0b0c0e !important;
    border: none !important;
    border-radius: 4px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.18em !important;
    text-transform: uppercase !important;
    padding: 0.65rem 2.2rem !important;
    font-weight: 500 !important;
    transition: opacity 0.18s, transform 0.12s !important;
    cursor: pointer !important;
}
.stButton > button:hover { opacity: 0.85 !important; transform: translateY(-1px) !important; }
.stButton > button:active { transform: translateY(0) !important; }

/* ── Result card ── */
.result-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-top: 2px solid var(--gold);
    border-radius: 6px;
    padding: 2rem 2.2rem;
    margin-top: 1.8rem;
}
.result-card-header {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 1.4rem;
}
.result-card-header-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.3em;
    color: var(--gold);
    text-transform: uppercase;
}
.result-line { height: 1px; flex: 1; background: var(--border); }

/* field rows */
.field-row {
    display: flex;
    gap: 1rem;
    padding: 0.55rem 0;
    border-bottom: 1px solid var(--border);
    align-items: flex-start;
}
.field-row:last-child { border-bottom: none; }
.field-key {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    color: var(--gold-dim);
    text-transform: uppercase;
    letter-spacing: 0.12em;
    min-width: 140px;
    padding-top: 0.05rem;
    flex-shrink: 0;
}
.field-value {
    font-size: 0.88rem;
    color: var(--text);
    line-height: 1.6;
    font-weight: 300;
}
.field-value.null-val { color: var(--muted); font-style: italic; }

/* short summary block */
.summary-block {
    background: #0f1012;
    border-left: 3px solid var(--gold);
    border-radius: 0 4px 4px 0;
    padding: 1rem 1.2rem;
    margin-top: 1.4rem;
}
.summary-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.28em;
    color: var(--gold);
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}
.summary-text {
    font-family: 'Playfair Display', serif;
    font-style: italic;
    font-size: 0.95rem;
    color: var(--text);
    line-height: 1.7;
    font-weight: 400;
}

/* ── Spinner ── */
.stSpinner > div { border-top-color: var(--gold) !important; }

/* ── Error ── */
.stAlert { border-radius: 4px !important; }
</style>
""", unsafe_allow_html=True)


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">AI · Extraction Tool</div>
    <h1 class="hero-title">Cine<span>Extract</span></h1>
    <p class="hero-sub">Paste any movie paragraph — get clean, structured intelligence.</p>
    <hr class="divider">
</div>
""", unsafe_allow_html=True)


# ── Model & prompt (cached) ───────────────────────────────────────────────────
@st.cache_resource
def load_model():
    return ChatMistralAI(model='mistral-small-2506')

@st.cache_resource
def load_prompt():
    return ChatPromptTemplate.from_messages([
        (
            "system",
            """
You are a professional Movie Information Extraction Assistant.

Your task:
Extract useful structured information from a movie paragraph and present it in a clean readable format.

Rules:
- Do NOT add explanations
- Do NOT add extra commentary
- Follow the exact format
- If information is missing -> write NULL
- Keep summary short (2-3 lines max)
- Do NOT guess unknown facts

Output Format:

Movie Title:
Genre:
Director:
Main Cast:
Setting/Location:
Plot:
Themes:
Ratings:
Notable Features:

Short Summary:
"""
        ),
        (
            "human",
            "Extract information from this paragraph:\n{paragraph}"
        )
    ])

model  = load_model()
prompt = load_prompt()


# ── Input ─────────────────────────────────────────────────────────────────────
paragraph = st.text_area(
    "Movie Paragraph",
    placeholder="Paste or type a movie description here…",
    height=170,
    label_visibility="visible",
)

col_btn, _ = st.columns([1, 3])
with col_btn:
    extract = st.button("Extract →")


# ── Helpers ───────────────────────────────────────────────────────────────────
ORDERED_FIELDS = [
    "Movie Title",
    "Genre",
    "Director",
    "Main Cast",
    "Setting/Location",
    "Plot",
    "Themes",
    "Ratings",
    "Notable Features",
]

def parse_response(text: str) -> tuple[dict, str]:
    """Return (fields_dict, short_summary)."""
    fields = {k: "" for k in ORDERED_FIELDS}
    summary = ""

    lines = text.strip().splitlines()
    current_key = None
    buffer = []

    def flush():
        if current_key and current_key in fields:
            fields[current_key] = " ".join(buffer).strip()
        elif current_key == "Short Summary":
            return " ".join(buffer).strip()
        return None

    for line in lines:
        # check for any known key prefix
        matched = False
        for key in ORDERED_FIELDS + ["Short Summary"]:
            if line.lower().startswith(key.lower() + ":"):
                summary_candidate = flush()
                if summary_candidate:
                    nonlocal_summary = summary_candidate  # captured below
                if current_key == "Short Summary":
                    summary = " ".join(buffer).strip()
                buffer = [line[len(key)+1:].strip()]
                current_key = key
                matched = True
                break
        if not matched and current_key:
            buffer.append(line.strip())

    # flush last
    if current_key in fields:
        fields[current_key] = " ".join(buffer).strip()
    elif current_key == "Short Summary":
        summary = " ".join(buffer).strip()

    return fields, summary


def render_result(raw_text: str):
    fields, summary = parse_response(raw_text)

    rows_html = ""
    for key in ORDERED_FIELDS:
        val = fields.get(key, "").strip()
        if not val or val.upper() == "NULL":
            val_html = f'<span class="field-value null-val">NULL</span>'
        else:
            val_html = f'<span class="field-value">{val}</span>'
        rows_html += f"""
        <div class="field-row">
            <span class="field-key">{key}</span>
            {val_html}
        </div>"""

    summary_html = ""
    if summary:
        summary_html = f"""
        <div class="summary-block">
            <div class="summary-label">Short Summary</div>
            <div class="summary-text">{summary}</div>
        </div>"""

    html_block = f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,400&family=DM+Mono:wght@400;500&family=DM+Sans:wght@300;400;500&display=swap');
    :root {{
        --bg: #0b0c0e; --surface: #131417; --border: #252628;
        --gold: #c9a84c; --gold-dim: #7a6330;
        --text: #e8e4dc; --muted: #6b6860;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ background: transparent; font-family: 'DM Sans', sans-serif; color: var(--text); }}
    .result-card {{
        background: var(--surface);
        border: 1px solid var(--border);
        border-top: 2px solid var(--gold);
        border-radius: 6px;
        padding: 1.6rem 2rem;
    }}
    .result-card-header {{
        display: flex; align-items: center; gap: 0.6rem; margin-bottom: 1.2rem;
    }}
    .result-card-header-label {{
        font-family: 'DM Mono', monospace; font-size: 0.65rem;
        letter-spacing: 0.3em; color: var(--gold); text-transform: uppercase;
        white-space: nowrap;
    }}
    .result-line {{ height: 1px; flex: 1; background: var(--border); }}
    .field-row {{
        display: flex; gap: 1rem; padding: 0.55rem 0;
        border-bottom: 1px solid var(--border); align-items: flex-start;
    }}
    .field-row:last-of-type {{ border-bottom: none; }}
    .field-key {{
        font-family: 'DM Mono', monospace; font-size: 0.7rem;
        color: var(--gold-dim); text-transform: uppercase;
        letter-spacing: 0.12em; min-width: 140px; padding-top: 0.05rem; flex-shrink: 0;
    }}
    .field-value {{ font-size: 0.88rem; color: var(--text); line-height: 1.6; font-weight: 300; }}
    .null-val {{ color: var(--muted); font-style: italic; }}
    .summary-block {{
        background: #0f1012; border-left: 3px solid var(--gold);
        border-radius: 0 4px 4px 0; padding: 1rem 1.2rem;
        margin-top: 1.2rem; margin-bottom: 0.4rem;
    }}
    .summary-label {{
        font-family: 'DM Mono', monospace; font-size: 0.65rem;
        letter-spacing: 0.28em; color: var(--gold);
        text-transform: uppercase; margin-bottom: 0.5rem;
    }}
    .summary-text {{
        font-family: 'Playfair Display', serif; font-style: italic;
        font-size: 0.93rem; color: var(--text); line-height: 1.7;
    }}
    </style>
    <script>
    window.addEventListener('load', function() {{
        const h = document.body.scrollHeight;
        window.parent.document.querySelectorAll('iframe').forEach(function(f) {{
            if (f.contentWindow === window) f.style.height = h + 'px';
        }});
    }});
    </script>
    <div class="result-card">
        <div class="result-card-header">
            <span class="result-card-header-label">Extracted Data</span>
            <div class="result-line"></div>
        </div>
        {rows_html}
        {summary_html}
    </div>
    """
    components.html(html_block, height=800, scrolling=False)


# ── Run ───────────────────────────────────────────────────────────────────────
if extract:
    if not paragraph.strip():
        st.warning("Please enter a movie paragraph first.")
    else:
        with st.spinner("Extracting…"):
            final_prompt = prompt.invoke({"paragraph": paragraph})
            response     = model.invoke(final_prompt)
        render_result(response.content)