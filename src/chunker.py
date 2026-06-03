from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from sentence_transformers import SentenceTransformer 
import faiss
import pickle
import re
from src.llm import LLM

def generatechunks(doc,file,encoder = "all-MiniLM-L6-v2",model="Qwen/Qwen3-8B"):
    loc = "db/" + file
    if not os.path.exists(loc):
        os.makedirs(loc)
    if not os.path.exists(loc+'/level1chunk'):
        level1 = doc
        while len(level1) > 5000:
            ch = ""
            for i in range(0,len(level1),8000):
                chunk = level1[i:min(i+8000,len(level1)-1)]
                prompt = """You are an information extraction system.
                    Goal:
                    Extract the minimum set of statements required to preserve the document's essential information.
                    Rules:
                    - Preserve facts, concepts, relationships, conclusions
                    - Remove examples unless essential
                    - Remove repetition
                    - Remove filler language
                    - Remove narrative structure
                    - Prefer dense information packing
                    - Do not explain
                    - Do not rewrite stylistically
                    - Compress aggressively
                    Output Format:
                    - One key point per line
                    - No numbering
                    - No headers
                    - No introductory text
                    - Maximum 1000 characters total
                    If output exceeds limit:
                    Iteratively remove lower-priority information until under limit.
                    Important Rule:
                    Don't output thinking, just final text
                    Document:
                """
                llm = LLM(model=model)
                ch += llm.run(prompt+chunk) + '\n'
                ch = re.sub(r"<think>.*?</think>","",ch,flags=re.DOTALL)
                llm.end()
                print(ch)
            level1 = ch
        print(level1)
        f1 = open(loc+'/level1chunk','w')
        f1.write(level1)

    if not os.path.exists(loc+"/index.bin"):
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
        level2chunk = text_splitter.split_text(doc)
        model = SentenceTransformer(encoder)
        level2encode = model.encode(level2chunk)
        index = faiss.IndexFlatL2(level2encode.shape[1])
        index.add(level2encode)
        faiss.write_index(index, loc+"/index.bin")
        f2 = open(loc+'/chunks.pkl','wb')
        pickle.dump(level2chunk, f2)
        