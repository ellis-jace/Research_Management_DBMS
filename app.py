"""Local research database interface. Run with python3 -m streamlit run app.py."""
from base64 import b64encode
from contextlib import closing
import sqlite3

import altair as alt
from mysql.connector import Error
import pandas as pd
import streamlit as st

import database as db

st.set_page_config(page_title="Research Registry", page_icon="🏛️", layout="wide")
st.html("""
<style>
/* Keep labels legible if the browser overrides the project theme. */
.stApp h2, .stApp [data-testid="stWidgetLabel"] p,
.st-key-results [data-testid="stMarkdownContainer"] > p {color:#e7ebfc!important}
button[data-variant="segmented_control"] {background:#151f34!important;color:#e7ebfc!important;border-color:#40516a!important}
button[data-variant="segmented_control"]:is([aria-checked="true"],:hover) {background:#19383e!important;color:#70dfc9!important;border-color:#70dfc9!important}
.stApp {background:radial-gradient(ellipse at 10% 0%,#222948,transparent 55%),#0b1120}
.block-container {max-width:1150px;padding-top:2.8rem;padding-bottom:3rem}
[data-testid="stHeader"] {background:transparent;height:2.4rem}
.st-key-filters,.st-key-results,.st-key-entry,.st-key-team {
 background:#151f34;border:1px solid #303d56!important;border-radius:18px!important;
 padding:22px!important;box-shadow:0 8px 24px #05092026}
[data-tag], [data-baseweb="tag"] {background:#205458!important;color:#d2fff6!important}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * {color:#bbcbe4!important}
h2 {font:600 1.35rem/1.4 sans-serif!important;letter-spacing:-.035em!important;padding:0!important}
[data-testid="stCaptionContainer"] p {color:#b2c2db}
.mast {position:relative;isolation:isolate;overflow:hidden;
 background:linear-gradient(110deg,#202944 18%,#332d63 66%,#174057);
 border:1px solid #454d75;border-radius:20px;padding:28px 34px}
.mast img {position:absolute;right:0;top:0;height:100%;width:67%;z-index:-1;
 mask-image:linear-gradient(90deg,transparent,black 44%)}
.brand {font:normal clamp(32px,4.5vw,52px)/1.15 Georgia,serif;color:#fafbff;letter-spacing:-1.7px}
.brand i {color:#9ce9db}
.over {display:flex;align-items:center;gap:10px;color:#d3d7ff;
 font:600 11px/1.4 sans-serif;letter-spacing:2.3px;margin-bottom:7px}
.over:before {content:"";background:#86e8d4;width:25px;height:2px}
@media(max-width:650px){.mast{padding:22px 18px}.mast img{opacity:.46}
.st-key-filters,.st-key-results,.st-key-entry,.st-key-team{padding:14px!important}
.over{font-size:9px}}
</style>
""")


