import textwrap
import google.generativeai as genai
#import openai

from dotenv import load_dotenv
load_dotenv() 
#openai.api_key=os.getenv("OPENAI_API_KEY")


def get_llm_summary(repo_metadata, file_info, model="gemini-2.5-flash"):
    prompt = textwrap.dedent(f"""
        You are an expert software engineer.    
        Summarize this repository:
        Repo Metadata:
        {repo_metadata}
        Largest Files:
        {[f['path'] for f in file_info[:5]]}

        Then do the following:
        1) Briefly summarize what the code in this repo does.
        2) Provide a basic architecture overview and highlight major components.
        3) Describe areas of high code complexity.
        4) Decribe any setup and/or installation instructions.
    """)

    llm = genai.GenerativeModel(model)
    
    response = llm.generate_content(prompt)

    return {
        "model": llm.model_name,
        "summary": f"{response.text}..."
    }
