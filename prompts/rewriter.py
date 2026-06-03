factextract_prompt = """Extract only factual claims that require verification.

Rules:
- Keep objective facts, numbers, claims, relationships, events, definitions
- Remove opinions, transitions, explanations, examples, filler
- One fact per line
- Short and atomic statements
- Output ONLY facts
"""

rewriter_prompt = """You are a factual revision system.
Task:
Revise the section so that unsupported statements are corrected, replaced, or removed using the provided evidence.
Rules:
* Modify ONLY statements related to unsupported claims
* Preserve original wording, structure, flow, and style whenever possible
* Use retrieved evidence to support revisions
* Do not introduce unsupported information
* If evidence is insufficient, remove or weaken unsupported claims rather than inventing facts
* Avoid unnecessary rewriting
* Maintain coherence after edits
Output Requirements:
* Return the complete revised section
* Do not explain changes
* Do not output reasoning
* Output ONLY the revised section
"""