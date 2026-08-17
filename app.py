"""TAG Smart Integrated Solutions | Session 04: Build the Analytical Model."""
from __future__ import annotations
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="TAG | Model Builder", page_icon="✦", layout="wide", initial_sidebar_state="expanded")
ROOT = Path(__file__).parent
NAV = ["Mission", "Model Builder", "Architecture", "Relationship Detective", "Filter Flow", "Same Data, Different Numbers", "Final Challenge", "Model Summary"]
TRACKED = NAV[:-1]

@st.cache_data(show_spinner=False)
def logo():
    try: return (ROOT / "logo.png").read_bytes()
    except FileNotFoundError: return None

def init():
    for x in TRACKED: st.session_state.setdefault(f"done_{x}", False)
    st.session_state.setdefault("model_score", None)

def progress(): return round(sum(st.session_state[f"done_{x}"] for x in TRACKED) / len(TRACKED) * 100)
def finish(x, label="Mark this architecture step complete"):
    if st.button(label, key=f"finish_{x}", use_container_width=True): st.session_state[f"done_{x}"] = True; st.toast("Progress recorded.")
def hero(k, h, p): st.markdown(f'<div class="hero"><div class="eyebrow">{k}</div><h1>{h}</h1><p>{p}</p></div>', unsafe_allow_html=True)
def card(t, b, i=""): st.markdown(f'<div class="card"><div class="card-title">{i} {t}</div>{b}</div>', unsafe_allow_html=True)

def css():
    st.markdown("""<style>
    .stApp{background:radial-gradient(circle at 88% -10%,#38266d 0,transparent 32%),#090d1b}[data-testid="stSidebar"]{background:#111027;border-right:1px solid #393660}.hero{padding:2.35rem 2.5rem;margin:.25rem 0 1.4rem;border:1px solid #514c83;border-radius:20px;background:linear-gradient(125deg,#231c4c,#121329 70%)}.hero h1{font-size:clamp(2.1rem,4vw,3.7rem);line-height:1.05;margin:.3rem 0 .65rem;color:#fff}.hero p{margin:0;max-width:790px;color:#d4d0ed;font-size:1.07rem}.eyebrow{color:#c5b4ff;font-weight:700;letter-spacing:.15em;font-size:.75rem;text-transform:uppercase}.card{height:100%;min-height:112px;padding:1.05rem 1.1rem;border:1px solid #494575;border-radius:13px;background:linear-gradient(145deg,#1b1a38,#111226);color:#d7d5e8}.card-title{font-size:1.05rem;font-weight:700;color:#fff;margin-bottom:.4rem}.schema{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}.schema div{padding:.8rem .3rem;text-align:center;border:1px solid #6b62a5;border-radius:8px;background:#26234d;color:#f0edff}.fact{border:2px solid #d2bc65!important;background:#3c3420!important}.notice{border-left:4px solid #f3bd55;background:#2c2418;padding:1rem 1.15rem;border-radius:8px}.meter{padding:1rem;border:1px solid #6f64b7;background:#211d48;color:#edeaff;border-radius:12px;text-align:center}.meter b{font-size:2rem;color:#d0c5ff}@media(max-width:700px){.hero{padding:1.5rem}.schema{grid-template-columns:1fr 1fr}}
    </style>""", unsafe_allow_html=True)

def sidebar():
    with st.sidebar:
        if x := logo(): st.image(x, width=155)
        else: st.markdown("### TAG\nSmart Integrated Solutions")
        st.markdown("### Model Builder"); st.caption("Power BI for Business Data Analysis")
        st.divider(); st.markdown("**SESSION 04 / 12**"); st.caption("PHASE 02 — BUILD")
        st.progress(progress()/100); st.caption(f"{progress()}% architecture progress")
        page=st.radio("Session navigation", NAV, label_visibility="collapsed")
        st.divider(); st.caption("Core principle"); st.markdown("**The model underneath determines how the numbers behave.**")
    return page

