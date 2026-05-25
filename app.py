import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

#loading secure credentials
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.set_page_config(page_title="AI Multi-Agent Swarm", layout="wide")

st.title("🤝 AI Multi-Agent Collaboration Swarm")
st.write("Watch specialized AI agents collaborate, critique, and build production-ready reports together.")

#sidebar part
if api_key:
    st.sidebar.success("🔒 Swarm Engine Online")
else:
    st.sidebar.error("⚠️ API Key Missing from .env")

#INPUT part for adding topic
topic = st.text_input(
    label = "Enter a complex research topic:",
    placeholder="e.g., The Future of Mobile Robotics in 2026"
)

if st.button("Activate Agent Swarm"):
    if not topic:
        st.warning("please provide a topic first")
    else:
        #initializing connection to gemini
        client = genai.Client(api_key=api_key)

        #Phase 1 for researcher ai agent
        st.markdown("### 🕵️‍♂️ Agent 1: Lead Researcher")
        with st.spinner("Researcher is analyzing the topic"):
            researcher_prompt = f"""
            You are an expert analytical, data-driven academic researcher. Your sole job is to break down a topic into core sub-topics and compile a highly detailed, structured fact-sheet.
            Focus heavily on technical details, trends, and specific areas of impact.
            
            TOPIC TO RESEARCH: {topic}
            
            Provide your response as a structured research document containing raw facts, bullet points, and analytical observations.
            """
            researcher_response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=researcher_prompt
            )
            raw_facts = researcher_response.text

            #display what researcher found
            st.info("💡 **Researcher Output Generated!**")
            st.text_area("Raw Fact data", raw_facts, height=250)

            st.divider()

            st.markdown("### ✍️ Agent 2: Senior Editor & Writer")
            with st.spinner("Senior Editor is critiquing the research data, refining layout, and writing the final narrative..."):
                writer_prompt = f"""
                You are a sharp, engaging, premium technical writer and editor. 
                Your task is to take the raw fact-sheet provided below by your Lead Researcher, critique its readability, reorganize it into a compelling narrative, and output a polished, publication-ready article.
            
                Make sure to use beautiful markdown layouts, bold key highlights, and clean typography.
            
                RAW FACT-SHEET FROM RESEARCHER:
                ---
                {raw_facts}
                ---
            
                OUTPUT TARGET: Print only your final, beautiful, publication-ready piece. Do not include introductory chat text.
                """

                writer_response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=writer_prompt
                )
                final_report = writer_response.text

                st.success("✨ **Final Polished Report Generated!**")
                st.markdown(final_report)

                
               

