import os, re, json

base_dir = r'C:\Users\nikk\Downloads\yt-dlp-web\sources\CertPro Deep Dive'

def get_part_num(foldername):
    m = re.search(r'Part\s+(\d+)', foldername, re.IGNORECASE)
    return int(m.group(1)) if m else 999

folders = sorted(os.listdir(base_dir), key=get_part_num)

parsed_list = []
q_counter = 1

def clean_transcript_typos(t):
    # Common Speech-to-Text misheard patterns:
    # "Choose to" -> "Choose two. A."
    t = re.sub(r'Choose\s+to\s+([A-Z])', r'Choose two. A. \1', t, flags=re.IGNORECASE)
    t = re.sub(r'Choose\s+to\s+', r'Choose two. ', t, flags=re.IGNORECASE)

    # "Dtore" -> "D. Store"
    t = re.sub(r'\bDtore\b', 'D. Store', t)
    t = re.sub(r'\bCtore\b', 'C. Store', t)
    t = re.sub(r'\bBtore\b', 'B. Store', t)
    t = re.sub(r'\bAtore\b', 'A. Store', t)
    t = re.sub(r'\bEtore\b', 'E. Store', t)

    # "A set up" -> "A. Set up"
    t = re.sub(r'\b([A-E])\s+([A-Z][a-z]+)', r'\1. \2', t)

    # "Option A is" -> "A."
    t = re.sub(r'\bOption\s+([A-E])\s+is\b', r'\1.', t, flags=re.IGNORECASE)
    
    return t

for folder in folders:
    folder_path = os.path.join(base_dir, folder)
    if not os.path.isdir(folder_path): continue
    txt_files = [x for x in os.listdir(folder_path) if x.endswith('.txt')]
    if not txt_files: continue
    txt_path = os.path.join(folder_path, txt_files[0])
    
    with open(txt_path, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    text = ' '.join(lines)
    text = clean_transcript_typos(text)
    
    matches = list(re.finditer(r'Question\s+([\w\d]+)[\.\:]', text, re.IGNORECASE))
    
    for i in range(len(matches)):
        start = matches[i].start()
        end = matches[i+1].start() if i+1 < len(matches) else len(text)
        block = text[start:end]
        raw_num = matches[i].group(1)
        
        # Look for explanation start
        exp_match = re.search(r'\b(Okay,\s+this\s+question|This\s+question\s+is\s+about|Let\'s\s+look\s+at\s+our\s+options|With\s+that\s+in\s+mind|First,\s+let\'s\s+address|Option\s+A\s+is\s+incorrect)\b', block, re.IGNORECASE)
        
        if exp_match:
            body = block[:exp_match.start()].strip()
            exp = block[exp_match.start():].strip()
        else:
            body = block
            exp = ""
            
        # Parse claimed answer from conclusion in exp or block
        ans_m = re.search(r'(?:therefore|correct\s+solution|correct\s+combination|correct\s+architecture|correct\s+option|correct\s+answer)[^\.]*is\s+([A-E\s\,and]+)[\.\,]', block, re.IGNORECASE)
        claimed_str = ans_m.group(1).strip() if ans_m else ""
        claimed_letters = sorted(list(set(re.findall(r'\b([A-E])\b', claimed_str))))
        
        # Parse options
        # Look for pattern A. ... B. ... C. ... D. ... (E. ...)
        opt_finds = list(re.finditer(r'\b([A-E])\.\s+', body))
        
        options = []
        if opt_finds:
            q_text = body[:opt_finds[0].start()].strip()
            
            # Check if Option A was missing letter before opt_finds[0]
            if opt_finds[0].group(1) == 'B' and '?' in q_text:
                q_pos = q_text.rfind('?')
                opt_a = q_text[q_pos+1:].strip()
                q_text = q_text[:q_pos+1].strip()
                options.append({'letter': 'A', 'text': opt_a})
                
            for k in range(len(opt_finds)):
                let = opt_finds[k].group(1)
                o_st = opt_finds[k].end()
                o_en = opt_finds[k+1].start() if k+1 < len(opt_finds) else len(body)
                o_tx = body[o_st:o_en].strip()
                # Ensure we don't repeat letters
                if not any(o['letter'] == let for o in options):
                    options.append({'letter': let, 'text': o_tx})
        else:
            q_text = body
            
        q_text = re.sub(r'^Question\s+[\w\d]+[\.\:]\s*', '', q_text, flags=re.IGNORECASE).strip()
        
        parsed_list.append({
            'index': q_counter,
            'raw_num': raw_num,
            'part': get_part_num(folder),
            'question': q_text,
            'options': options,
            'claimed_letters': claimed_letters,
            'explanation': exp,
            'raw_block': block
        })
        q_counter += 1

print(f"Parsed total: {len(parsed_list)}")
with open(r'c:\Users\nikk\Projects\Strata\parsed_v3.json', 'w', encoding='utf-8') as f:
    json.dump(parsed_list, f, indent=2)
