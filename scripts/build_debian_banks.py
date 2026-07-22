import os, sys, re, json

sys.stdout.reconfigure(encoding='utf-8')
folder = r'C:\Users\nikk\Downloads\yt-dlp-web\sources\debian course'
files = sorted([f for f in os.listdir(folder) if f.endswith('.vtt')])

all_debian_questions = []

def clean_opt_text(t):
    # Strip commentary after the core option sentence
    t = re.split(r'(?:API keys|Sending an|This option|This requires|This needs|This introduces|This changes|This is|Using|It also|However|Instead|Custom|Lambda|CloudWatch|Therefore)', t)[0].strip()
    t = re.sub(r'\bCognto\b', 'Cognito', t)
    t = re.sub(r'\bDynamo DB\b', 'DynamoDB', t)
    t = re.sub(r'\bCloudatch\b', 'CloudWatch', t)
    t = re.sub(r'\bAWSWAF\b', 'AWS WAF', t)
    t = re.sub(r'\s*\?\s*$', '', t).strip()
    return t

def clean_stem(s):
    s = re.sub(r'\bCognto\b', 'Cognito', s)
    s = re.sub(r'\bDynamo DB\b', 'DynamoDB', s)
    s = re.sub(r'\bCloudatch\b', 'CloudWatch', s)
    s = re.sub(r'\bAWSWAF\b', 'AWS WAF', s)
    return s.strip()

for f in files:
    with open(os.path.join(folder, f), 'r', encoding='utf-8') as fp:
        raw_lines = fp.readlines()
        
    clean_lines = []
    for line in raw_lines:
        if '-->' in line or line.startswith('WEBVTT') or line.startswith('Kind:') or line.startswith('Language:'):
            continue
        c = re.sub(r'<[^>]+>', '', line).strip()
        if c and (not clean_lines or clean_lines[-1] != c):
            clean_lines.append(c)
            
    text = ' '.join(clean_lines)

    text = re.sub(r'Hello\.\s+Today\s+we\'ll\s+be\s+going\s+through[^\.]*\.', '', text, flags=re.IGNORECASE)
    text = re.sub(r'Let\'s\s+begin\.', '', text, flags=re.IGNORECASE)
    
    blocks = re.split(r'Therefore,\s+the\s+correct\s+answer\s+is\s+([A-E])\.', text, flags=re.IGNORECASE)
    
    for idx in range(0, len(blocks)-1, 2):
        q_block = blocks[idx].strip()
        corr_letter = blocks[idx+1].strip().upper()
        
        if not q_block: continue
        
        ca_pos = re.search(r'The\s+correct\s+answer\s+is\s+[A-E]\.', q_block, re.IGNORECASE)
        if ca_pos:
            stem = q_block[:ca_pos.start()].strip()
            rest = q_block[ca_pos.start():].strip()
        else:
            q_pos = q_block.find('?')
            if q_pos != -1:
                stem = q_block[:q_pos+1].strip()
                rest = q_block[q_pos+1:].strip()
            else:
                stem = q_block
                rest = ""
                
        stem = re.sub(r'^Question\s+\d+[\.\:]\s*', '', stem, flags=re.IGNORECASE).strip()
        stem = clean_stem(stem)
        
        correct_opt_text = ""
        co_match = re.search(r'The\s+correct\s+answer\s+is\s+[A-E]\.\s*(.*?)(?:Why\s+the\s+other|A\.|B\.|C\.|D\.|E\.|\Z)', rest, re.IGNORECASE)
        if co_match:
            correct_opt_text = clean_opt_text(co_match.group(1).strip())
            
        incorrect_opts = {}
        inc_matches = list(re.finditer(r'\b([A-E])\.\s+', rest))
        for k in range(len(inc_matches)):
            let = inc_matches[k].group(1).upper()
            st = inc_matches[k].end()
            en = inc_matches[k+1].start() if k+1 < len(inc_matches) else len(rest)
            o_text = clean_opt_text(rest[st:en].strip())
            incorrect_opts[let] = o_text
            
        all_letters = ['A', 'B', 'C', 'D']
        options_list = []
        for l in all_letters:
            if l == corr_letter:
                txt = correct_opt_text if correct_opt_text else "Option " + l
                is_c = True
            else:
                txt = incorrect_opts.get(l, "Option " + l)
                is_c = False
            options_list.append({
                'letter': l,
                'text': txt,
                'isCorrect': is_c
            })
            
        all_debian_questions.append({
            'question': stem,
            'options': options_list,
            'correctLetters': [corr_letter],
            'explanation': rest
        })

print(f"Extracted {len(all_debian_questions)} clean Debian questions")

banks_dir = r'c:\Users\nikk\Projects\Strata\banks'
os.makedirs(banks_dir, exist_ok=True)

chunk_size = 65
bank_count = 8 # Continuing after CertPro 8 banks

for i in range(0, len(all_debian_questions), chunk_size):
    chunk = all_debian_questions[i:i+chunk_size]
    bank_count += 1
    bank_title = f"SAA-C03 Debian Course Bank {bank_count - 8} (Q{i+1}-Q{i+len(chunk)})"
    bank_filename = f"saa_c03_debian_bank_{bank_count - 8}.md"
    file_path = os.path.join(banks_dir, bank_filename)
    
    md_lines = [f"# {bank_title}\n"]
    
    for idx, q in enumerate(chunk, 1):
        md_lines.append(f"**{idx}. {q['question']}**")
        for opt in q['options']:
            mark = " ✅" if opt['isCorrect'] else ""
            md_lines.append(f"- {opt['letter']}. {opt['text']}{mark}")
        md_lines.append("\n---\n")
        
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(md_lines))
        
    print(f"Created bank: {bank_filename} with {len(chunk)} questions")

print("Debian course banks generated!")