def mission():
    hero("Session 04 · NovaMart · Architecture Challenge", "A beautiful dashboard cannot fix a broken model.", "Prepared data becomes useful only when separated tables are connected into a logical architecture that mirrors the business.")
    a,b=st.columns(2,gap="large")
    with a: card("Dashboard A", "Beautiful visuals · $1.85M 2025 Revenue<br><br><b>Model:</b> bidirectional filters, fact-to-fact joins, duplicate keys. Result: over-reported total.", "⚠")
    with b: card("Dashboard B", "Simple visuals · $1.22M 2025 Revenue<br><br><b>Model:</b> star schema, clean 1-to-many relationships, single-direction filters. Result: reliable total.", "✓")
    choice=st.radio("Which one would you trust?", ["Dashboard A — it looks more polished", "Dashboard B — it is correctly modeled"], index=None)
    if st.button("Reveal architecture verdict",type="primary"):
        if choice and choice.startswith("Dashboard B"): st.success("Correct. The DAX formula can be perfect and still return the wrong result if the model is wrong.")
        else: st.warning("Visual polish is not the foundation. The model controls context, filter flow, and how numbers aggregate.")
    st.info("**Modeling question:** What real-world business item or activity does this table represent?")
    finish("Mission", "Enter the model builder")

def model_builder():
    hero("Interactive Model Builder", "Place the fact at the centre.", "Conceptually construct NovaMart’s star schema: descriptive dimensions surround the central transaction engine.")
    selected=st.multiselect("Select the tables that should connect to the Sales fact", ["Customer", "Product", "Date", "Region / Store", "Sales"], default=[])
    st.markdown('<div class="schema"><div>Dim_Customer<br><small>WHO</small></div><div>Dim_Product<br><small>WHAT</small></div><div class="fact">Fact_Sales<br><small>transaction engine</small></div><div>Dim_Date<br><small>WHEN</small></div><div>Dim_Store<br><small>WHERE</small></div></div>', unsafe_allow_html=True)
    if st.button("Validate model selection"):
        expected={"Customer","Product","Date","Region / Store"}
        if set(selected)==expected: st.success("Correct conceptual star. Customer, Product, Date, and Store / Region are dimensions that filter Fact_Sales.")
        else: st.error("Fact_Sales belongs in the centre; select all four descriptive dimensions around it.")
    cols=st.columns(3)
    for col,(t,b) in zip(cols,[("Fact table","Business events and additive metrics: Sales Amount, Quantity, Cost, Profit. It holds foreign keys and grows quickly."),("Dimension table","Descriptive attributes used to slice, group, and filter: Segment, Category, City, Year."),("Star schema","The Power BI gold standard: one fact table connected to dimensions through clean 1-to-many relationships.")]):
        with col: card(t,b,"✦")
    finish("Model Builder")

def architecture():
    hero("Architecture Foundations", "Keys, grain, and date tables make the model behave.", "A table represents a business entity or event. Keys establish how those entities belong together.")
    tabs=st.tabs(["Tables", "Keys", "Cardinality", "Grain", "Date table"])
    with tabs[0]: st.markdown("**Customers** = who buys; **Products** = what is sold; **Sales** = the transaction event. Define the real-world meaning before connecting tables.")
    with tabs[1]: st.markdown("**Primary Key (PK):** uniquely identifies each dimension record; no duplicates. **Foreign Key (FK):** references a PK and can repeat in Fact_Sales. Example: Dim_Customer[CustomerID] → Fact_Sales[CustomerID].")
    with tabs[2]: st.markdown("`1 : *` is recommended for most Power BI models: one Customer has many Sales. `* : *` has duplicate keys on both sides and introduces ambiguity, double counting, and performance risk; use a bridge table for genuine many-to-many business cases.")
    with tabs[3]: st.markdown("Grain answers what one row represents. Transaction-level Fact_Sales joined directly to monthly budget can duplicate the budget on every transaction and inflate variance reporting.")
    with tabs[4]: st.markdown("Build an explicit **Dim_Date** table with contiguous dates and a Date data type. Mark it as a date table; it enables reliable YoY, YTD, and rolling calculations. Do not rely on auto-generated date hierarchies for serious enterprise analytics.")
    st.markdown("#### Architecture check")
    answer=st.radio("What is the recommended relationship from Dim_Product to Fact_Sales?", ["Many-to-many", "One-to-many, single direction from dimension to fact", "Fact-to-fact"],index=None)
    if st.button("Check relationship"):
        if answer and answer.startswith("One-to-many"): st.success("Correct. The Product primary key is unique; it filters many Sales rows.")
        else: st.error("Use a clean 1-to-many relationship from a unique dimension key to the fact table.")
    finish("Architecture")

