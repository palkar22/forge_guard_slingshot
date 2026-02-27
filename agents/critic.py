from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def review_code(file_path, code_content):
    kb = {
        "Insecure Logic": "eval(input())",
        "Hardcoded Secret": "api_key = 'secret_value'",
        "Resource Leak": "f = open('file.txt', 'r')",
        "Legacy Loop": "for i in range(len(list)):"
    }
    
    findings = []
    lines = code_content.split('\n')
    kb_embeddings = model.encode(list(kb.values()), convert_to_tensor=True)

    for i, line in enumerate(lines):
        if len(line.strip()) < 5: continue
        line_emb = model.encode(line, convert_to_tensor=True)
        scores = util.cos_sim(line_emb, kb_embeddings)
        
        for idx, score in enumerate(scores[0]):
            if score > 0.7:
                findings.append(f"- LINE {i+1}: {list(kb.keys())[idx]} (Confidence: {score:.2f})")

    # MODE 'a' here because we call it in a loop for every file
    with open("CODE_REVIEW.md", "a", encoding="utf-8") as f:
        f.write(f"## 🧐 Review for {file_path}\n")
        f.write("\n".join(findings) if findings else "✅ Clean code detected.\n")
        f.write("\n\n")