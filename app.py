import streamlit as st
from groq import Groq

# ------------------ CONFIG ------------------
st.set_page_config(page_title="AI Bug Analyzer", layout="wide")

# ------------------ CUSTOM UI ------------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}
h1 {
    color: #00c8ff;
}
.stButton>button {
    background-color: #00c8ff;
    color: black;
    font-weight: bold;
    border-radius: 8px;
}
textarea {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ------------------ ADD YOUR API KEY HERE ------------------
client = Groq(api_key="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")

# ------------------ HEADER ------------------
st.title("💻 AI Code Bug Analyzer & Fixer")
st.caption("Detect bugs, understand errors, and get fixed code instantly")

# ------------------ LAYOUT ------------------
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 Input Code")

    uploaded_file = st.file_uploader("Upload code file (optional)")

    code_input = ""

    if uploaded_file:
        code_input = uploaded_file.read().decode("utf-8")
        st.text_area("Your Code", code_input, height=300)
    else:
        code_input = st.text_area("Paste your code here", height=300)

    language = st.selectbox(
        "Select Language",
        ["Python", "C++", "Java", "JavaScript", "Other"]
    )

    analyze = st.button("🚀 Analyze Code")

with col2:
    st.subheader("📊 Results")

    if analyze:

        if not code_input.strip():
            st.error("Please enter code first.")
        else:
            with st.spinner("Analyzing your code..."):

                prompt = f"""
You are an expert {language} developer.

Analyze the following code:

{code_input}

Tasks:
1. Identify all bugs
2. Explain each bug simply
3. Provide corrected code
4. Suggest improvements
5. Mention time complexity (if possible)

Format:
- Bugs
- Explanation
- Fixed Code
- Improvements
"""

                try:
                    # -------- PRIMARY MODEL --------
                    response = client.chat.completions.create(
                        model="llama-3.1-70b-versatile",
                        messages=[{"role": "user", "content": prompt}]
                    )

                except:
                    # -------- BACKUP MODEL --------
                    response = client.chat.completions.create(
                        model="llama-3.1-8b-instant",
                        messages=[{"role": "user", "content": prompt}]
                    )

                result = response.choices[0].message.content

                # ------------------ OUTPUT TABS ------------------
                tab1, tab2 = st.tabs(["📌 Full Analysis", "🧾 Code View"])

                with tab1:
                    st.write(result)

                with tab2:
                    st.code(result)

# ------------------ DOWNLOAD SECTION ------------------
st.markdown("---")
st.subheader("⬇ Download Fixed Code")

fixed_code = st.text_area("Paste fixed code here")

if st.button("Download"):
    if fixed_code:
        st.download_button(
            label="Download File",
            data=fixed_code,
            file_name="fixed_code.txt",
            mime="text/plain"
        )
    else:
        st.warning("No code to download.")

# ------------------ FOOTER ------------------
st.markdown("---")
st.markdown("Made for BSCS Assignment | AI Bug Analyzer Project")