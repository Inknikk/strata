import json, re

with open(r'c:\Users\nikk\Projects\Strata\parsed_v3.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

def find_claimed_answer(raw_block, exp):
    text = (exp if exp else raw_block)
    
    # 1. "Therefore, the correct ... is A" or "Therefore, option D is correct"
    m = re.search(r'therefore[^\.]*?(?:correct|recommended)[^\.]*?(?:is|are)\s+([A-E\s\,and\&]+)[\.\,]', text, re.IGNORECASE)
    if m:
        lets = sorted(list(set(re.findall(r'\b([A-E])\b', m.group(1)))))
        if lets: return lets

    m = re.search(r'therefore[^\.]*?option[s]?\s+([A-E\s\,and\&]+)\s+(?:is|are)\s+correct', text, re.IGNORECASE)
    if m:
        lets = sorted(list(set(re.findall(r'\b([A-E])\b', m.group(1)))))
        if lets: return lets

    # 2. "Option X is the correct" or "Option X is correct"
    m = re.search(r'option[s]?\s+([A-E\s\,and\&]+)\s+is\s+the\s+correct', text, re.IGNORECASE)
    if m:
        lets = sorted(list(set(re.findall(r'\b([A-E])\b', m.group(1)))))
        if lets: return lets

    m = re.search(r'option[s]?\s+([A-E\s\,and\&]+)\s+(?:is|are)\s+correct', text, re.IGNORECASE)
    if m:
        lets = sorted(list(set(re.findall(r'\b([A-E])\b', m.group(1)))))
        if lets: return lets

    # 3. "brings us to option X, which is the correct"
    m = re.search(r'brings\s+us\s+to\s+option[s]?\s+([A-E\s\,and\&]+)[^\.]*?correct', text, re.IGNORECASE)
    if m:
        lets = sorted(list(set(re.findall(r'\b([A-E])\b', m.group(1)))))
        if lets: return lets

    # 4. "correct solution is X" / "correct architecture is X" / "correct choice is X"
    m = re.search(r'correct\s+(?:solution|architecture|combination|option|choice|answer)[^\.]*?(?:is|are)\s+([A-E\s\,and\&]+)[\.\,]', text, re.IGNORECASE)
    if m:
        lets = sorted(list(set(re.findall(r'\b([A-E])\b', m.group(1)))))
        if lets: return lets

    # 5. Fallback scan on full raw block for any mention of "correct solution is X"
    m = re.search(r'correct\s+(?:solution|architecture|combination|option|choice|answer)[^\.]*?(?:is|are)\s+([A-E\s\,and\&]+)[\.\,]', raw_block, re.IGNORECASE)
    if m:
        lets = sorted(list(set(re.findall(r'\b([A-E])\b', m.group(1)))))
        if lets: return lets

    return []

missing = 0
for item in data:
    lets = find_claimed_answer(item['raw_block'], item['explanation'])
    item['claimed_letters'] = lets
    if not lets:
        missing += 1

print(f"Total: {len(data)}, Missing claimed letters: {missing}")

with open(r'c:\Users\nikk\Projects\Strata\parsed_v4.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2)
