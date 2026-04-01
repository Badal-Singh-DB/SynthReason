
##  Core Architecture

SynthReason is a backend framework built to handle the generation, verification, and filtering of synthetic reasoning traces for LLM fine-tuning. 
It focuses heavily on separating getting the right answer from using the correct logic—capturing raw, step-by-step cognitive workflows.

### The Pipeline

1. **Trace Generation:** Connects directly into high-parameter frontier models to infer step-by-step logic.
2. **Verification Logic:** Employs sandbox execution and ground-truth validation to catch script errors or logical paradoxes.
3. **Quality Filtering:** Flushes low-quality or circular logic traces, logging rejections into a structured jsonl for auditing.
4. **Ops Dashboard:** A real-time monitoring matrix visualizing observation counts, score ranges, and extraction anomalies.

##  Quickstart

Clone the repo and spin up the dashboard. Make sure your shell environment has the API creds set.

`ash
# install dependencies
pip install -r requirements.txt

# boot up the control panel
streamlit run analysis/quality_dashboard.py
`

##  Directory Layout

`	ext
synth_reason/
 analysis/           # telemetry and dashboard rendering
 filter/             # dataset dedup and quality sampling
 generator/          # prompt calibration and trace inference
 verifier/           # baseline verification checks
 output/             # filtered jsonl dumps
`

##  Notes for Devs

- The quality_dashboard.py relies heavily on injected CSS (glassmorphism, custom @keyframes) to match the terminal theme. Pls don't strip the st.markdown("unsafe_allow_html") blocks unless you want to default back to the raw, standard Streamlit look.
- Double check your .env file for the inference endpoints. If the generator hangs during a trace initialization, it's usually an API rate limit or a missing key.

