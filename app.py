import streamlit as st
from utils.pcr_simulation import run_pcr

st.set_page_config(page_title="PCR Virtual Lab", layout="centered")

st.title(" PCR Virtual Lab Simulator")

st.markdown("Simulate DNA amplification using PCR cycles!")

# User inputs
dna = st.text_area("Enter DNA sequence", "ATGCGTACGTAGCTAGCTAG")
primer = st.text_input("Enter Primer Sequence", "ATG")
cycles = st.slider("Number of PCR Cycles", 1, 10, 3)

if st.button("Run PCR Simulation"):
    amplified, results = run_pcr(dna, primer, cycles)
    
    st.subheader(" Results")
    
    for r in results:
        st.write(f"Cycle {r['cycle']}: DNA Length = {r['dna_length']}")
    
    st.subheader(" Final Amplified DNA")
    st.code(amplified)