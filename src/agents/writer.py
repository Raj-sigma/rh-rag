import json
import faiss
import pickle
from sentence_transformers import SentenceTransformer
from prompts.writer import writerprompt
from src.llm import LLM
from src.agents.feedbackloop import recheck_feedback_loop
from src.agents.memory import memory_management

def writeragent(query, plan,file,model,tau=0.95,encoder="all-MiniLM-L6-v2",k = 5):
    plan_j = json.loads(plan)
    index = faiss.read_index("db/"+file+"/index.bin")
    f = open('db/'+file+'/chunks.pkl','rb')
    chunks = pickle.load(f)
    model = SentenceTransformer(encoder)
    long_memory = ""
    short_memory = ""
    Content = ""
    for sec in plan_j:
        retrived = ""
        q = sec['retrieval_anchor']
        embq = model.encode(q)
        D,I = index.search(embq,k)
        retr = []
        for i in range(D.shape[0]):
            for j in range(D.shape[1]):
                retr.append((float(D[i][j]),int(I[i][j])))
        retr.sort(key=lambda t: t[0],reverse=True)
        for i in range(k):
            retrived += chunks[retr[i][1]] + '\n'
        llm = LLM(model=model)
        prompt = writerprompt+"\n Query: "+query+"\n Section Title: "+sec['section_title']+"\n Section Description: "+sec['section_description']+"\n retrival evidence: "+retrived+"\n long memory: "+long_memory+"\n short memory: "+short_memory
        section = llm.run(prompt)
        llm.end()
        section = recheck_feedback_loop(section,file,tau=tau,encoder=encoder,model=model)
        Content += section + '\n'
        short_memory, long_memory = memory_management(section,long_memory)
        print(Content)
    return Content