from src.llm import LLM
from prompts.memory import global_memory_prompt,local_memory_prompt

def memory_management(section,longterm):
    llm = LLM()
    shortmemory = llm.run(local_memory_prompt+"last section: "+section)
    llm.end()
    llm = LLM()
    longmemory = llm.run(global_memory_prompt+"last section: "+section+"\n longterm: "+longterm)
    llm.end()
    return (shortmemory,longmemory)