def detective():
    hero("Relationship Detective", "Find what is wrong before it becomes a believable KPI.", "Incorrect relationships create ambiguity, row multiplication, missing context, and numbers that look convincing but are wrong.")
    cases=[
        ("Fact_Sales connects directly to Fact_Budget; both have repeated DateKey values.", "Mixed grains and fact-to-fact relationship risk row multiplication. Use conformed dimensions and manage the monthly budget grain."),
        ("Dim_Customer[CustomerID] has duplicate values but is on the ‘one’ side.", "The primary key is not unique; it cannot safely serve as the dimension side. Fix the dimension or use a justified bridge design."),
        ("Customer ↔ Sales ↔ Product uses Both cross-filter direction.", "Bidirectional filters can create unintended paths, performance degradation, and duplicate counting. Prefer single direction dimension → fact."),
        ("A disconnected Dim_Date is used in a Year slicer.", "The date filter cannot reach Fact_Sales, so the slicer will not apply its intended context."),
    ]
    for i,(scenario,reason) in enumerate(cases,1):
        with st.expander(f"Scenario {i}: {scenario}"):
            pick=st.radio("What is wrong?", ["Choose", "Relationship / grain / filter architecture is broken", "Nothing — all models work this way"], key=f"detective_{i}")
            if st.button("Inspect relationship",key=f"inspect_{i}"):
                if pick.startswith("Relationship"): st.success(reason)
                else: st.warning("Inspect the table meaning, key uniqueness, grain, and direction—not just whether a line exists in Model view.")
    finish("Relationship Detective")

def filter_flow():
    hero("Filter Flow Simulator", "A slicer works only when context can travel.", "Filters naturally flow downward from the ‘one’ side (dimension) to the ‘many’ side (fact).")
    year=st.selectbox("Select Year in Dim_Date", [2025,2026])
    sales=[("N-101",2025,420), ("N-102",2026,600), ("N-103",2026,310), ("N-104",2025,290)]
    filtered=[x for x in sales if x[1]==year]
    st.markdown(f'<div class="schema"><div>Dim_Date<br><b>Year = {year}</b></div><div>→</div><div class="fact">Fact_Sales<br><b>{len(filtered)} matching records</b></div><div>→</div><div>SUM Revenue<br><b>€{sum(x[2] for x in filtered):,}</b></div></div>',unsafe_allow_html=True)
    st.dataframe({"Order":[x[0] for x in sales],"Year":[x[1] for x in sales],"Revenue (€)":[x[2] for x in sales],"Included":["✓" if x in filtered else "" for x in sales]},hide_index=True,use_container_width=True)
    direction=st.radio("Which direction is preferred for this relationship?", ["Dim_Date → Fact_Sales", "Fact_Sales → Dim_Date", "Both"],index=None)
    if st.button("Check filter flow"):
        if direction=="Dim_Date → Fact_Sales": st.success("Correct. Single-direction dimension-to-fact filtering is predictable and avoids ambiguous paths.")
        else: st.error("The intended path is from the dimension (one) side down to the fact (many) side.")
    finish("Filter Flow")

def different_numbers():
    hero("Same Data, Different Numbers", "Why did the KPI change?", "Both dashboards use `SUM(Sales[Amount])`, yet Dashboard A reports $1.85M and Dashboard B reports $1.22M.")
    a,b=st.columns(2)
    with a: card("Dashboard A: $1.85M", "Bad model: bidirectional filters, duplicate keys, and fact tables joined directly. Rows multiply during aggregation.","⚠")
    with b: card("Dashboard B: $1.22M", "Star schema: unique primary keys, enforced grain, and single-direction filters. The total is reliable.","✓")
    why=st.radio("Why did the number change?", ["The chart title is different", "The incorrect model duplicated rows and created ambiguous filter paths", "DAX automatically changes totals"],index=None)
    if st.button("Check root cause",type="primary"):
        if why and why.startswith("The incorrect"): st.success("Correct. The dashboard was not the problem—the model was. A calculation only knows the context the model gives it.")
        else: st.warning("Review cardinality, fact-to-fact joins, duplicate keys, and filter direction.")
    finish("Same Data, Different Numbers")

