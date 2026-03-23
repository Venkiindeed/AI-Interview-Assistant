from langchain_groq import ChatGroq
def get_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.5,
        api_key="API Key" #API of grok
    )
        
