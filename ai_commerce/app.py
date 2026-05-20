"""
Royal Graphite Commerce — app.py  v9.0
Premium Enterprise AI Shopping Intelligence Platform (India Edition)
Run: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import time
import sys
import os
import re
import math
import random
import io
import base64
import html
from urllib.parse import quote_plus, quote
from PIL import Image, ImageDraw, ImageFont

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

sys.path.insert(0, os.path.dirname(__file__))
from data.products import (
    get_products, get_kpis, get_brand_intelligence,
    get_category_trends, BRAND_TRUST_SCORE, CATEGORY_MARKET_SHARE,
    TRENDING_TAGS
)

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Royal Graphite · AI Commerce",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={"About": "Royal Graphite Commerce v9.0 · India Edition"}
)

# ─── Load CSS ─────────────────────────────────────────────────────────────────
css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")

if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as f:
        css_content = f.read()

    st.markdown(
        f"<style>{css_content}</style>",
        unsafe_allow_html=True
    )

    st.markdown(
        """<style>
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: rgba(12, 12, 24, 0.72);
            border: 1px solid rgba(201, 168, 76, 0.20);
            border-radius: 22px;
            padding: 18px;
            box-shadow: 0 18px 50px rgba(0,0,0,0.28);
        }
        div[data-testid="stMetric"] {
            background: rgba(255,255,255,0.035);
            border: 1px solid rgba(255,255,255,0.06);
            border-radius: 16px;
            padding: 10px 12px;
        }
        div[data-testid="stDataFrame"] {
            border-radius: 14px;
            overflow: hidden;
        }
        </style>""",
        unsafe_allow_html=True
    )

# ─── Guaranteed Product Image Frame ────────────────────────────────────────
st.markdown("""
<style>
/* Guaranteed Streamlit image frame for product visuals */
div[data-testid="stImage"] {
    background: linear-gradient(145deg, rgba(14,14,30,0.96), rgba(5,5,15,0.98));
    border: 1px solid rgba(201,168,76,0.22);
    border-radius: 26px;
    padding: 14px;
    box-shadow: 0 16px 42px rgba(0,0,0,0.45);
    overflow: hidden;
}
div[data-testid="stImage"] img {
    border-radius: 20px;
    width: 100%;
    height: auto;
    display: block;
}
div[data-testid="stImage"] figcaption {
    color: rgba(255,255,255,0.72) !important;
    font-size: 0.82rem !important;
    text-align: center !important;
    margin-top: 8px !important;
}
</style>
""", unsafe_allow_html=True)

# ─── Premium Sidebar UI Polish ───────────────────────────────────────────────
st.markdown("""
<style>
/* Premium Streamlit sidebar shell */
section[data-testid="stSidebar"] {
    background:
        radial-gradient(circle at 20% 5%, rgba(61,139,255,0.18), transparent 28%),
        radial-gradient(circle at 88% 16%, rgba(201,168,76,0.16), transparent 32%),
        linear-gradient(180deg, rgba(7,8,18,0.98), rgba(10,10,22,0.96) 55%, rgba(4,5,12,0.98));
    border-right: 1px solid rgba(201,168,76,0.22);
    box-shadow: 18px 0 55px rgba(0,0,0,0.45);
}
section[data-testid="stSidebar"] > div:first-child {
    padding: 1.35rem 1rem 1.4rem 1rem;
}
section[data-testid="stSidebar"] hr {
    border: none;
    height: 1px;
    margin: 1.1rem 0;
    background: linear-gradient(90deg, transparent, rgba(201,168,76,0.35), rgba(61,139,255,0.25), transparent);
}
/* Sidebar brand card */
.rg-side-shell {
    position: relative;
    padding: 18px 16px 16px;
    border-radius: 24px;
    background:
        linear-gradient(145deg, rgba(255,255,255,0.075), rgba(255,255,255,0.025)),
        radial-gradient(circle at 12% 10%, rgba(61,139,255,0.25), transparent 40%),
        radial-gradient(circle at 92% 2%, rgba(201,168,76,0.20), transparent 34%);
    border: 1px solid rgba(255,255,255,0.09);
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.08), 0 22px 48px rgba(0,0,0,0.34);
    overflow: hidden;
}
.rg-side-shell:before {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(120deg, transparent 0%, rgba(255,255,255,0.08) 45%, transparent 60%);
    transform: translateX(-100%);
    animation: rgShine 5s ease-in-out infinite;
}
@keyframes rgShine { 0%, 62% { transform: translateX(-120%);} 78%, 100% { transform: translateX(120%);} }
.rg-brand-row { position: relative; z-index: 1; display:flex; align-items:center; gap:13px; }
.rg-gem-orb {
    width: 48px; height:48px; border-radius: 17px;
    display:flex; align-items:center; justify-content:center;
    font-size: 1.55rem;
    background: linear-gradient(135deg, rgba(61,139,255,0.24), rgba(201,168,76,0.18));
    border: 1px solid rgba(255,255,255,0.13);
    box-shadow: 0 0 28px rgba(61,139,255,0.28), inset 0 1px 0 rgba(255,255,255,0.14);
}
.rg-brand-name {
    font-family: 'Outfit', 'Inter', sans-serif;
    font-size: 1.08rem; font-weight: 850; letter-spacing: -0.02em;
    color: #fff7df;
}
.rg-brand-sub {
    margin-top: 2px;
    font-size: 0.68rem; font-weight: 700; letter-spacing: .11em;
    color: #8ea0c7; text-transform: uppercase;
}
.rg-engine-pill {
    position: relative; z-index: 1;
    margin-top: 14px;
    display:flex; justify-content:space-between; align-items:center; gap: 10px;
    padding: 9px 10px;
    border-radius: 999px;
    background: rgba(0,0,0,0.23);
    border: 1px solid rgba(201,168,76,0.18);
    color: #c7d2fe;
    font-size: 0.68rem; font-weight: 750; letter-spacing: .04em;
}
.rg-live-dot { width:8px; height:8px; border-radius:50%; background:#00E5A0; box-shadow:0 0 16px #00E5A0; display:inline-block; margin-right:6px; }
.rg-nav-title {
    margin: 18px 0 10px;
    color: #C9A84C;
    font-size: .68rem;
    text-transform: uppercase;
    font-weight: 900;
    letter-spacing: .18em;
}
/* Radio navigation as premium buttons */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    display: flex; flex-direction: column; gap: 9px;
}
section[data-testid="stSidebar"] label[data-baseweb="radio"] {
    min-height: 44px;
    padding: 10px 12px !important;
    border-radius: 15px;
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.065);
    transition: all .22s ease;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.035);
}
section[data-testid="stSidebar"] label[data-baseweb="radio"]:hover {
    transform: translateX(4px);
    background: rgba(201,168,76,0.10);
    border-color: rgba(201,168,76,0.28);
    box-shadow: 0 12px 26px rgba(0,0,0,0.22);
}
section[data-testid="stSidebar"] label[data-baseweb="radio"] p {
    font-size: 0.95rem !important;
    font-weight: 780 !important;
    color: #e8ecff !important;
    letter-spacing: -0.01em;
}
section[data-testid="stSidebar"] label[data-baseweb="radio"] input:checked + div {
    border-color: #C9A84C !important;
}
section[data-testid="stSidebar"] label[data-baseweb="radio"]:has(input:checked) {
    background: linear-gradient(135deg, rgba(201,168,76,0.20), rgba(61,139,255,0.10));
    border-color: rgba(201,168,76,0.48);
    box-shadow: 0 0 0 1px rgba(201,168,76,0.08), 0 16px 34px rgba(201,168,76,0.08);
}
/* KPI grid */
.rg-kpi-grid { display:grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 8px; }
.rg-kpi-card {
    position:relative;
    min-height: 86px;
    padding: 12px 11px;
    border-radius: 18px;
    background: linear-gradient(145deg, rgba(255,255,255,0.07), rgba(255,255,255,0.025));
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.06), 0 14px 32px rgba(0,0,0,0.22);
    overflow:hidden;
}
.rg-kpi-card:after {
    content:""; position:absolute; right:-16px; top:-18px; width:56px; height:56px; border-radius:50%;
    background: radial-gradient(circle, rgba(201,168,76,0.18), transparent 65%);
}
.rg-kpi-icon { font-size: 1.02rem; opacity: .95; margin-bottom: 5px; }
.rg-kpi-value { font-size: 1.05rem; font-weight: 900; color: #fff8df; line-height: 1.1; }
.rg-kpi-label { margin-top: 5px; font-size: .66rem; letter-spacing:.08em; text-transform: uppercase; color:#8190b6; font-weight: 850; }
.rg-health-card {
    margin-top: 12px;
    padding: 13px 13px;
    border-radius: 18px;
    background: linear-gradient(135deg, rgba(0,229,160,0.10), rgba(61,139,255,0.08));
    border: 1px solid rgba(0,229,160,0.22);
}
.rg-health-top { display:flex; justify-content:space-between; align-items:center; font-size:.72rem; font-weight:850; color:#cbd5ff; }
.rg-health-bar { height:7px; margin-top:9px; border-radius:999px; background:rgba(255,255,255,0.08); overflow:hidden; }
.rg-health-fill { height:100%; border-radius:999px; background:linear-gradient(90deg,#00E5A0,#3D8BFF,#C9A84C); box-shadow:0 0 18px rgba(0,229,160,0.35); }
.rg-mini-footer {
    margin-top: 14px;
    padding: 14px;
    border-radius: 18px;
    background: rgba(0,0,0,0.23);
    border: 1px solid rgba(255,255,255,0.07);
    color:#8b97bd;
    font-size:.68rem;
    line-height:1.65;
    letter-spacing:.03em;
}
.rg-mini-footer b { color:#C9A84C; }
/* Recent search buttons */
section[data-testid="stSidebar"] div.stButton > button {
    border-radius: 14px !important;
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    color: #dce4ff !important;
    font-weight: 750 !important;
    transition: .2s ease !important;
}
section[data-testid="stSidebar"] div.stButton > button:hover {
    transform: translateY(-1px);
    border-color: rgba(201,168,76,0.35) !important;
    box-shadow: 0 14px 28px rgba(0,0,0,0.22) !important;
}
</style>
""", unsafe_allow_html=True)



st.markdown("""
<style>
.rg-product-image-wrap{
    width:100%;
    height:320px;
    border-radius:28px;
    overflow:hidden;
    background:linear-gradient(135deg, rgba(124,58,237,.18), rgba(14,165,233,.10));
    border:1px solid rgba(201,168,76,.25);
    box-shadow:0 24px 70px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.08);
    display:flex;
    align-items:center;
    justify-content:center;
}
.rg-product-image-wrap img{
    width:100%;
    height:100%;
    object-fit:cover;
    display:block;
}
</style>
""", unsafe_allow_html=True)


# ─── Force Product Images To Render Properly ──────────────────────────────────
st.markdown("""
<style>
.rg-product-image-wrap {
    width: 100% !important;
    height: 330px !important;
    border-radius: 28px !important;
    overflow: hidden !important;
    background: #080812 !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    margin-bottom: 18px !important;
}
.rg-product-image-wrap img {
    width: 100% !important;
    height: 100% !important;
    object-fit: cover !important;
    object-position: center !important;
    display: block !important;
    border-radius: 28px !important;
}
</style>
""", unsafe_allow_html=True)

# ─── Plotly Theme ─────────────────────────────────────────────────────────────
COLORS = ["#C9A84C", "#7B61FF", "#00E5A0", "#3D8BFF", "#FF4D6D", "#FFB800", "#34d399", "#a78bfa"]

PLOT_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="'Outfit', sans-serif", color="#8a8aaa", size=11),
    margin=dict(l=12, r=12, t=38, b=12),
    colorway=COLORS,
)
GRID = dict(
    xaxis=dict(gridcolor="rgba(255,255,255,0.04)", zerolinecolor="rgba(255,255,255,0.06)"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.04)", zerolinecolor="rgba(255,255,255,0.06)"),
)

# ─── Currency Formatter ───────────────────────────────────────────────────────
def fmt(amount):
    amount = int(amount)
    if amount < 0:
        return f"-{fmt(-amount)}"
    s = str(amount)
    if len(s) <= 3:
        return f"₹{s}"
    last3, rest = s[-3:], s[:-3]
    groups = []
    while len(rest) > 2:
        groups.insert(0, rest[-2:])
        rest = rest[:-2]
    if rest:
        groups.insert(0, rest)
    return f"₹{','.join(groups)},{last3}"

# ─── Budget Parser ────────────────────────────────────────────────────────────
def parse_budget(query: str):
    q = query.lower().replace(',','').replace('₹','').replace('rs.','').replace('rs','').replace('inr','')
    for pattern, mult in [
        (r'(\d+\.?\d*)\s*(?:lakh|lakhs|lac|lacs)', 100_000),
        (r'(\d+\.?\d*)\s*k\b', 1_000),
        (r'(\d+\.?\d*)\s*(?:thousand|thousands)', 1_000),
    ]:
        m = re.search(pattern, q)
        if m:
            return int(float(m.group(1)) * mult)
    m = re.search(r'(?:under|below|<|max|budget of|budget|upto|up to|within)\s*(\d+)', q)
    if m:
        return int(m.group(1))
    m = re.search(r'(\d{4,})', q)
    if m:
        val = int(m.group(1))
        if val >= 500:
            return val
    return None

# ─── Session Init ─────────────────────────────────────────────────────────────
for k, v in [
    ('cart', []),
    ('wishlist', []),
    ('search_query', ""),
    ('search_results', None),
    ('extracted_intent', {}),
    ('compare_ids', []),
    ('search_history', []),
]:
    if k not in st.session_state:
        st.session_state[k] = v

# ─── Load Data ────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    return get_products(5000)

df_all   = load_data()
kpis     = get_kpis(df_all)
brand_intel = get_brand_intelligence(df_all)
cat_trends  = get_category_trends(df_all)

@st.cache_resource
def build_nlp(df):
    df = df.copy()
    df['corpus'] = (
        df['name'] + ' ' + df['category'] + ' ' + df['brand'] + ' ' +
        df['description'] + ' ' + df['tags'].apply(lambda x: ' '.join(x))
    )
    vec = TfidfVectorizer(stop_words='english', max_features=8000, ngram_range=(1, 2))
    mat = vec.fit_transform(df['corpus'])
    return vec, mat

vectorizer, tfidf_matrix = build_nlp(df_all)

# ══════════════════════════════════════════════════════════════════════════════
# INTENT EXTRACTION
# ══════════════════════════════════════════════════════════════════════════════
CATEGORY_KEYWORDS = {
    "Laptops":            ["laptop","laptops","notebook","macbook","ultrabook","coding laptop","gaming laptop","student laptop","office laptop","workstation"],
    "Smartphones":        ["mobile","phone","smartphone","android","5g phone","iphone","handset","cellphone","cell phone"],
    "Earbuds":            ["earbuds","earphones","headphones","bass","headset","tws","wireless earbuds","neckband","in-ear","buds"],
    "Smart Watches":      ["smartwatch","smart watch","watch","fitness band","fitness tracker","wearable","band"],
    "Home Appliances":    ["fridge","refrigerator","washing machine","washer","ac","air conditioner","tv","television","led tv","ceiling fan","fan"],
    "Kitchen Appliances": ["mixer","grinder","induction","cooker","microwave","oven","toaster","kettle","air fryer","blender"],
    "Gaming Accessories": ["gaming mouse","gaming keyboard","controller","gaming headset","joystick","gamepad","rgb","mechanical keyboard"],
    "Office Accessories": ["printer","monitor","webcam","desk","chair","hub","docking station","office mouse","office keyboard"],
}

USE_CASE_KEYWORDS = {
    "Gaming":      ["gaming","game","fps","esports","rtx","rgb","streamer"],
    "Coding":      ["coding","programming","developer","ide","python","software"],
    "Office":      ["office","work","corporate","business","productivity","wfh"],
    "Student":     ["student","college","university","study","budget","affordable"],
    "Travel":      ["travel","lightweight","portable","slim","thin","commute"],
    "Fitness":     ["fitness","running","gym","workout","sport","health tracking"],
    "Photography": ["camera","photo","photography","selfie","portrait"],
    "Music":       ["music","bass","audio","sound","listening"],
}

FEATURE_KEYWORDS = {
    "Battery":       ["battery","backup","battery life","mah","long battery"],
    "Gaming":        ["gaming","rtx","gpu","graphics","fps","refresh rate"],
    "Camera":        ["camera","megapixel","mp","photography","selfie"],
    "ANC":           ["anc","noise cancel","noise cancellation","active noise"],
    "Fast Charging": ["fast charging","quick charge","turbo charge"],
    "5G":            ["5g"],
    "AMOLED":        ["amoled","oled","super amoled"],
    "Wireless":      ["wireless","bluetooth","wifi"],
    "Waterproof":    ["waterproof","water resistant","ip68","ip67"],
    "RTX Graphics":  ["rtx","nvidia","geforce","graphics card","gpu"],
}

PREMIUM_BRANDS = {"Apple","Samsung","Sony","Dell","HP","Lenovo","ASUS","OnePlus","Bose","Garmin","Razer","Logitech","Sennheiser","Microsoft"}

def extract_intent(query: str) -> dict:
    intent = {
        "budget": None, "brand": None, "category": None,
        "features": [], "use_case": None,
        "price_preference": None, "brand_tier": None,
        "query_specificity": "low",
    }
    q = query.lower()
    intent["budget"] = parse_budget(query)
    if intent["budget"]:
        intent["price_preference"] = "budget_conscious" if intent["budget"] < 10000 else (
            "premium" if intent["budget"] > 80000 else "mid"
        )
    for b in sorted(df_all['brand'].unique(), key=len, reverse=True):
        if b.lower() in q:
            intent["brand"] = b
            intent["brand_tier"] = "premium" if b in PREMIUM_BRANDS else "value"
            break
    best_cat, best_len = None, 0
    for cat, keywords in CATEGORY_KEYWORDS.items():
        for kw in keywords:
            if kw in q and len(kw) > best_len:
                best_cat, best_len = cat, len(kw)
    intent["category"] = best_cat
    for feat, keywords in FEATURE_KEYWORDS.items():
        if any(kw in q for kw in keywords):
            intent["features"].append(feat)
    best_uc, best_uc_len = None, 0
    for uc, keywords in USE_CASE_KEYWORDS.items():
        for kw in keywords:
            if kw in q and len(kw) > best_uc_len:
                best_uc, best_uc_len = uc, len(kw)
    intent["use_case"] = best_uc
    signals = sum([bool(intent["budget"]), bool(intent["brand"]),
                   bool(intent["category"]), len(intent["features"]) > 0,
                   bool(intent["use_case"])])
    intent["query_specificity"] = "high" if signals >= 4 else ("medium" if signals >= 2 else "low")
    return intent

# ══════════════════════════════════════════════════════════════════════════════
# SCORING ENGINE
# ══════════════════════════════════════════════════════════════════════════════
def _budget_score(price, budget):
    if budget is None:
        return 65.0, "no_budget"
    ratio = price / budget
    if ratio <= 0.65:
        return 60.0 + ratio * 30.0, "under_budget"
    elif ratio <= 0.95:
        return 85.0 + (ratio - 0.65) * 50.0, "sweet_spot"
    elif ratio <= 1.0:
        return 80.0, "tight_budget"
    elif ratio <= 1.10:
        return max(25.0, 55.0 - (ratio - 1.0) * 300), "slightly_over"
    else:
        return max(0.0, 20.0 - (ratio - 1.1) * 100), "over_budget"

def _pop_score(rating, reviews):
    n = max(reviews, 1)
    p = (rating - 1.0) / 4.0
    z = 1.96
    denom = 1 + z**2 / n
    centre = p + z**2 / (2*n)
    spread = z * math.sqrt(p*(1-p)/n + z**2/(4*n**2))
    return min(100.0, ((centre - spread) / denom) * 100.0)

def _feat_score(product_tags, intent_features):
    if not intent_features:
        return 50.0
    prod = {t.lower() for t in product_tags}
    matched = sum(1 for f in intent_features if any(f.lower() in t or t in f.lower() for t in prod))
    return min(100.0, (matched / len(intent_features)) * 100.0)

def _usecase_bonus(row, use_case):
    if not use_case:
        return 0.0
    uc = use_case.lower()
    uc_cat_map = {
        "gaming":      ["Laptops","Gaming Accessories","Earbuds"],
        "coding":      ["Laptops","Office Accessories"],
        "office":      ["Laptops","Office Accessories"],
        "student":     ["Laptops","Smartphones","Earbuds"],
        "travel":      ["Laptops","Smartphones","Earbuds","Smart Watches"],
        "fitness":     ["Smart Watches","Earbuds","Smartphones"],
        "photography": ["Smartphones"],
        "music":       ["Earbuds"],
    }
    bonus = 10.0 if row["category"] in uc_cat_map.get(uc, []) else 0.0
    bonus += sum(8.0 for t in [x.lower() for x in row.get("tags",[])] if uc in t)
    return min(20.0, bonus)

def _vfm_score(price, rating, budget):
    budget_usage = (price / budget) if budget and budget > 0 else 0.5
    return min(100.0, ((rating / 5.0) / max(budget_usage, 0.05)) * 50.0)

def _delivery_score(d):
    return {"Tomorrow": 100.0, "2-3 Days": 75.0, "4-5 Days": 50.0, "Within a week": 30.0}.get(d, 50.0)

def _stock_score(s):
    if s == 0: return 0.0
    return min(100.0, 40.0 + math.log1p(s) * 10.0)

def _trust_score(brand_trust):
    return min(100.0, brand_trust)

# ══════════════════════════════════════════════════════════════════════════════
# SEARCH ENGINE
# ══════════════════════════════════════════════════════════════════════════════
def search_products(query: str, top_k: int = 10):
    intent   = extract_intent(query)
    budget   = intent["budget"]
    category = intent["category"]

    pool = df_all.copy()
    if category:
        cat_pool = pool[pool['category'] == category]
        if len(cat_pool) >= 5:
            pool = cat_pool

    if budget:
        within = pool[pool['price'] <= budget]
        pool = within if len(within) >= 5 else (
            pool[pool['price'] <= budget * 1.12] if len(pool[pool['price'] <= budget * 1.12]) >= 3 else pool
        )

    if pool.empty:
        pool = df_all.copy()

    q_vec = vectorizer.transform([query])
    idx   = pool.index.tolist()
    sims  = cosine_similarity(q_vec, tfidf_matrix[idx]).flatten()
    pool  = pool.copy()
    pool['_tfidf'] = sims

    scored = []
    for rec in pool.to_dict('records'):
        price, rating, reviews = rec['price'], rec['rating'], rec['reviews']
        brand_trust = rec.get('brand_trust_score', 75)

        s_text     = rec['_tfidf'] * 100.0
        s_budget, blabel = _budget_score(price, budget)
        s_pop      = _pop_score(rating, reviews)
        s_feat     = _feat_score(rec['tags'], intent['features'])
        s_vfm      = _vfm_score(price, rating, budget)
        s_brand    = 15.0 if (intent['brand'] and rec['brand'] == intent['brand']) else 0.0
        s_usecase  = _usecase_bonus(rec, intent['use_case'])
        s_delivery = _delivery_score(rec['delivery_estimate'])
        s_stock    = _stock_score(rec['stock'])
        s_trust    = _trust_score(brand_trust)

        spec = intent['query_specificity']
        if spec == 'high':
            w = dict(text=0.12, budget=0.26, pop=0.10, feat=0.16, vfm=0.12,
                     brand=0.08, usecase=0.04, delivery=0.03, stock=0.03, trust=0.06)
        elif spec == 'medium':
            w = dict(text=0.18, budget=0.20, pop=0.14, feat=0.13, vfm=0.11,
                     brand=0.06, usecase=0.05, delivery=0.04, stock=0.02, trust=0.07)
        else:
            w = dict(text=0.24, budget=0.12, pop=0.20, feat=0.09, vfm=0.10,
                     brand=0.05, usecase=0.05, delivery=0.04, stock=0.02, trust=0.09)

        composite = (
            s_text    * w['text']   + s_budget   * w['budget'] +
            s_pop     * w['pop']    + s_feat      * w['feat']   +
            s_vfm     * w['vfm']    + s_brand     * w['brand']  +
            s_usecase * w['usecase']+ s_delivery  * w['delivery']+
            s_stock   * w['stock']  + s_trust     * w['trust']
        )
        composite = max(38.0, min(99.5, composite))

        rec['match_score']   = round(composite, 1)
        rec['_budget_label'] = blabel
        rec['_signals']      = dict(
            text=s_text, budget=s_budget, popularity=s_pop,
            features=s_feat, vfm=s_vfm, brand=s_brand,
            usecase=s_usecase, delivery=s_delivery, stock=s_stock, trust=s_trust,
        )
        scored.append(rec)

    scored.sort(key=lambda x: x['match_score'], reverse=True)
    return pd.DataFrame(scored[:top_k]), intent

# ══════════════════════════════════════════════════════════════════════════════
# RENDER HELPERS
# ══════════════════════════════════════════════════════════════════════════════
def render_stars(rating: float) -> str:
    full  = int(rating)
    half  = 1 if (rating - full) >= 0.5 else 0
    empty = 5 - full - half
    s  = ''.join('<span class="sf">★</span>' for _ in range(full))
    s += ''.join('<span class="sh">★</span>' for _ in range(half))
    s += ''.join('<span class="se">★</span>' for _ in range(empty))
    return f'<div class="stars-wrap">{s}</div>'

def pill_cls(score: float) -> str:
    if score >= 88: return "high"
    if score >= 75: return "mid"
    return "low"

def avail_cls(av: str) -> str:
    return {"In Stock":"dot-green","Low Stock":"dot-amber","Critical Stock":"dot-red"}.get(av,"dot-green")

def build_reason(row, query, intent, rank) -> str:
    sigs   = row.get('_signals', {})
    blabel = row.get('_budget_label', 'no_budget')
    budget = intent.get('budget')
    items  = []

    if budget:
        price = row['price']
        ratio = price / budget * 100
        diff  = budget - price
        if blabel == 'sweet_spot':
            items.append(f"priced at <b>{fmt(price)}</b>, using {ratio:.0f}% of your {fmt(budget)} budget — ideal value zone")
        elif blabel in ('under_budget', 'tight_budget'):
            items.append(f"priced at <b>{fmt(price)}</b>, saving you <b>{fmt(diff)}</b> vs your budget")
        elif blabel == 'slightly_over':
            items.append(f"<b>{fmt(row['price'] - budget)}</b> above budget but delivers significantly better performance")
        else:
            items.append(f"priced at {fmt(price)}")

    if row.get('rating', 0) >= 4.5 and row.get('reviews', 0) >= 5000:
        items.append(f"outstanding <b>{row['rating']}/5</b> rating from {row['reviews']:,} verified buyers")
    elif row.get('rating', 0) >= 4.2:
        items.append(f"rated <b>{row['rating']}/5</b> by {row['reviews']:,} customers")

    if intent.get('features') and sigs.get('features', 0) > 55:
        matched = [f for f in intent['features'] if any(f.lower() in t.lower() for t in row.get('tags',[]))]
        if matched:
            items.append(f"covers your requested features: <b>{', '.join(matched)}</b>")

    if intent.get('use_case') and sigs.get('usecase', 0) > 5:
        items.append(f"optimized for <b>{intent['use_case'].lower()}</b> workflows")

    if intent.get('brand') and row.get('brand') == intent['brand']:
        items.append(f"your preferred brand <b>{row['brand']}</b>")
    elif row.get('brand') in PREMIUM_BRANDS:
        items.append(f"backed by <b>{row['brand']}'s</b> pan-India service network")

    if row.get('emi_status') == 'Available':
        items.append("EMI / No-Cost financing available")
    if "Tomorrow" in row.get('delivery_estimate', ''):
        items.append("<b>next-day delivery</b> eligible")
    if row.get('is_trending'):
        items.append("currently <b>trending</b> in this category")

    item_type = row.get('category', 'product').lower().rstrip('s')
    base = f"This {item_type} is recommended because it "
    if len(items) >= 2:
        body = base + ", ".join(items[:-1]) + ", and " + items[-1] + "."
    elif items:
        body = base + items[0] + "."
    else:
        body = f"Strong price-performance ratio in the {row.get('category','product')} segment."

    bar_data = [
        ("Text Match",  sigs.get('text', 0),       "#C9A84C"),
        ("Budget Fit",  sigs.get('budget', 0),      "#00E5A0"),
        ("Popularity",  sigs.get('popularity', 0),  "#FFB800"),
        ("Features",    sigs.get('features', 0),    "#3D8BFF"),
        ("Value/Money", sigs.get('vfm', 0),         "#FF4D6D"),
        ("Brand Trust", sigs.get('trust', 0),       "#a78bfa"),
    ]
    bars = ""
    for label, val, color in bar_data:
        w = int(min(100, max(0, val)))
        bars += f"""<div class="sb-row">
          <span class="sb-label">{label}</span>
          <div class="sb-track"><div class="sb-fill" style="width:{w}%;background:{color};"></div></div>
          <span class="sb-num">{w}</span>
        </div>"""

    badge = ""
    if rank == 1:
        badge = '<div class="best-badge">🏆 BEST OVERALL MATCH · Highest composite AI score</div>'

    return f"""{badge}{body}
    <div class="signal-bars">
      <div class="sb-title">Score Breakdown — 10 Signals</div>
      {bars}
    </div>"""

def render_spec_table(specs: dict) -> str:
    if not specs:
        return ""
    rows = "".join(
        f'<tr><td class="spec-key">{k}</td><td class="spec-val">{v}</td></tr>'
        for k, v in specs.items()
    )
    return f'<table class="spec-table"><tbody>{rows}</tbody></table>'

def render_card(row: dict, query="", intent=None, rank=None, compact=False) -> str:
    mc   = pill_cls(row['match_score'])
    ac   = avail_cls(row['availability'])
    stars = render_stars(row['rating'])
    tags  = "".join(f'<span class="ctag">{t}</span>' for t in row['tags'][:4])
    specs = render_spec_table(row.get('specs', {}))
    conf  = int(min(100, row['match_score']))
    reason = build_reason(row, query, intent or {}, rank or 99)
    img   = row.get("image_url","")
    trust = row.get('brand_trust_score', 75)
    trending = row.get('is_trending', False)

    best_ribbon = '<div class="best-ribbon">🌟 Best Match</div>' if rank == 1 else ""
    trend_badge  = '<span class="trend-badge">🔥 Trending</span>' if trending else ""
    emi_badge    = '<span class="emi-badge">EMI ✓</span>' if row.get('emi_status')=='Available' else ""

    compare_cb = f"""
    <div style="display:flex;align-items:center;gap:6px;margin-top:8px;">
      <span class="compare-label">Add to Compare</span>
    </div>"""

    return f"""
<div class="pcard" id="card-{row['id']}">
  {best_ribbon}
  <div class="pcard-img">
    <img src="{img}" alt="{row['name']}" loading="lazy"/>
    <div class="img-fade"></div>
    <div class="match-pill {mc}">{row['match_score']:.1f}%</div>
    {trend_badge}
  </div>
  <div class="pcard-body">
    <div class="brand-row">
      <span class="brand-name">{row['brand']}</span>
      <span class="cat-chip">{row['category']}</span>
    </div>
    <div class="prod-name">{row['name']}</div>
    <div class="prod-desc">{row['description']}</div>
    <div class="price-row">
      <span class="price-main">{fmt(row['price'])}</span>
      {emi_badge}
    </div>
    <div class="stars-row">
      {stars}
      <span class="rat-num">{row['rating']}</span>
      <span class="rev-count">({row['reviews']:,} reviews)</span>
    </div>
    <div class="meta-grid">
      <div class="mc"><span class="mi">🛡️</span><span><b>{row.get('warranty','1 Year')}</b> warranty</span></div>
      <div class="mc"><span class="mi">💳</span><span>EMI <b>{row.get('emi_status','N/A')}</b></span></div>
      <div class="mc"><span class="mi">🚚</span><span>Ships <b>{row.get('delivery_estimate','2-3 Days')}</b></span></div>
      <div class="mc"><span class="mi">📦</span><span><b>{row.get('stock',0)}</b> units</span></div>
    </div>
    <div class="trust-row">
      <span class="trust-label">Brand Trust</span>
      <div class="trust-bar-track">
        <div class="trust-bar-fill" style="width:{trust}%;"></div>
      </div>
      <span class="trust-val">{trust}/100</span>
    </div>
    <div class="conf-wrap">
      <div class="conf-hdr">
        <span class="conf-label">AI Confidence</span>
        <span class="conf-pct">{conf}%</span>
      </div>
      <div class="conf-track"><div class="conf-fill" style="width:{conf}%;"></div></div>
    </div>
    <div class="tags-row">{tags}</div>
    <div class="avail-row">
      <div class="avail-dot {ac}"></div>
      <span class="avail-txt">{row['availability']}</span>
      <span class="launched-txt">· {row.get('launched','Last 6 months')}</span>
    </div>
    {f'<div class="specs-section"><div class="specs-title">📋 Specifications</div>{specs}</div>' if specs else ''}
    <div class="ai-panel">
      <div class="ai-panel-label">⬡ AI Recommendation Intelligence</div>
      <div class="ai-panel-body">{reason}</div>
    </div>
  </div>
</div>"""

# ══════════════════════════════════════════════════════════════════════════════
# COMPARISON TABLE
# ══════════════════════════════════════════════════════════════════════════════


def get_product_image(row):
    """
    Guaranteed product visual as a real PNG image.
    This does NOT depend on internet links, SVG support, or HTML <img>.
    Streamlit can always render this PIL image.
    """
    rec = row.to_dict() if hasattr(row, "to_dict") else dict(row)
    name = str(rec.get("name", "Product"))[:42]
    brand = str(rec.get("brand", "Brand"))[:24]
    category = str(rec.get("category", "Product"))[:26]

    cat_l = category.lower()
    accent_map = {
        "laptop": (96, 165, 250),
        "smartphone": (34, 197, 94),
        "mobile": (34, 197, 94),
        "earbud": (167, 139, 250),
        "audio": (167, 139, 250),
        "watch": (245, 158, 11),
        "gaming": (239, 68, 68),
        "kitchen": (251, 146, 60),
        "home": (56, 189, 248),
        "appliance": (56, 189, 248),
        "office": (20, 184, 166),
    }
    accent = (96, 165, 250)
    for key, value in accent_map.items():
        if key in cat_l:
            accent = value
            break

    width, height = 1000, 650
    img = Image.new("RGB", (width, height), (7, 7, 15))
    px = img.load()

    # Premium gradient background
    for y in range(height):
        for x in range(width):
            t = (x / width + y / height) / 2
            r = int(10 + accent[0] * 0.08 * (1 - t))
            g = int(12 + accent[1] * 0.07 * (1 - t))
            b = int(26 + accent[2] * 0.10 * (1 - t))
            px[x, y] = (r, g, b)

    draw = ImageDraw.Draw(img, "RGBA")

    def font(size, bold=False):
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
        ]
        for f in candidates:
            try:
                return ImageFont.truetype(f, size)
            except Exception:
                pass
        return ImageFont.load_default()

    f_brand = font(34, True)
    f_small = font(22, True)
    f_cat = font(58, True)
    f_name = font(32, False)
    f_big = font(110, True)
    f_note = font(25, True)

    # Glass cards and accents
    gold = (201, 168, 76)
    white = (245, 245, 248)
    muted = (148, 163, 184)
    accent_rgba = (*accent, 120)

    draw.rounded_rectangle((44, 44, 956, 606), radius=44, fill=(8, 11, 22, 220), outline=(*gold, 85), width=2)
    draw.rounded_rectangle((84, 82, 916, 222), radius=30, fill=(16, 24, 39, 230), outline=(*accent, 120), width=2)
    draw.text((120, 130), "ROYAL GRAPHITE", fill=gold, font=f_brand)
    draw.text((120, 178), "AI COMMERCE PRODUCT VISUAL", fill=muted, font=f_small)

    # Decorative circles
    draw.ellipse((690, 110, 955, 375), fill=(*accent, 38))
    draw.ellipse((800, 90, 940, 230), fill=(*gold, 30))
    draw.text((740, 185), "RG", fill=(*white, 230), font=f_big)

    draw.rounded_rectangle((92, 272, 908, 492), radius=32, fill=(11, 18, 32, 235), outline=(255, 255, 255, 38), width=2)
    draw.text((128, 326), brand, fill=muted, font=f_small)
    draw.text((128, 390), category, fill=white, font=f_cat)
    draw.text((128, 448), name, fill=(209, 213, 219), font=f_name)

    # Progress bar / visual label
    draw.rounded_rectangle((126, 522, 646, 542), radius=10, fill=(51, 65, 85))
    draw.rounded_rectangle((126, 522, 500, 542), radius=10, fill=accent)
    draw.text((126, 575), "Verified product visual generated locally", fill=accent, font=f_note)

    return img

def get_product_image_uri(row):
    """Return a local PNG product visual as a base64 data URI for HTML use."""
    image = get_product_image(row)
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"

def _clean_html_text(value: str) -> str:
    """Remove HTML tags from generated explanation text for safe Streamlit-native display."""
    value = re.sub(r"<[^>]+>", "", str(value))
    value = value.replace("&nbsp;", " ").replace("·", "·")
    return re.sub(r"\s+", " ", value).strip()

def render_product_native(row, query="", intent=None, rank=1, show_compare=False):
    """
    Premium one-by-one Streamlit-native product card.
    This avoids raw HTML rendering issues and keeps alignment stable.
    """
    rec = row.to_dict() if hasattr(row, "to_dict") else dict(row)
    intent = intent or {}

    name = str(rec.get("name", "Product"))
    brand = str(rec.get("brand", "Brand"))
    category = str(rec.get("category", "Category"))
    desc = str(rec.get("description", ""))
    img_svg = get_product_image(rec)
    price = rec.get("price", 0)
    rating = rec.get("rating", 0)
    reviews = rec.get("reviews", 0)
    score = float(rec.get("match_score", 0))
    trust = int(rec.get("brand_trust_score", 75))
    stock = rec.get("stock", 0)
    tags = rec.get("tags", []) or []
    specs = rec.get("specs", {}) or {}
    signals = rec.get("_signals", {}) or {}

    with st.container(border=True):
        if rank == 1:
            st.markdown("🏆 **Best Overall Match** · Highest AI recommendation score")

        left, right = st.columns([1.25, 2.35], vertical_alignment="top")

        with left:
            # Streamlit-native image rendering is more reliable than HTML <img>.
            # The visual is generated locally as SVG, so it works even when online image links fail.
            st.image(img_svg, caption=name, use_container_width=True)

            badge_cols = st.columns(2)
            badge_cols[0].metric("AI Score", f"{score:.1f}%")
            badge_cols[1].metric("Brand Trust", f"{trust}/100")

            st.progress(min(100, int(score)), text="AI Confidence")
            st.progress(min(100, trust), text="Brand Trust")

        with right:
            st.caption(f"{brand} · {category}")
            st.markdown(f"### {name}")
            if rec.get("is_trending"):
                st.markdown("🔥 **Trending now**")
            st.write(desc)

            price_cols = st.columns([1.2, 1, 1, 1])
            price_cols[0].markdown(f"## {fmt(price)}")
            price_cols[1].markdown(f"⭐ **{rating}/5**")
            price_cols[2].markdown(f"💬 **{reviews:,} reviews**")
            price_cols[3].markdown(f"📦 **{stock} units**")

            meta1, meta2, meta3, meta4 = st.columns(4)
            meta1.markdown(f"🛡️ **{rec.get('warranty', '1 Year')}**")
            meta1.caption("Warranty")
            meta2.markdown(f"💳 **{rec.get('emi_status', 'N/A')}**")
            meta2.caption("EMI")
            meta3.markdown(f"🚚 **{rec.get('delivery_estimate', '2-3 Days')}**")
            meta3.caption("Delivery")
            meta4.markdown(f"✅ **{rec.get('availability', 'In Stock')}**")
            meta4.caption("Availability")

            if tags:
                st.markdown("**Key Tags**")
                st.markdown(" ".join([f"`{str(t)}`" for t in tags[:6]]))

        if specs:
            st.markdown("#### 📋 Specifications")
            spec_df = pd.DataFrame(
                [{"Specification": str(k), "Value": str(v)} for k, v in specs.items()]
            )
            st.dataframe(spec_df, hide_index=True, use_container_width=True, height=min(250, 38 * (len(spec_df) + 1)))

        st.markdown("#### ⬡ AI Recommendation Intelligence")
        reason_raw = build_reason(rec, query, intent, rank)
        reason_text = _clean_html_text(reason_raw).split("Score Breakdown")[0].strip()
        st.success(reason_text)

        if signals:
            st.markdown("#### 📊 Score Breakdown — 10 Signals")
            signal_cols = st.columns(2)
            signal_items = list(signals.items())
            for idx, (label, val) in enumerate(signal_items):
                with signal_cols[idx % 2]:
                    val_int = int(min(100, max(0, float(val))))
                    nice_label = str(label).replace("_", " ").title()
                    st.progress(val_int, text=f"{nice_label}: {val_int}%")

        b1, b2, b3 = st.columns([1, 1, 1])
        with b1:
            if st.button("🛒 Add to Cart", key=f"cart_native_{rec.get('id')}_{rank}", use_container_width=True):
                st.session_state.cart.append(rec)
                st.toast("✅ Added to cart!")
        with b2:
            if st.button("⚡ Buy Now", key=f"buy_native_{rec.get('id')}_{rank}", type="primary", use_container_width=True):
                st.session_state.cart.append(rec)
                st.toast("Proceeding to checkout…")
                time.sleep(0.2)
                st.rerun()
        with b3:
            if show_compare:
                pid = rec.get("id")
                label = "✓ Compared" if pid in st.session_state.compare_ids else "⚖️ Compare"
                if st.button(label, key=f"compare_native_{pid}_{rank}", use_container_width=True):
                    if pid not in st.session_state.compare_ids:
                        if len(st.session_state.compare_ids) < 4:
                            st.session_state.compare_ids.append(pid)
                            st.toast("Added to comparison!")
                        else:
                            st.toast("Max 4 products for comparison.")
                    else:
                        st.session_state.compare_ids.remove(pid)
                        st.toast("Removed from comparison.")
                    st.rerun()

def render_comparison(df_compare):
    if df_compare.empty or len(df_compare) < 2:
        return ""
    cols = df_compare.columns.tolist()
    headers = "".join(f'<th class="cmp-th">{row["name"][:28]}…</th>' for _,row in df_compare.iterrows())
    
    def row_html(label, key, transform=None):
        vals = ""
        for _,r in df_compare.iterrows():
            val = r.get(key, "—")
            if transform:
                val = transform(val)
            vals += f'<td class="cmp-td">{val}</td>'
        return f'<tr><td class="cmp-label">{label}</td>{vals}</tr>'

    rows = "".join([
        row_html("Price",           "price",             lambda x: fmt(x)),
        row_html("Rating",          "rating",            lambda x: f"⭐ {x}/5"),
        row_html("Reviews",         "reviews",           lambda x: f"{x:,}"),
        row_html("Match Score",     "match_score",       lambda x: f"{x}%"),
        row_html("Brand Trust",     "brand_trust_score", lambda x: f"{x}/100"),
        row_html("Delivery",        "delivery_estimate"),
        row_html("EMI",             "emi_status"),
        row_html("Warranty",        "warranty"),
        row_html("Availability",    "availability"),
    ])
    return f"""
<div class="cmp-wrap">
  <table class="cmp-table">
    <thead><tr><th class="cmp-th-first">Feature</th>{headers}</tr></thead>
    <tbody>{rows}</tbody>
  </table>
</div>"""

# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown(f"""
    <div class="rg-side-shell">
      <div class="rg-brand-row">
        <div class="rg-gem-orb">💎</div>
        <div>
          <div class="rg-brand-name">Royal Graphite</div>
          <div class="rg-brand-sub">AI Commerce · India</div>
        </div>
      </div>
      <div class="rg-engine-pill">
        <span><span class="rg-live-dot"></span>ENGINE v9.0 LIVE</span>
        <span>10-SIGNAL AI</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="rg-nav-title">Navigation Command Center</div>', unsafe_allow_html=True)
    page = st.radio("", [
        "🔍  AI Search",
        "📊  Analytics",
        "🏷️  Market Intel",
        f"🛒  Cart ({len(st.session_state.cart)})",
    ], label_visibility="collapsed")

    st.markdown("---")

    st.markdown('<div class="rg-nav-title">Live Commerce Intelligence</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="rg-kpi-grid">
      <div class="rg-kpi-card">
        <div class="rg-kpi-icon">📦</div>
        <div class="rg-kpi-value">{kpis['total_products']:,}</div>
        <div class="rg-kpi-label">Products</div>
      </div>
      <div class="rg-kpi-card">
        <div class="rg-kpi-icon">🏷️</div>
        <div class="rg-kpi-value">{kpis['total_brands']}</div>
        <div class="rg-kpi-label">Brands</div>
      </div>
      <div class="rg-kpi-card">
        <div class="rg-kpi-icon">⭐</div>
        <div class="rg-kpi-value">{kpis['avg_rating']}</div>
        <div class="rg-kpi-label">Avg Rating</div>
      </div>
      <div class="rg-kpi-card">
        <div class="rg-kpi-icon">🔥</div>
        <div class="rg-kpi-value">{kpis['trending_count']}</div>
        <div class="rg-kpi-label">Trending</div>
      </div>
    </div>
    <div class="rg-health-card">
      <div class="rg-health-top">
        <span>Catalog Health</span>
        <span>{kpis['in_stock_pct']}% In Stock</span>
      </div>
      <div class="rg-health-bar"><div class="rg-health-fill" style="width:{kpis['in_stock_pct']}%"></div></div>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.search_history:
        st.markdown("---")
        st.markdown('<div class="rg-nav-title">Recent AI Searches</div>', unsafe_allow_html=True)
        for h in st.session_state.search_history[-4:]:
            if st.button(f"↩ {h[:40]}", key=f"hist_{h[:20]}", use_container_width=True):
                st.session_state.search_query = h
                with st.spinner("Searching..."):
                    res, intent = search_products(h, top_k=10)
                    st.session_state.search_results = res
                    st.session_state.extracted_intent = intent
                st.rerun()

    st.markdown("---")
    st.markdown(f"""
    <div class="rg-mini-footer">
      <b>ROYAL GRAPHITE COMMERCE</b><br>
      Adaptive NLP · TF-IDF Matching · Composite Scoring<br>
      Catalog: <b>{len(df_all):,}</b> products · Currency: <b>INR ₹</b><br>
      Mode: India Market Intelligence
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# PAGE: AI SEARCH
# ══════════════════════════════════════════════════════════════════════════════
if "AI Search" in page:
    st.markdown("""
    <div class="hero">
      <div class="hero-badge"><span class="hb-dot"></span>AI SHOPPING INTELLIGENCE · INDIA EDITION v9.0</div>
      <h1 class="hero-h1">Find exactly what you need<br><span class="gold-text">with 10-signal AI precision</span></h1>
      <p class="hero-sub">Describe your need naturally — budget, brand, features, use case.<br>
      Our engine scores 5,000+ real Indian products across 10 intelligence signals.</p>
    </div>""", unsafe_allow_html=True)

    _, mc, _ = st.columns([1, 5, 1])
    with mc:
        query = st.text_input("",
            value=st.session_state.search_query,
            placeholder="e.g. gaming laptop under ₹80,000 with RTX 4060, good battery, for coding too",
            key="qinput")

        _, bc, _ = st.columns([1.5, 2, 1.5])
        with bc:
            st.markdown('<div class="search-btn-wrap">', unsafe_allow_html=True)
            search_clicked = st.button("💎 Analyze & Recommend", use_container_width=True, type="primary")
            st.markdown('</div>', unsafe_allow_html=True)

        if search_clicked:
            if query.strip():
                st.session_state.search_query = query
                if query not in st.session_state.search_history:
                    st.session_state.search_history.append(query)
                with st.spinner("🧠 Analyzing intent across 10 intelligence signals…"):
                    time.sleep(0.35)
                    results, intent = search_products(query, top_k=10)
                    st.session_state.search_results  = results
                    st.session_state.extracted_intent = intent
                    st.session_state.compare_ids      = []
                st.rerun()
            else:
                st.warning("Please describe what you're looking for.")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Results ───────────────────────────────────────────────────────────────
    if st.session_state.search_results is not None and not st.session_state.search_results.empty:
        intent = st.session_state.extracted_intent
        query  = st.session_state.search_query
        df     = st.session_state.search_results

        # ── Intent Banner ────────────────────────────────────────────────────
        chips = ""
        if intent.get('category'):
            chips += f'<span class="ic cat">📦 {intent["category"]}</span>'
        if intent.get('budget'):
            chips += f'<span class="ic bud">💰 Budget: {fmt(intent["budget"])}</span>'
        if intent.get('brand'):
            chips += f'<span class="ic brd">🏷️ {intent["brand"]}</span>'
        for f in intent.get('features', []):
            chips += f'<span class="ic ftr">⚙️ {f}</span>'
        if intent.get('use_case'):
            chips += f'<span class="ic uc">🎯 {intent["use_case"]}</span>'
        spec_color = {"high":"#00E5A0","medium":"#FFB800","low":"#FF4D6D"}[intent.get('query_specificity','low')]
        chips += f'<span class="ic" style="background:rgba(255,77,109,0.1);color:#FF4D6D;border:1px solid rgba(255,77,109,0.25);">Specificity: {intent.get("query_specificity","low").upper()}</span>'

        _, bncol, _ = st.columns([0.5, 9, 0.5])
        with bncol:
            st.markdown(f"""
            <div class="intent-banner">
              <div class="ib-icon">🧠</div>
              <div style="flex:1;min-width:0">
                <div class="ib-label">NLP Intent Extraction · 10-Signal Adaptive Scoring Engine</div>
                <div class="ib-query">Query: <em>"{query}"</em></div>
                <div class="ib-chips">{chips}</div>
              </div>
            </div>""", unsafe_allow_html=True)

        # ── Results count + compare toggle ──────────────────────────────────
        c_left, c_right = st.columns([6, 2])
        with c_left:
            st.markdown(f"""<div class="res-hdr">
              Showing <span class="res-n">{len(df)}</span> AI-ranked recommendations
              <span class="res-sub">· Sorted by composite score</span>
            </div>""", unsafe_allow_html=True)
        with c_right:
            show_compare = st.checkbox("Enable Comparison Mode", key="cmp_toggle")

        # ── Product Cards: One-by-one premium native layout ───────────────────
        for i, (_, row) in enumerate(df.iterrows()):
            rank = i + 1
            render_product_native(row, query=query, intent=intent, rank=rank, show_compare=show_compare)
            st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

        # ── Comparison Table ─────────────────────────────────────────────────
        if show_compare and len(st.session_state.compare_ids) >= 2:
            st.markdown("---")
            st.markdown('<div class="sec-title">⚖️ Product Comparison</div>', unsafe_allow_html=True)
            cmp_df = df[df['id'].isin(st.session_state.compare_ids)].copy()
            st.markdown(render_comparison(cmp_df), unsafe_allow_html=True)
            if st.button("🗑 Clear Comparison", key="clear_cmp"):
                st.session_state.compare_ids = []
                st.rerun()

        # ── Mini Analytics for search ─────────────────────────────────────
        st.markdown("---")
        st.markdown('<div class="sec-title">📊 Results Intelligence</div>', unsafe_allow_html=True)
        a1, a2, a3 = st.columns(3)
        with a1:
            fig = px.bar(df.head(10), x='name', y='match_score',
                         color='match_score', color_continuous_scale=[[0,'#1a1a2e'],[1,'#C9A84C']],
                         text=df.head(10)['match_score'].apply(lambda x: f"{x:.0f}%"))
            fig.update_layout(**PLOT_LAYOUT, **GRID, height=260, showlegend=False,
                              coloraxis_showscale=False, title_text="Match Scores")
            fig.update_xaxes(tickangle=-40, tickfont=dict(size=8),
                             ticktext=[n[:14]+"…" for n in df.head(10)['name']],
                             tickvals=list(range(len(df.head(10)))))
            fig.update_traces(textposition='outside', textfont_size=9)
            st.plotly_chart(fig, use_container_width=True)
        with a2:
            fig = px.scatter(df, x='price', y='rating', size='reviews',
                             color='match_score', color_continuous_scale=[[0,'#1a1a2e'],[1,'#C9A84C']],
                             hover_data=['name','brand'], size_max=35)
            if intent.get('budget'):
                fig.add_vline(x=intent['budget'], line_dash="dash", line_color="#00E5A0",
                              annotation_text="Budget", annotation_font_color="#00E5A0")
            fig.update_layout(**PLOT_LAYOUT, **GRID, height=260, showlegend=False,
                              coloraxis_showscale=False, title_text="Price vs Rating")
            st.plotly_chart(fig, use_container_width=True)
        with a3:
            sig_avg = {}
            for s_dict in df['_signals']:
                for k, v in s_dict.items():
                    sig_avg[k] = sig_avg.get(k, 0) + v
            sig_avg = {k: round(v/len(df), 1) for k,v in sig_avg.items()}
            fig = go.Figure(go.Bar(
                x=list(sig_avg.values()), y=list(sig_avg.keys()),
                orientation='h',
                marker_color=["#C9A84C","#00E5A0","#FFB800","#3D8BFF","#FF4D6D","#a78bfa","#34d399","#60a5fa","#fbbf24","#f472b6"],
                text=[f"{v}" for v in sig_avg.values()], textposition='outside',
            ))
            fig.update_layout(**PLOT_LAYOUT, **GRID, height=260, showlegend=False,
                              title_text="Avg Signal Scores")
            st.plotly_chart(fig, use_container_width=True)

    else:
        # ── Popular Searches ──────────────────────────────────────────────
        st.markdown('<div class="popular-hdr">✦ Most searched in India right now</div>', unsafe_allow_html=True)
        popular = [
            ("📱", "Suggest a mobile under ₹30,000 with excellent camera and 5G"),
            ("💻", "Gaming laptop under ₹80,000 with RTX 4060 and good battery"),
            ("⌚", "Smart watch for fitness tracking under ₹5,000"),
            ("🎧", "Wireless earbuds with ANC and deep bass under ₹3,000"),
            ("🏠", "Energy efficient 1.5 ton AC under ₹40,000 with Wi-Fi"),
            ("🍳", "Air fryer under ₹8,000 for healthy home cooking"),
        ]
        p1, p2, p3 = st.columns(3)
        for idx, (emoji, text) in enumerate(popular):
            with [p1, p2, p3][idx % 3]:
                st.markdown('<div class="pop-btn-wrap">', unsafe_allow_html=True)
                if st.button(f"{emoji} {text}", key=f"pop_{idx}", use_container_width=True):
                    st.session_state.search_query = text
                    st.session_state.search_history.append(text)
                    with st.spinner("Analyzing…"):
                        time.sleep(0.3)
                        res, intent = search_products(text, top_k=10)
                        st.session_state.search_results  = res
                        st.session_state.extracted_intent = intent
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)

        # ── Category Quick Browse ────────────────────────────────────────
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="popular-hdr">✦ Browse by Category</div>', unsafe_allow_html=True)
        cat_icons = {"Smartphones":"📱","Laptops":"💻","Earbuds":"🎧","Smart Watches":"⌚",
                     "Home Appliances":"🏠","Kitchen Appliances":"🍳","Gaming Accessories":"🎮","Office Accessories":"🖥️"}
        cat_cols = st.columns(4)
        for idx, (cat, icon) in enumerate(cat_icons.items()):
            with cat_cols[idx % 4]:
                tr = cat_trends.get(cat, {})
                cnt = tr.get('product_count', 0)
                avg_p = tr.get('avg_price', 0)
                st.markdown(f"""<div class="cat-card">
                  <div class="cc-icon">{icon}</div>
                  <div class="cc-name">{cat}</div>
                  <div class="cc-meta">{cnt} products · Avg {fmt(avg_p)}</div>
                </div>""", unsafe_allow_html=True)
                if st.button(f"Browse {cat.split()[0]}", key=f"bc_{cat}", use_container_width=True):
                    q = f"Best {cat.lower()} with good ratings"
                    st.session_state.search_query = q
                    with st.spinner("Loading…"):
                        res, intent = search_products(q, top_k=10)
                        st.session_state.search_results  = res
                        st.session_state.extracted_intent = intent
                    st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: ANALYTICS
# ══════════════════════════════════════════════════════════════════════════════
elif "Analytics" in page:
    is_ctx = st.session_state.search_results is not None and not st.session_state.search_results.empty
    df_t   = st.session_state.search_results if is_ctx else df_all
    q_lbl  = st.session_state.search_query if is_ctx else "All Products"

    if is_ctx:
        st.info(f"📊 Contextual analytics for: **\"{q_lbl}\"** · {len(df_t)} results")
    else:
        st.info("📊 Global catalog analytics · Run an AI Search to see contextual insights")

    st.markdown(f"""
    <div style="padding:2rem 0 1.5rem">
      <div class="hero-badge" style="margin-bottom:14px"><span class="hb-dot"></span>REAL-TIME ANALYTICS DASHBOARD</div>
      <div class="hero-h1" style="font-size:2rem;margin-bottom:6px">{"Recommendation Intelligence" if is_ctx else "Catalog Intelligence"}</div>
      <div style="font-size:0.88rem;color:#5a5a78;">{"Contextual view — AI search results" if is_ctx else "Global view — 5,000+ catalog products"}</div>
    </div>""", unsafe_allow_html=True)

    # KPI Row
    k1, k2, k3, k4, k5, k6 = st.columns(6)
    kpi_items = [
        (k1, "📦", str(len(df_t)), "Products", ""),
        (k2, "⭐", str(round(df_t['rating'].mean(), 2)), "Avg Rating", ""),
        (k3, "💰", fmt(int(df_t['price'].median())), "Median Price", ""),
        (k4, "✅", str(len(df_t[df_t['stock'] > 10])), "In Stock", ""),
        (k5, "🏷️", str(df_t['brand'].nunique()), "Brands", ""),
        (k6, "🔥", str(int(df_t['is_trending'].sum())) if 'is_trending' in df_t.columns else "—", "Trending", ""),
    ]
    for col, icon, val, label, sub in kpi_items:
        with col:
            st.markdown(f"""<div class="kpi-card">
              <div class="kpi-icon">{icon}</div>
              <div class="kpi-val">{val}</div>
              <div class="kpi-label">{label}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Row 1: Category + Brand
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="sec-title">📦 Category Distribution</div>', unsafe_allow_html=True)
        cat_d = df_t["category"].value_counts().reset_index()
        cat_d.columns = ["Category","Count"]
        fig = go.Figure(go.Pie(
            labels=cat_d["Category"], values=cat_d["Count"], hole=0.62,
            textinfo='percent+label', textfont=dict(size=10),
            marker=dict(colors=COLORS),
        ))
        fig.update_layout(**PLOT_LAYOUT, height=320, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        st.markdown('<div class="sec-title">🏷️ Top Brands by Volume</div>', unsafe_allow_html=True)
        br_d = df_t.groupby("brand").size().sort_values(ascending=False).head(12).reset_index(name='Count')
        fig = px.bar(br_d, x="Count", y="brand", orientation='h',
                     color="Count", color_continuous_scale=[[0,"#0d0d1a"],[1,"#C9A84C"]])
        fig.update_layout(**PLOT_LAYOUT, **GRID, height=320, showlegend=False, coloraxis_showscale=False)
        fig.update_yaxes(categoryorder='total ascending', tickfont=dict(size=10))
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # Row 2: Price dist + Availability + Segment
    c3, c4, c5 = st.columns([3,2,2])
    with c3:
        st.markdown('<div class="sec-title">💰 Price Distribution</div>', unsafe_allow_html=True)
        fig = px.histogram(df_t, x="price", nbins=40, color_discrete_sequence=["#7B61FF"])
        if is_ctx and st.session_state.extracted_intent.get('budget'):
            budget = st.session_state.extracted_intent['budget']
            fig.add_vline(x=budget, line_dash="solid", line_color="#00E5A0",
                          annotation_text="Your Budget", annotation_font_color="#00E5A0", annotation_font_size=10)
        fig.add_vline(x=df_t["price"].median(), line_dash="dash", line_color="#C9A84C",
                      annotation_text="Median", annotation_font_color="#C9A84C", annotation_font_size=10)
        fig.update_layout(**PLOT_LAYOUT, **GRID, height=280)
        st.plotly_chart(fig, use_container_width=True)
    with c4:
        st.markdown('<div class="sec-title">📦 Stock Status</div>', unsafe_allow_html=True)
        inv = df_t["availability"].value_counts().reset_index()
        inv.columns = ["Status","Count"]
        cmap = {"In Stock":"#00E5A0","Low Stock":"#FFB800","Critical Stock":"#FF4D6D"}
        fig = go.Figure(go.Bar(
            x=inv["Status"], y=inv["Count"],
            marker_color=[cmap.get(s,"#7B61FF") for s in inv["Status"]],
            text=inv["Count"], textposition='outside', textfont=dict(size=11,color="#8a8aaa"),
        ))
        fig.update_layout(**PLOT_LAYOUT, **GRID, height=280, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    with c5:
        st.markdown('<div class="sec-title">💎 Price Segments</div>', unsafe_allow_html=True)
        if 'price_segment' in df_t.columns:
            seg = df_t["price_segment"].value_counts().reset_index()
            seg.columns = ["Segment","Count"]
            fig = px.bar(seg, x="Segment", y="Count",
                         color="Count", color_continuous_scale=[[0,"#0d0d1a"],[1,"#C9A84C"]])
            fig.update_layout(**PLOT_LAYOUT, **GRID, height=280, showlegend=False, coloraxis_showscale=False)
            fig.update_xaxes(tickangle=-20, tickfont=dict(size=9))
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # Row 3: Rating by brand + Signal breakdown / scatter
    c6, c7 = st.columns(2)
    with c6:
        st.markdown('<div class="sec-title">⭐ Avg Rating by Brand</div>', unsafe_allow_html=True)
        br_rat = (df_t.groupby("brand")
                  .agg(avg_rating=("rating","mean"), count=("id","count"))
                  .query("count >= 2")
                  .sort_values("avg_rating", ascending=False).head(15).reset_index())
        fig = px.bar(br_rat, x="brand", y="avg_rating",
                     color="avg_rating", color_continuous_scale=[[0,"#0d0d1a"],[1,"#C9A84C"]],
                     text=br_rat["avg_rating"].apply(lambda x: f"{x:.1f}"))
        fig.update_layout(**PLOT_LAYOUT, **GRID, height=300, showlegend=False,
                          coloraxis_showscale=False, yaxis_range=[3.5,5.0])
        fig.update_traces(textposition='outside', textfont_size=9)
        fig.update_xaxes(tickangle=-35, tickfont=dict(size=9))
        st.plotly_chart(fig, use_container_width=True)
    with c7:
        if is_ctx and '_signals' in df_t.columns:
            st.markdown('<div class="sec-title">⚡ Signal Scores (Top Results)</div>', unsafe_allow_html=True)
            sig_df = pd.DataFrame(df_t['_signals'].tolist())
            sig_df['Product'] = [n[:18]+"…" for n in df_t['name'].values]
            sig_m = sig_df.melt(id_vars='Product', var_name='Signal', value_name='Score')
            fig = px.bar(sig_m, x='Product', y='Score', color='Signal',
                         barmode='group', color_discrete_sequence=COLORS)
            fig.update_layout(**PLOT_LAYOUT, **GRID, height=300)
            fig.update_xaxes(tickangle=-30, tickfont=dict(size=8))
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.markdown('<div class="sec-title">📊 Price vs Rating Bubble</div>', unsafe_allow_html=True)
            sample = df_t.sample(min(500, len(df_t)), random_state=42)
            fig = px.scatter(sample, x="price", y="rating", color="category",
                             size="reviews", hover_data=["name","brand"],
                             size_max=20, opacity=0.75, color_discrete_sequence=COLORS)
            fig.update_layout(**PLOT_LAYOUT, **GRID, height=300)
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # Row 4: Brand Trust Scores + VFM Index
    c8, c9 = st.columns(2)
    with c8:
        st.markdown('<div class="sec-title">🛡️ Brand Trust Scores</div>', unsafe_allow_html=True)
        if 'brand_trust_score' in df_t.columns:
            bt = df_t.groupby("brand")["brand_trust_score"].first().sort_values(ascending=False).head(15).reset_index()
            bt.columns = ["brand","trust"]
            fig = px.bar(bt, x="brand", y="trust",
                         color="trust", color_continuous_scale=[[0,"#0d0d1a"],[1,"#7B61FF"]],
                         text=bt["trust"].apply(lambda x: f"{int(x)}"))
            fig.update_layout(**PLOT_LAYOUT, **GRID, height=280, showlegend=False,
                              coloraxis_showscale=False, yaxis_range=[60,100])
            fig.update_traces(textposition='outside', textfont_size=9)
            fig.update_xaxes(tickangle=-35, tickfont=dict(size=9))
            st.plotly_chart(fig, use_container_width=True)
    with c9:
        st.markdown('<div class="sec-title">💡 Value-for-Money Index (Top Products)</div>', unsafe_allow_html=True)
        if 'vfm_index' in df_t.columns:
            vfm = df_t.nlargest(12, 'vfm_index')[['name','vfm_index','brand','price']].copy()
            vfm['label'] = vfm['name'].str[:20] + "…"
            fig = px.bar(vfm, x="label", y="vfm_index",
                         color="vfm_index", color_continuous_scale=[[0,"#0d0d1a"],[1,"#00E5A0"]],
                         text=vfm["vfm_index"].apply(lambda x: f"{x:.1f}"),
                         hover_data=["brand","price"])
            fig.update_layout(**PLOT_LAYOUT, **GRID, height=280, showlegend=False,
                              coloraxis_showscale=False)
            fig.update_traces(textposition='outside', textfont_size=9)
            fig.update_xaxes(tickangle=-35, tickfont=dict(size=9))
            st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: MARKET INTELLIGENCE
# ══════════════════════════════════════════════════════════════════════════════
elif "Market Intel" in page:
    st.markdown(f"""
    <div style="padding:2rem 0 1.5rem">
      <div class="hero-badge" style="margin-bottom:14px"><span class="hb-dot"></span>MARKET INTELLIGENCE DASHBOARD</div>
      <div class="hero-h1" style="font-size:2rem;margin-bottom:6px">Indian Tech Market Insights</div>
      <div style="font-size:0.88rem;color:#5a5a78;">Category trends, brand intelligence, and market share analysis</div>
    </div>""", unsafe_allow_html=True)

    # Category Trend Cards
    st.markdown('<div class="sec-title">🔥 Category Intelligence</div>', unsafe_allow_html=True)
    cat_cols = st.columns(4)
    for idx, (cat, data) in enumerate(cat_trends.items()):
        with cat_cols[idx % 4]:
            hot = ", ".join(data['hot_features'][:2])
            st.markdown(f"""<div class="intel-card">
              <div class="ic-cat">{cat}</div>
              <div class="ic-stat">{fmt(data['avg_price'])}</div>
              <div class="ic-label">Avg Price</div>
              <div class="ic-stat2">⭐ {data['avg_rating']}</div>
              <div class="ic-label">Avg Rating</div>
              <div class="ic-hot">🔥 {hot}</div>
              <div class="ic-top">Top Brand: <b>{data['top_brand']}</b></div>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")

    # Brand Intelligence Table
    st.markdown('<div class="sec-title">🏆 Brand Intelligence Matrix</div>', unsafe_allow_html=True)
    top_brands = brand_intel.head(20).copy()
    top_brands['avg_price'] = top_brands['avg_price'].apply(lambda x: fmt(x))
    top_brands['avg_rating'] = top_brands['avg_rating'].apply(lambda x: f"⭐ {x}")
    top_brands['total_reviews'] = top_brands['total_reviews'].apply(lambda x: f"{x:,}")
    top_brands['trust_score'] = top_brands['trust_score'].apply(lambda x: f"{'█' * int(x//10)}{'░' * (10 - int(x//10))} {int(x)}")
    top_brands = top_brands.rename(columns={
        'brand': 'Brand', 'product_count': 'SKUs', 'avg_rating': 'Rating',
        'avg_price': 'Avg Price', 'total_reviews': 'Total Reviews',
        'in_stock': 'In Stock', 'trust_score': 'Trust Score'
    })[['Brand','SKUs','Rating','Avg Price','Total Reviews','In Stock','Trust Score']]

    st.dataframe(
        top_brands,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Brand": st.column_config.TextColumn("Brand", width="medium"),
            "Trust Score": st.column_config.TextColumn("Trust Score", width="large"),
        }
    )

    st.markdown("---")

    # Market Share Charts
    st.markdown('<div class="sec-title">📊 Category Market Share</div>', unsafe_allow_html=True)
    ms1, ms2, ms3 = st.columns(3)
    for col, (cat, data) in zip([ms1, ms2, ms3], list(CATEGORY_MARKET_SHARE.items())[:3]):
        with col:
            fig = go.Figure(go.Pie(
                labels=list(data.keys()), values=list(data.values()),
                hole=0.5, textinfo='label+percent',
                textfont=dict(size=9),
                marker=dict(colors=COLORS),
            ))
            fig.update_layout(**PLOT_LAYOUT, height=260, showlegend=False, title_text=f"{cat} Share")
            st.plotly_chart(fig, use_container_width=True)

    # Price vs Trust Bubble
    st.markdown("---")
    st.markdown('<div class="sec-title">🎯 Brand: Price vs Trust Bubble Analysis</div>', unsafe_allow_html=True)
    bub_data = brand_intel.copy()
    bub_data['avg_price_num'] = df_all.groupby('brand')['price'].mean().reset_index()['price']
    bub_data = bub_data.dropna(subset=['avg_price_num'])
    fig = px.scatter(bub_data.head(30), x='avg_price_num', y='avg_rating',
                     size='product_count', color='trust_score',
                     hover_data=['brand'], text='brand',
                     color_continuous_scale=[[0,'#1a1a2e'],[1,'#C9A84C']],
                     size_max=40)
    fig.update_traces(textposition='top center', textfont_size=9)
    fig.update_layout(**PLOT_LAYOUT, **GRID, height=400, coloraxis_showscale=True,
                      coloraxis_colorbar=dict(title="Trust"))
    fig.update_xaxes(title_text="Average Price (₹)")
    fig.update_yaxes(title_text="Average Rating")
    st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: CART & CHECKOUT
# ══════════════════════════════════════════════════════════════════════════════
elif "Cart" in page:
    st.markdown("""
    <div style="padding:2rem 0 1.5rem">
      <div class="hero-badge" style="margin-bottom:14px"><span class="hb-dot"></span>SECURE CHECKOUT · UPI / EMI / COD</div>
      <div class="hero-h1" style="font-size:2rem;margin-bottom:6px">Shopping Cart</div>
      <div style="font-size:0.88rem;color:#5a5a78;">Review your AI-curated selections</div>
    </div>""", unsafe_allow_html=True)

    if not st.session_state.cart:
        st.markdown("""
        <div style="text-align:center;padding:5rem 2rem;color:#5a5a78;">
          <div style="font-size:3.5rem;margin-bottom:16px">🛒</div>
          <div style="font-family:'Outfit',sans-serif;font-size:1.3rem;font-weight:700;color:#3a3a55;margin-bottom:8px">Your cart is empty</div>
          <div style="font-size:0.85rem">Use the AI Search to discover and add products.</div>
        </div>""", unsafe_allow_html=True)
    else:
        cart_map = {}
        for item in st.session_state.cart:
            pid = item['id']
            if pid not in cart_map:
                cart_map[pid] = {"item": item, "qty": 0}
            cart_map[pid]["qty"] += 1

        left, right = st.columns([3, 2])
        total = 0

        with left:
            st.markdown(f'<div class="sec-title">🛒 Cart Items ({len(cart_map)})</div>', unsafe_allow_html=True)
            for pid, data in cart_map.items():
                row = data["item"]
                qty = data["qty"]
                item_total = row['price'] * qty
                total += item_total
                img = get_product_image_uri(row)
                trust = row.get('brand_trust_score', 75)

                st.markdown(f"""<div class="cart-row">
                  <div style="display:flex;gap:16px;align-items:flex-start">
                    <img src="{img}" style="width:88px;height:70px;object-fit:cover;border-radius:12px;flex-shrink:0;"/>
                    <div style="flex:1;min-width:0">
                      <div class="cart-pname">{row['name']}</div>
                      <div class="cart-pmeta">{row['brand']} · {row['category']}</div>
                      <div class="cart-price-row">{fmt(row['price'])} × {qty} = <strong style="color:#C9A84C">{fmt(item_total)}</strong></div>
                      <div style="font-size:0.7rem;color:#5a5a78;margin-top:3px">Brand Trust: {trust}/100 · Match: {row.get('match_score',0):.0f}%</div>
                    </div>
                  </div>
                </div>""", unsafe_allow_html=True)

                qc, dc = st.columns([3,1])
                with qc:
                    nq = st.number_input(f"Qty", min_value=1, max_value=20, value=qty,
                                         key=f"qty_{pid}", label_visibility="collapsed")
                    if nq != qty:
                        st.session_state.cart = [x for x in st.session_state.cart if x['id'] != pid]
                        st.session_state.cart.extend([row] * nq)
                        st.rerun()
                with dc:
                    if st.button("🗑️ Remove", key=f"del_{pid}", use_container_width=True):
                        st.session_state.cart = [x for x in st.session_state.cart if x['id'] != pid]
                        st.toast("Removed from cart.")
                        st.rerun()
                st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

        with right:
            st.markdown('<div class="sec-title">📋 Order Summary</div>', unsafe_allow_html=True)
            st.markdown('<div class="checkout-card">', unsafe_allow_html=True)
            discount = int(total * 0.02)
            shipping = 0 if total > 500 else 49
            gst      = int((total - discount) * 0.18)
            final    = total - discount + shipping + gst

            summary_rows = [
                ("Subtotal",            fmt(total)),
                ("Loyalty Discount (2%)", f"− {fmt(discount)}"),
                ("Shipping",            "FREE" if shipping == 0 else fmt(shipping)),
                ("GST (18%)",           fmt(gst)),
            ]
            rows_html = "".join(
                f'<div class="sum-row"><span>{r}</span><span>{v}</span></div>'
                for r,v in summary_rows
            )
            st.markdown(f"""{rows_html}
            <div class="sum-total">
              <span>Total Payable</span>
              <span class="sum-total-amt">{fmt(final)}</span>
            </div>""", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="sec-title">📝 Delivery Details</div>', unsafe_allow_html=True)
            name_i    = st.text_input("Full Name",      placeholder="e.g. Priya Sharma")
            addr_i    = st.text_area("Delivery Address", placeholder="e.g. 42 MG Road, Bangalore, Karnataka 560001", height=90)
            phone_i   = st.text_input("Phone Number",   placeholder="+91 98765 43210")
            pay_i     = st.selectbox("Payment Method", [
                "UPI (GPay / PhonePe / Paytm)",
                "Credit / Debit Card (Visa/MC/RuPay)",
                "Net Banking",
                "No-Cost EMI (0% for 6 months)",
                "Buy Now Pay Later",
                "Cash on Delivery",
            ])

            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("🎉 Confirm Order", type="primary", use_container_width=True):
                if not name_i or not addr_i:
                    st.warning("Please fill in your name and delivery address.")
                else:
                    oid = f"RGC-{random.randint(100000,999999)}"
                    st.balloons()
                    st.success(f"✅ Order confirmed! **Order ID: {oid}**")
                    st.markdown(f"""<div class="order-conf-card">
                      <strong style="color:#00E5A0">Order placed successfully!</strong><br>
                      Order ID: <code style="color:#C9A84C">{oid}</code><br>
                      Total charged: <strong>{fmt(final)}</strong><br>
                      Delivery to: {addr_i[:60]}…<br>
                      Payment: {pay_i}
                    </div>""", unsafe_allow_html=True)
                    st.session_state.cart = []
                    time.sleep(2)
                    st.rerun()  