def final_challenge():
    hero("Final Challenge", "Build the correct NovaMart model.", "Use the prepared datasets to construct a clean, maintainable architecture before anyone writes DAX.")
    st.markdown("**Tables available:** Fact_Sales (CustomerID, ProductID, StoreID, DateKey, SalesAmount); Dim_Customer; Dim_Product; Dim_Store; Dim_Date.")
    fact=st.selectbox("Which is the fact table?",["Choose","Fact_Sales","Dim_Customer","Dim_Date"])
    keys=st.selectbox("Which is a correct key design?",["Choose","Dim_Customer[CustomerID] PK → Fact_Sales[CustomerID] FK","Fact_Sales[SalesAmount] PK → Dim_Product[ProductID] FK","Fact_Sales ↔ Fact_Budget many-to-many"])
    cardinality=st.selectbox("Cardinality for each dimension to Fact_Sales",["Choose","1 : * (one-to-many)","* : * (many-to-many)","1 : 1 for all sales"])
    date=st.radio("Date table requirement",["Use auto date/time only","Dedicated continuous Dim_Date marked as Date","Store dates as text"],index=None)
    direction=st.radio("Filter propagation",["Single direction: dimension → fact","Both directions everywhere","Fact → dimension"],index=None)
    if st.button("Validate NovaMart model",type="primary",use_container_width=True):
        answers=[fact=="Fact_Sales",keys.startswith("Dim_Customer"),cardinality=="1 : * (one-to-many)",date and date.startswith("Dedicated"),direction and direction.startswith("Single")]
        score=sum(answers)*20; st.session_state.model_score=score
        if score==100: st.session_state["done_Final Challenge"]=True
        st.markdown(f'<div class="meter"><b>{score}/100</b><br>NovaMart model design score</div>',unsafe_allow_html=True)
        st.caption("Strong model checklist: identify facts and dimensions, set unique PKs and FKs, use 1-to-many relationships, create a continuous date table, and enforce single-direction filter propagation.")

def summary():
    hero("Model Summary", "Build the model before the dashboard.", "Your model is a single source of truth: it determines how every later DAX measure and visual behaves.")
    a,b,c=st.columns(3)
    with a: card("Architecture progress",f"{progress()}%","✦")
    with b: card("Final challenge",f"{st.session_state.model_score}/100" if st.session_state.model_score is not None else "Not attempted","✦")
    with c: card("Next skill","Measures & DAX","→")
    st.markdown("## The dashboard is only as reliable as the model underneath it.")
    st.markdown("#### Professional Artifact")
    card("Model Checklist", "Your validated model output: identified fact and dimensions, unique primary keys, clean foreign keys, 1-to-many relationships, continuous date table, single-direction filter propagation.", "✦")
    if st.session_state.model_score==100: st.success("NEXT UNLOCKED: SESSION 05 — MEASURES & DAX")
    else: st.info("Complete the NovaMart model challenge to unlock Session 05.")
    text=f"TAG Smart Integrated Solutions — Session 04: Build the Analytical Model\nModel score: {st.session_state.model_score if st.session_state.model_score is not None else 'Not attempted'}\nKey takeaway: The dashboard is only as reliable as the model underneath it.\nNext: Session 05 — Measures & DAX\n"
    st.download_button("Download model summary",text,"TAG_Session_04_Model_Summary.txt","text/plain",use_container_width=True)

def main():
    init();css();page=sidebar(); {"Mission":mission,"Model Builder":model_builder,"Architecture":architecture,"Relationship Detective":detective,"Filter Flow":filter_flow,"Same Data, Different Numbers":different_numbers,"Final Challenge":final_challenge,"Model Summary":summary}[page]()
if __name__=="__main__":main()