def registry_header():
    # A set of smooth contour lines, scaled to the available header width.
    curves = "".join(
        f'<path d="M0 {110+i*3} C220 {140-i*6} 245 {-175+i*14} 430 {75+i*3} '
        f'S650 {-130+i*8} 810 {5+i*5}" stroke="url(#ink)"/>'
        for i in range(34)
    )
    artwork = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 150"
        preserveAspectRatio="none" fill="none" stroke-width="0.9">
        <defs><linearGradient id="ink"><stop stop-color="#9579ff"/>
        <stop offset=".5" stop-color="#baabff"/><stop offset="1" stop-color="#62ffde"/>
        </linearGradient></defs>{curves}</svg>"""
    encoded = b64encode(artwork.encode()).decode()
    st.html(f"""<div class="mast">
        <img alt="" src="data:image/svg+xml;base64,{encoded}">
        <div class="over">STUDY MANAGEMENT</div>
        <div class="brand">Research <i>Registry</i></div></div>""")


def rows(sql, params=()):
    with closing(db.connect_db()) as connection:
        with closing(connection.cursor(dictionary=True)) as cur:
            cur.execute(sql, params)
            return cur.fetchall()


def compare(sid, unit, key):
    groups = rows("SELECT Group_ID, Treatment_Type FROM STUDY_GROUP WHERE Study_ID=%s ORDER BY Group_ID", (sid,))
    names = {r["Group_ID"]: r["Treatment_Type"] for r in groups}
    types = rows("""SELECT DISTINCT M.Measurement_Type FROM MEASUREMENT M
        JOIN PARTICIPANT P ON P.Participant_ID=M.Participant_ID
        WHERE P.Study_ID=%s AND M.Measurement_Type IS NOT NULL ORDER BY M.Measurement_Type""", (sid,))
    if not names or not types:
        st.info("This study needs groups and measurements before you can compare results.")
        return
    with st.container(key="filters", border=True):
        st.subheader("Group comparison", anchor=False)
        left, right = st.columns([1, 2])
        kind = left.selectbox("Measurement type", [t["Measurement_Type"] for t in types],
                              index=len(types)-1, key=key+"type")
        ids = right.multiselect("Study groups", names.keys(), default=list(names),
                                format_func=lambda g: f"{names[g]} · {g}", key=key+"groups")
    if not ids:
        st.info("Select at least one study group.")
        return
    data = pd.DataFrame(db.Compare_Group_Results(sid, ids, kind))
    data["Mean_Value"] = pd.to_numeric(data["Mean_Value"], errors="coerce")
    data["Group"] = data.apply(lambda r: f"{r.Treatment_Type} ({r.Group_ID})", axis=1)
    data = data.rename(columns={"Participant_Count":"Participants", "Measurement_Count":"Measurements",
                                "Mean_Value":"Mean"})
    with st.container(key="results", border=True):
        st.subheader("Mean by group", anchor=False)
        st.markdown(f"{kind}  ·  {unit}  ·  {data.Participants.sum()} participants  ·  {data.Measurements.sum()} measurements")
        valid = data.dropna(subset=["Mean"])
        if not valid.empty:
            chart = alt.Chart(valid).mark_bar(color="#78dfcc", size=15, cornerRadius=4).encode(
                y=alt.Y("Group:N", sort=None, title=None, axis=alt.Axis(labelLimit=220, labelPadding=10)),
                x=alt.X("Mean:Q", title=unit, axis=alt.Axis(tickCount=7), scale=alt.Scale(zero=True)),
                tooltip=["Group", "Participants", "Measurements", alt.Tooltip("Mean:Q", format=".4g")]
            ).properties(height=max(130, 56*len(valid)), padding={"right":12})
            st.altair_chart(chart, width="stretch")
        if len(valid) < len(data):
            st.caption("Groups without numeric measurements have no bar and show a blank mean.")
        st.dataframe(data[["Group","Participants","Measurements","Mean"]], hide_index=True,
                     column_config={"Mean":st.column_config.NumberColumn(f"Mean ({unit})", format="%.4g")},
                     width="stretch")
        export = data.assign(Study_ID=sid).drop(columns="Group")
        st.download_button("Download results", export.to_csv(index=False).encode("utf-8-sig"),
                           f"study_{sid}_comparison.csv", "text/csv", icon=":material/download:")


def measure(sid, unit, key):
    people = rows("""SELECT P.Participant_ID, P.Group_ID, G.Treatment_Type
        FROM PARTICIPANT P LEFT JOIN STUDY_GROUP G
        ON G.Group_ID=P.Group_ID AND G.Study_ID=P.Study_ID
        WHERE P.Study_ID=%s ORDER BY P.Participant_ID""", (sid,))
    with st.container(key="entry", border=True):
        st.subheader("Pre-study measurement", anchor=False)
        if not people:
            st.info("This study has no participants.")
            return
        labels = {p["Participant_ID"]:f"Participant {p['Participant_ID']} · {p['Treatment_Type']} (group {p['Group_ID']})"
                  for p in people}
        pid = st.selectbox("Participant", labels.keys(), index=None, format_func=labels.get,
                           placeholder="Search by participant ID", key=key+"pid")
        if pid is None:
            return
        existing = rows("""SELECT Value FROM MEASUREMENT WHERE Participant_ID=%s
            AND LOWER(REPLACE(REPLACE(Measurement_Type, '-', ''), ' ', '')) = 'prestudy'""", (pid,))
        if existing:
            st.info(f"Participant {pid} already has a pre-study measurement of {existing[0]['Value']} {unit}.")
            return
        with st.form(key+f"entry{pid}"):
            a, b = st.columns(2)
            date = a.date_input("Measurement date", format="YYYY-MM-DD", key=key+f"d{pid}")
            value = b.number_input(f"Value ({unit})", value=None, format="%.6f", key=key+f"v{pid}")
            if st.form_submit_button("Save measurement", type="primary"):
                if value is None or date is None:
                    st.warning("Enter both a date and a numeric value.")
                else:
                    st.session_state.notice = db.Add_Prestudy_Measurement(pid, date.isoformat(), value)
                    st.rerun()


def team(sid, lead, key):
    members = rows("""SELECT R.* FROM RESEARCHER R JOIN RESEARCHER_STUDY RS
        ON R.Researcher_ID=RS.Researcher_ID WHERE RS.Study_ID=%s ORDER BY R.Researcher_ID""", (sid,))
    with st.container(key="team", border=True):
        st.subheader("Research team", anchor=False)
        if not members:
            st.info("No researchers are assigned to this study.")
            return
        labels = {r["Researcher_ID"]:f"{r.get('Name') or 'Researcher'} · ID {r['Researcher_ID']}" for r in members}
        st.dataframe(pd.DataFrame([{"Researcher":name,"Role":"Lead" if rid==lead else "Member"}
                                   for rid,name in labels.items()]), hide_index=True, width="stretch")
        rid = st.selectbox("Researcher to remove", labels.keys(), index=None, format_func=labels.get,
                           key=key+"rid", placeholder="Select a team member")
        if rid is None:
            return
        if rid == lead and len(labels)>1:
            st.warning("Remove the other team members before removing the lead researcher.")
            return
        if rid == lead:
            st.warning("This will also clear the study’s lead researcher.")
        st.caption("The researcher’s record and assignments to other studies will remain intact.")
        checked = st.checkbox(f"Remove {labels[rid]} from study {sid}", key=key+f"confirm{rid}")
        if st.button("Remove from study", disabled=not checked, type="primary"):
            st.session_state.notice = db.Remove_Researcher_From_Study(rid, sid)
            st.rerun()


def main():
    # The existing database module defaults to local records unless explicitly disabled.
    st.session_state["sample"] = False
    registry_header()
    study_col, settings = st.columns([4,1], vertical_alignment="bottom")
    settings.button("Refresh data", icon=":material/refresh:", width="stretch",
                    help="Reload records from MySQL. Saved changes take effect immediately.")
    if "notice" in st.session_state:
        st.success(st.session_state.pop("notice"))
    studies = {s["Study_ID"]:s for s in rows("SELECT * FROM STUDY ORDER BY Study_ID")}
    if not studies:
        st.info("No studies were found.")
        return
    sid = study_col.selectbox("Study", studies.keys(), key="study",
                              format_func=lambda i:f"{i}  ·  {studies[i].get('Title') or 'Study'}")
    key = f"study_{sid}_"
    actions = ["Compare groups", "Record measurement", "Manage researchers"]
    action = st.segmented_control("Workspace", actions, default=actions[0], label_visibility="collapsed",
                                  width="stretch")
    unit = studies[sid]["Measurement_Unit"] or "unit unspecified"
    if action == actions[1]:
        measure(sid, unit, key)
    elif action == actions[2]:
        team(sid, studies[sid]["Lead_Researcher_ID"], key)
    elif action:
        compare(sid, unit, key)
    else:
        st.info("Choose a workspace above.")


try:
    main()
except ValueError as exc:
    st.warning(str(exc))
except (FileNotFoundError, KeyError):
    st.error("Check the database configuration in database.py and ensure the database schema is correctly initialized. See README.md.")
except (Error, sqlite3.Error) as exc:
    if getattr(exc, "errno", None) == 1048:
        st.error("The database rejected a missing value. Removing the last lead requires a nullable Lead_Researcher_ID.")
    else:
        st.error(f"Database request failed (code {getattr(exc, 'errno', 'local')}). Check the connection, schema and input values.")
