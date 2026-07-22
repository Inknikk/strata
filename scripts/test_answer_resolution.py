import json, re

with open(r'c:\Users\nikk\Projects\Strata\parsed_v4.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

def resolve_claimed_answer(q):
    opts = q.get('options', [])
    exp = q.get('explanation', '')
    block = q.get('raw_block', '')
    
    # 1. Existing claimed_letters if present
    if q.get('claimed_letters'):
        return q['claimed_letters']
        
    # 2. Check for "is a ", "is b ", "is c ", "is d " at end of block
    m = re.search(r'is\s+([a-eA-E])\s+([A-Z\w]+)', block[-350:])
    if m:
        let = m.group(1).upper()
        return [let]
        
    # 3. Check for "option [a-e]" in conclusion
    m = re.search(r'option\s+([a-eA-E])', block[-350:], re.IGNORECASE)
    if m:
        return [m.group(1).upper()]
        
    # 4. Check if any option text matches the concluding sentence
    tail = block[-350:].lower()
    for o in opts:
        txt = o['text'].strip().lower()
        if len(txt) > 10 and txt[:30] in tail:
            return [o['letter']]
            
    return []

resolved_count = 0
unresolved = []

for q in data:
    lets = resolve_claimed_answer(q)
    q['final_answer'] = lets
    if lets:
        resolved_count += 1
    else:
        unresolved.append(q)

print(f"Total: {len(data)}, Resolved answers: {resolved_count}, Unresolved: {len(unresolved)}")
