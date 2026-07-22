import os, re, json

base_dir = r'C:\Users\nikk\Downloads\yt-dlp-web\sources\CertPro Deep Dive'

def get_part_num(foldername):
    m = re.search(r'Part\s+(\d+)', foldername, re.IGNORECASE)
    return int(m.group(1)) if m else 999

folders = sorted(os.listdir(base_dir), key=get_part_num)

all_parsed = []
global_q_index = 1

for folder in folders:
    folder_path = os.path.join(base_dir, folder)
    if not os.path.isdir(folder_path): continue
    txt_files = [x for x in os.listdir(folder_path) if x.endswith('.txt')]
    if not txt_files: continue
    txt_path = os.path.join(folder_path, txt_files[0])
    
    with open(txt_path, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    text = ' '.join(lines)
    
    # Matches Question <num>. or Question <word>.
    matches = list(re.finditer(r'Question\s+([\w\d]+)[\.\:]', text, re.IGNORECASE))
    
    for i in range(len(matches)):
        start = matches[i].start()
        end = matches[i+1].start() if i+1 < len(matches) else len(text)
        block = text[start:end]
        
        raw_num = matches[i].group(1)
        
        # Find where explanation begins (usually "Okay, this question...", "Let's look at", "Option A is incorrect", "With that in mind")
        exp_split = re.search(r'\b(Okay,\s+this\s+question|This\s+question\s+is\s+about|Let\'s\s+look\s+at\s+our\s+options|With\s+that\s+in\s+mind|First,\s+let\'s\s+address|Option\s+A\s+is\s+incorrect)\b', block, re.IGNORECASE)
        
        if exp_split:
            q_and_opts_part = block[:exp_split.start()].strip()
            exp_part = block[exp_split.start():].strip()
        else:
            q_and_opts_part = block
            exp_part = ""
            
        # Parse claimed answer from conclusion
        ans_match = re.search(r'therefore[^\.]*(?:correct|recommended)[^\.]*is\s+([A-E\s\,and]+)[\.\,]', exp_part, re.IGNORECASE)
        if not ans_match:
            ans_match = re.search(r'(?:correct|recommended)\s+(?:solution|architecture|combination|option|answer)[^\.]*is\s+([A-E\s\,and]+)[\.\,]', exp_part, re.IGNORECASE)
            
        claimed_ans_str = ans_match.group(1).strip() if ans_match else ""
        
        # Clean up letters from claimed answer
        claimed_letters = sorted(list(set(re.findall(r'\b([A-E])\b', claimed_ans_str))))
        
        # Parse options A, B, C, D, E from q_and_opts_part
        # Check if option A starts with "A. " or if it starts right after question mark
        opts = []
        opt_matches = list(re.finditer(r'\b([A-E])\.\s+', q_and_opts_part))
        
        if opt_matches:
            q_text = q_and_opts_part[:opt_matches[0].start()].strip()
            # If Option A was missing letter A. but Option B has B., Option A is between end of question mark and B.
            if opt_matches[0].group(1) == 'B' and '?' in q_text:
                q_split = q_text.rfind('?')
                opt_a_text = q_text[q_split+1:].strip()
                q_text = q_text[:q_split+1].strip()
                opts.append({'letter': 'A', 'text': opt_a_text})
                
            for k in range(len(opt_matches)):
                letter = opt_matches[k].group(1)
                o_start = opt_matches[k].end()
                o_end = opt_matches[k+1].start() if k+1 < len(opt_matches) else len(q_and_opts_part)
                o_text = q_and_opts_part[o_start:o_end].strip()
                opts.append({'letter': letter, 'text': o_text})
        else:
            q_text = q_and_opts_part
            
        q_text = re.sub(r'^Question\s+[\w\d]+[\.\:]\s*', '', q_text, flags=re.IGNORECASE).strip()
        
        all_parsed.append({
            'index': global_q_index,
            'raw_num': raw_num,
            'part': get_part_num(folder),
            'question': q_text,
            'options': opts,
            'claimed_letters': claimed_letters,
            'explanation': exp_part,
            'raw_block': block
        })
        global_q_index += 1

print(f"Total parsed: {len(all_parsed)}")

with open(r'c:\Users\nikk\Projects\Strata\parsed_v2.json', 'w', encoding='utf-8') as f:
    json.dump(all_parsed, f, indent=2)
