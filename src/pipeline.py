from src.ingest import markdowncreate
from src.chunker import generatechunks
from src.agents.planner import planneragent
from src.agents.writer import writeragent

def pipeline(query, filename,tau = 0.95, llm = "mistralai/Mistral-7B-Instruct-v0.1",encoder = "all-MiniLM-L6-v2",level1model="Qwen/Qwen3-8B"):
    text = markdowncreate(filename)
    generatechunks(text,filename,encoder=encoder,model=level1model)
    plan = planneragent(query,filename,llm)
    content = writeragent(query,plan,filename,llm,tau=tau,encoder=encoder)
    return content
