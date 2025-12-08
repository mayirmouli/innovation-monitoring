import streamlit as st
import pandas as pd

INPUT = "data/titles_weak_labels.csv"
OUTPUT = "data/titles_labeled.csv"

df = pd.read_csv(INPUT)

st.title("Title Relevance Annotation Tool")

if "idx" not in st.session_state:
    st.session_state.idx = 0

i = st.session_state.idx

if i >= len(df):
    st.success("All titles have been annotated! No more rows left.")
    st.stop()

row = df.iloc[i]

st.subheader(f"Title {i+1}/{len(df)}")
st.write(f"**{row['title']}**")

weak = row['weak_label']
st.write(f"Weak label suggestion: `{weak}`")

choice = st.radio(
    "Your label:",
    options=["Relevant (1)", "Not relevant (0)", "Skip (-1)"],
    index=0 if weak == 1 else (1 if weak == 0 else 2)
)

if st.button("Save & Next"):
    if choice == "Relevant (1)":
        df.at[i, "label"] = 1
    elif choice == "Not relevant (0)":
        df.at[i, "label"] = 0
    else:
        df.at[i, "label"] = -1

    df.to_csv(OUTPUT, index=False)
    st.session_state.idx += 1
    st.rerun()
