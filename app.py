import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd
import io
import zipfile
from dna_analysis import analyze_dna

st.set_page_config(
    page_title="DNA Analyzer \U0001F380",
    page_icon="\U0001F9EC",
    layout="wide")

st.markdown("""
<style>

.stApp  {
    background-color: #FFF5F8;
    color: #65465A;
}
h1 {
    color: #C76B91 !important;
    text-align: center;
    font-family: Georgia, serif;
}
h2, h3 {
    color: #B45F83 !important;
}
p, label {
    color: #76566A;
}
.stTextArea textarea {
   background-color: #FFFFFF;
   border: 2px solid #E8B5CB;
   border-radius: 15px;
   color: #65465A;
}
.stButton button {
   background-color: #E8A0BF;
   color: white;
   border-radius: 20px;
   border: none;
   padding: 10px 25px;
}
.stButton button:hover {
   background-color: #C76B91;
   color: white;
}
</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 3, 1])
with col1:
    st.image("images/our little scientist.png",width=100)
with col2:
    st.markdown("<h1>DNA GC Content & CpG Island Analyzer</h1>",unsafe_allow_html=True)
    st.markdown("""<p
    style="text-align:center;">A little science, a little sparkle, a whole lot of DNA.</p>""",unsafe_allow_html=True)
with col3:
    st.image("images/laboratory decoration.png",width=140)
    
st.subheader("Enter Your DNA Sequence")

DNA = st.text_area("Paste your DNA sequence below:",
                   height=200,
                   placeholder="Example:ATGCGTACGATCG...")
if "submitted_DNA" not in st.session_state:
    st.session_state["submitted_DNA"]=""
submit = st.button("Analyse DNA Sequence")
if submit or st.session_state["submitted_DNA"]:
    if DNA.strip() == "":
        st.warning("Please enter a DNA sequence first.")
    else:
        DNA = DNA.upper().replace(" ","").replace("\n", "")
        st.session_state["submitted_DNA"] = DNA
        if all(base in "ATGC" for base in DNA):
            st.success("DNA sequence submitted sucessfully!")
            
            st.subheader("Customimize Graph Colours")
            st.write("Choose colours for each nucleotide:")
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                color_A = st.color_picker("Adenine","#E8A0BF")
            
            with col2:
                color_T = st.color_picker("Thymine","#A7C7E7")
                
            with col3:
                color_G = st.color_picker("Guanine","#B7D7B0")
                
            with col4:
                color_C = st.color_picker("Cytosine","#D8B4E2")
                
            st.write("Choose colours for AT and GC content:")
            col5, col6 = st.columns(2)
            with col5:
                color_AT = st.color_picker("AT Content","#F4A6A6")
            with col6:
                color_GC = st.color_picker("GC Content","#A6C8E8")
            
            st.write("Customize GC Content and CpG Graph:")
            col7, col8, col9 = st.columns(3)
            with col7:
                gc_line_color = st.color_picker("GC Content Line","#4472C4")
            with col8:
                cpg_line_color = st.color_picker("CpG Count Line","#E06666")    
            with col9:
                reference_color = st.color_picker("50% Reference Line","#808080")
                
            results = analyze_dna(DNA, [color_A, color_T, color_G, color_C],[color_AT, color_GC],[gc_line_color, cpg_line_color,reference_color])
            
            zip_buffer = io.BytesIO()
            
            with zipfile.ZipFile(zip_buffer,"w") as zip_file:
                 report_data = {
                     "Parameter": [
                         "Total DNA length",
                         "A Count",
                         "T Count",
                         "G Count",
                         "C Count",
                         "A Percentage",
                         "T Percentage",
                         "G Percentage",
                         "C Percentage",
                         "AT Content",
                         "GC Content",
                         ],
                     "Value":[
                         results["Total_length"],
                         results["count_A"],
                         results["count_T"],
                         results["count_G"],
                         results["count_C"],
                         results["A_PERCENTAGE"],
                         results["T_PERCENTAGE"],
                         results["G_PERCENTAGE"],
                         results["C_PERCENTAGE"],
                         results["AT_PERCENTAGE"],
                         results["AT_PERCENTAGE"],
                         ]
                     }
                
                 df = pd.DataFrame(report_data)
                 zip_file.writestr("DNA_Analysis_Data.csv", df.to_csv(index=False))
                
                 graph1_buffer = io.BytesIO()
                
                 results["fig1"].savefig(graph1_buffer, format="png",bbox_inches="tight")
            
                 zip_file.writestr("Nucleotide_composition.png", graph1_buffer.getvalue())
            
                 graph2_buffer = io.BytesIO()
                
                 results["fig2"].savefig(graph2_buffer, format="png",bbox_inches="tight")
            
                 zip_file.writestr("AT_GC_Composition.png", graph2_buffer.getvalue())
            
                 graph3_buffer = io.BytesIO()
                
                 results["fig3"].savefig(graph3_buffer, format="png",bbox_inches="tight")
            
                 zip_file.writestr("GC_CpG_Analysis.png", graph3_buffer.getvalue())
            
                 zip_file.writestr("Original_DNA_Sequence.txt",DNA)
            
                 zip_file.writestr("CpG_Island_Regions.txt",str(results["merged_regions"]))
            
            st.download_button(
                    label="Download Complete DNA Analysis Report",
                    data=zip_buffer.getvalue(),
                    file_name="DNA_Analysis_Report.zip",
                    mime="application/zip"
                    )
            zip_buffer.seek(0)
            st.subheader("DNA Sequence Analysis")
            st.metric("Total DNA length",results["Total_length"], "bp")
            col1, col2, col3, col4 = st.columns(4)
            
            col1.metric("Adenine (A)",results["count_A"])
            col2.metric("Thymine (T)",results["count_T"])
            col3.metric("Guanine (G)",results["count_G"])
            col4.metric("Cytosine (C)",results["count_C"])
            
            st.subheader("Nucleotide Composition (%)")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Adenine (A)",f'{results["A_PERCENTAGE"]:.2f}%')
            col2.metric("Thymine (T)",f'{results["T_PERCENTAGE"]:.2f}%')
            col3.metric("Guanine (G)",f'{results["G_PERCENTAGE"]:.2f}%')
            col4.metric("Cytosine (C)",f'{results["C_PERCENTAGE"]:.2f}%')
            
            st.subheader("AT and GC Composition (%)")
            col1, col2 = st.columns(2)
            col1.metric("AT Content",f'{results["AT_PERCENTAGE"]:.2f}%')
            col2.metric("GC Content",f'{results["GC_PERCENTAGE"]:.2f}%')
            
            st.subheader("CpG Analysis")
            st.metric("Total CpG Count",results["CpG_counts"])
            
            st.subheader("Potential CpG Island Regions")
            if results["merged_regions"]:
                st.write("Potential CpG island regions:",results["merged_regions"])
            else:
                st.info("No potential CpG island regions detected in this sequence.")
            
            st.subheader("Visual Analysis")
            graph1, graph2 = st.columns(2)
            with graph1:
                st.pyplot(results["fig1"],use_container_width=True)
            with graph2:
                st.pyplot(results["fig2"],use_container_width=True)
            
            
            st.subheader("GC Content and CpG Count")
            st.pyplot(results["fig3"],use_container_width=True)
        else:
            st.error("Invalid DNA sequence! Please use only A, T, G, and C.")