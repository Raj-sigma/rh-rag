import faiss
import pickle
from sentence_transformers import SentenceTransformer
from transformers import pipeline
from src.llm import LLM
from prompts.rewriter import factextract_prompt, rewriter_prompt

def recheck_feedback_loop(section,file,tau=0.95,model='mistralai/Mistral-7B-Instruct-v0.1',encoder="all-MiniLM-L6-v2"):
    llm = LLM(model=model)
    facts = llm.run(factextract_prompt+"\n Section: "+section)
    llm.end()
    index = faiss.read_index("db/"+file+"/index.bin")
    f = open('db/'+file+'/chunks.pkl','rb')
    chunks = pickle.load(f)
    model = SentenceTransformer(encoder)
    facts = facts.split('\n')
    embq = model.encode(facts)
    D,I = index.search(embq,2)
    classifier = pipeline(
                "text-classification",
                model="MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli",
                device_map="auto"
            )
    Ct = D.shape[0]
    Cs = D.shape[0]
    cont_fact = []
    cont_evid = []
    for i in range(D.shape[0]):
        contradict = 0
        for j in range(D.shape[1]):
            ch = chunks[I[i][j]]
            result = classifier({
                "text": facts[i],
                "text_pair": ch 
            })
            if result['label'] == 'contradiction':
                contradict += 1
        if contradict >= 2:
            Cs -= 1
            cont_fact.append(facts[i])
            cont_evid.append(chunks[I[i]][0]+'\n'+chunks[I[i]][1])
    t = Cs/Ct
    del classifier
    if t < tau:
        llm = LLM(model=model)
        section = llm.run(rewriter_prompt+"\n Origional Section: "+section+"\n Unsupported Claims: "+"\n".join(cont_fact)+"\n Retrival evidence: "+'\n'.join(cont_evid))
        llm.end()
        recheck_feedback_loop(section,file,tau=tau)
    return section