run the code - backend related:

# You should in the folder: 

# (venvage2e) 
# govin@LAPTOP-VPDM32N4 MINGW64 /c/Euron/2-GenAI_NLP_Agentic/7th_june2025/ai-medical-dignostics-gk/ai_medical_dignostics_gk/langserve_backend

uvicorn main:app --host 127.0.0.1 --port 8001

and 

next steps: when open in the browser, add the endpoints as below

LANGERVE: Playground for chain "/diagnose/" is live at:
LANGSERVE:  │
LANGSERVE:  └──> /diagnose/playground/
LANGSERVE:
LANGSERVE: See all available routes at /docs/
-------------


# iF YOU WOULD LIKE TO RUN WITH OUT STREAMLIT APP, USE THE ABOVE COMMAND AT THE VSCODE COMMAND LINE AND  THEN EXECUTE THE STREAMLIT AS SHOWN BELOW

 NOTE : ENSURE THE BACKEND SERVER IS UP AND RUNNING, OTHERWISE, NO EXPECTED RESULT
# OPEN THE OTHER VSCODE TERMINAL, ON ONE TERMILA - BACKEND SERVER RUNNING AND OTHER TERMINAL, STREAMLIT APP
# With Front End appearance:streamlit:
$streamlit run app.py
<!-- $ dir
__pycache__  disgonostics_graph.py  main.py  requirements.txt  tools  utils
(venvage2e) 
govin@LAPTOP-VPDM32N4 MINGW64 /c/Euron/2-GenAI_NLP_Agentic/7th_june2025/ai-medical-dignostics-gk/ai_medical_dignostics_gk/langserve_backend
$ uvicorn main:app --host 127.0.0.1 --port 8001 -->
# ----------------

#