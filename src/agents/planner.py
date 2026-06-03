from src.llm import LLM
from prompts.planner import plannerprompt

def planneragent(query,file,model):
    llm = LLM(model=model)
    f = open("db/"+file+'/level1chunk','r')
    level1chunk = f.read()
    prompt = plannerprompt + "\n query: " + query + "\n Document Summary: " + level1chunk
    text = llm.run(prompt)
    llm.end()
    return text