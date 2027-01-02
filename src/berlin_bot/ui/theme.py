import streamlit as st

# Colours and fonts of the whole app come from .streamlit/config.toml. This CSS only adds the
# header, the cards and the mobile layout that the theme cannot do.
_STYLE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&display=swap');

.block-container { padding-top: 3.6rem; padding-bottom: 3rem; max-width: 1250px; }

/* Header with gradient title */
.bb-hero {
    padding: 1.6rem 1.8rem; border-radius: 20px; margin-bottom: 1.2rem;
    background:
        radial-gradient(circle at 10% 0%, var(--bb-glow-pink), transparent 45%),
        radial-gradient(circle at 90% 100%, var(--bb-glow-cyan), transparent 45%),
        var(--bb-hero-bg);
    border: 1px solid var(--bb-line);
}
.bb-hero .bb-kicker {
    font-size: .8rem; letter-spacing: .14em; text-transform: uppercase;
    color: var(--bb-cyan); font-weight: 600;
}
.bb-hero h1 {
    font-family: 'Space Grotesk', sans-serif; font-weight: 700;
    font-size: 2.6rem; line-height: 1.1; margin: .3rem 0 .5rem 0; padding: 0;
    display: inline-block;
    background: var(--bb-title);
    -webkit-background-clip: text; background-clip: text; color: transparent;
}
.bb-hero p { color: var(--bb-muted); font-size: 1.05rem; margin: 0; }

/* Key figure cards */
div[data-testid="stMetric"] {
    background: var(--bb-card); box-shadow: var(--bb-shadow);
    border-radius: 16px; padding: .9rem 1rem;
}
div[data-testid="stMetricValue"] { font-family: 'Space Grotesk', sans-serif; }

/* Legend chips above the map */
.bb-legend { display: flex; flex-wrap: wrap; gap: .5rem; margin: .2rem 0 .8rem 0; }
.bb-chip {
    display: inline-flex; align-items: center; gap: .45rem; padding: .3rem .8rem;
    border-radius: 999px; font-size: .9rem; background: var(--bb-chip);
    border: 1px solid var(--bb-line);
}
.bb-dot { width: .7rem; height: .7rem; border-radius: 50%; display: inline-block; }

/* Callout boxes */
.bb-note {
    padding: .8rem 1rem; border-radius: 12px; margin: .4rem 0 1rem 0;
    background: var(--bb-note); border-left: 4px solid var(--bb-cyan); color: var(--bb-text);
}

/* Rounded map */
iframe { border-radius: 16px; }

/* Phones: smaller header, less padding, tabs scroll sideways */
@media (max-width: 640px) {
    .block-container { padding: 4.2rem .8rem 2rem .8rem; }
    .bb-hero { padding: 1.1rem 1.1rem; border-radius: 16px; }
    .bb-hero h1 { font-size: 1.8rem; }
    .bb-hero p { font-size: .95rem; }
    div[data-testid="stMetric"] { padding: .7rem .8rem; }
    /* Key figures as a 2 x 2 grid instead of four rows */
    .st-key-kpis div[data-testid="stHorizontalBlock"] { flex-wrap: wrap; gap: .6rem; }
    .st-key-kpis div[data-testid="stColumn"] {
        flex: 1 1 calc(50% - .6rem) !important; min-width: calc(50% - .6rem) !important;
    }
    div[data-baseweb="tab-list"] { overflow-x: auto; flex-wrap: nowrap; }
}
</style>
"""

# Colours of the CSS above, one set per theme
_THEME_VARS = {
    "dark": {
        "hero-bg": "linear-gradient(135deg, #1c1236 0%, #12122a 100%)",
        "glow-pink": "rgba(247,37,133,.35)",
        "glow-cyan": "rgba(76,201,240,.30)",
        "title": "linear-gradient(90deg, #ff2e88, #c77dff 55%, #4cc9f0)",
        "cyan": "#4cc9f0",
        "text": "#d8d8ee",
        "muted": "#c9c9e3",
        "line": "rgba(255,255,255,.09)",
        "card": "linear-gradient(160deg, rgba(255,255,255,.06), rgba(255,255,255,.02))",
        "shadow": "none",
        "chip": "rgba(255,255,255,.06)",
        "note": "rgba(76,201,240,.08)",
    },
    "light": {
        "hero-bg": "linear-gradient(135deg, #ffffff 0%, #f6f0ff 100%)",
        "glow-pink": "rgba(247,37,133,.18)",
        "glow-cyan": "rgba(76,201,240,.22)",
        "title": "linear-gradient(90deg, #e0176f, #8a2be2 55%, #0b8fbf)",
        "cyan": "#0b8fbf",
        "text": "#2a2445",
        "muted": "#4a4466",
        "line": "rgba(60,30,120,.10)",
        "card": "#ffffff",
        "shadow": "0 4px 18px rgba(80,40,160,.08)",
        "chip": "#ffffff",
        "note": "rgba(11,143,191,.08)",
    },
}


def make_style(dark: bool) -> str:
    """The CSS of the app with the colour variables of the current theme"""
    colors = _THEME_VARS["dark" if dark else "light"]
    variables = " ".join(f"--bb-{name}: {value};" for name, value in colors.items())
    return _STYLE.replace("<style>", f"<style>:root {{ {variables} }}", 1)


def theme_toggle() -> bool:
    """Dark mode switch in the sidebar. Streamlit has no function to change the theme from
    Python, so the switch stores the choice where Streamlit keeps it (the same as the menu
    Settings > Theme) and reloads the page. Returns True for dark mode."""
    dark = st.context.theme.type != "light"  # None on the very first run: dark is the default
    wanted = st.sidebar.toggle("🌙 Dark mode", value=dark)
    if wanted != dark:
        choice = "Dark" if wanted else "Light"
        st.html(
            "<script>"
            "const key = `stActiveTheme-${window.location.pathname}-v2`;"
            f"window.localStorage.setItem(key, JSON.stringify('{choice}'));"
            "window.location.reload();"
            "</script>",
            unsafe_allow_javascript=True,
        )
    return dark


def is_dark() -> bool:
    """True when the app shows the dark theme (set in make_streamlit_app)"""
    return st.session_state.get("bb_dark", True)
