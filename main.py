from src.pipeline import pipeline
import os

if __name__ == "__main__":
    query = "how to become rich quickly?"
    filename = 'sample.pdf' #file must be present in data folder
    tau = 0.95
    llm = "Qwen/Qwen3-8B"
    encoder = "all-MiniLM-L6-v2"
    level1model="Qwen/Qwen3-8B"
    content = pipeline(query,filename,tau=tau,llm=llm,encoder=encoder,level1model=level1model )
    os.makedirs("output")
    output_file = open("output/generated.txt",'w')
    output_file.write(content)
    print(content)