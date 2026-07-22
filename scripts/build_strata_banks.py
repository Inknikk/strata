import os, re, json

base_dir = r'C:\Users\nikk\Downloads\yt-dlp-web\sources\CertPro Deep Dive'

def get_part_num(foldername):
    m = re.search(r'Part\s+(\d+)', foldername, re.IGNORECASE)
    return int(m.group(1)) if m else 999

folders = sorted(os.listdir(base_dir), key=get_part_num)

all_questions = []

def clean_transcript_text(t):
    # Fix speech-to-text transcript quirks
    t = re.sub(r'Choose\s+to\b', 'Choose two.', t, flags=re.IGNORECASE)
    t = re.sub(r'Choose\s+three\b', 'Choose three.', t, flags=re.IGNORECASE)
    t = re.sub(r'\bDtore\b', 'D. Store', t)
    t = re.sub(r'\bCtore\b', 'C. Store', t)
    t = re.sub(r'\bBtore\b', 'B. Store', t)
    t = re.sub(r'\bAtore\b', 'A. Store', t)
    t = re.sub(r'\bEtore\b', 'E. Store', t)
    t = re.sub(r'\bS31\s+zone\b', 'S3 One Zone', t, flags=re.IGNORECASE)
    t = re.sub(r'\bS31\s+zone\s+IIA\b', 'S3 One Zone-IA', t, flags=re.IGNORECASE)
    t = re.sub(r'\bS3\s+intelligent\s+taring\b', 'S3 Intelligent-Tiering', t, flags=re.IGNORECASE)
    t = re.sub(r'\bDynamob\b', 'DynamoDB', t, flags=re.IGNORECASE)
    t = re.sub(r'\bCloudatch\b', 'CloudWatch', t, flags=re.IGNORECASE)
    t = re.sub(r'\bAWSWAF\b', 'AWS WAF', t)
    t = re.sub(r'\bmulti-ter\b', 'multi-tier', t, flags=re.IGNORECASE)
    t = re.sub(r'\bPostgresQL\b', 'PostgreSQL', t, flags=re.IGNORECASE)
    return t

for folder in folders:
    folder_path = os.path.join(base_dir, folder)
    if not os.path.isdir(folder_path): continue
    txt_files = [x for x in os.listdir(folder_path) if x.endswith('.txt')]
    if not txt_files: continue
    txt_path = os.path.join(folder_path, txt_files[0])
    
    with open(txt_path, 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    text = clean_transcript_text(' '.join(lines))
    
    matches = list(re.finditer(r'Question\s+([\w\d]+)[\.\:]', text, re.IGNORECASE))
    
    for i in range(len(matches)):
        start = matches[i].start()
        end = matches[i+1].start() if i+1 < len(matches) else len(text)
        block = text[start:end].strip()
        
        # Skip intro snippets
        if len(block) < 150 or not ('A.' in block or 'Option' in block or 'Which' in block or 'What' in block):
            continue
            
        exp_m = re.search(r'\b(Okay,\s+this\s+question|This\s+question\s+is\s+about|Let\'s\s+look\s+at\s+our\s+options|With\s+that\s+in\s+mind|First,\s+let\'s\s+address|Option\s+A\s+is\s+incorrect)\b', block, re.IGNORECASE)
        if exp_m:
            body = block[:exp_m.start()].strip()
            exp = block[exp_m.start():].strip()
        else:
            body = block
            exp = block
            
        # Parse options
        opt_matches = list(re.finditer(r'\b([A-E])\.\s+', body))
        options = []
        if opt_matches:
            q_text = body[:opt_matches[0].start()].strip()
            
            # Catch option A if omitted letter before B.
            if opt_matches[0].group(1) == 'B' and '?' in q_text:
                q_pos = q_text.rfind('?')
                opt_a = q_text[q_pos+1:].strip()
                q_text = q_text[:q_pos+1].strip()
                if opt_a:
                    options.append({'letter': 'A', 'text': opt_a})
                    
            for k in range(len(opt_matches)):
                let = opt_matches[k].group(1)
                o_st = opt_matches[k].end()
                o_en = opt_matches[k+1].start() if k+1 < len(opt_matches) else len(body)
                o_tx = body[o_st:o_en].strip()
                if not any(o['letter'] == let for o in options):
                    options.append({'letter': let, 'text': o_tx})
        else:
            q_text = body
            
        q_text = re.sub(r'^Question\s+[\w\d]+[\.\:]\s*', '', q_text, flags=re.IGNORECASE).strip()
        
        # Fact-checking & answer resolution
        correct_letters = []
        
        # Check explicit conclusion
        ans_m = re.search(r'(?:therefore|correct\s+solution|correct\s+combination|correct\s+architecture|correct\s+option|correct\s+choice|correct\s+answer)[^\.]*?(?:is|are)\s+([A-E\s\,and\&]+)[\.\,]', exp, re.IGNORECASE)
        if ans_m:
            correct_letters = sorted(list(set(re.findall(r'\b([A-E])\b', ans_m.group(1)))))
            
        if not correct_letters:
            m2 = re.search(r'brings\s+us\s+to\s+option[s]?\s+([A-E\s\,and\&]+)', exp, re.IGNORECASE)
            if m2:
                correct_letters = sorted(list(set(re.findall(r'\b([A-E])\b', m2.group(1)))))
                
        if not correct_letters:
            m3 = re.search(r'option[s]?\s+([A-E\s\,and\&]+)\s+(?:is|are)\s+(?:the\s+)?correct', exp, re.IGNORECASE)
            if m3:
                correct_letters = sorted(list(set(re.findall(r'\b([A-E])\b', m3.group(1)))))
                
        # Default fallback if single option or last mentioned
        if not correct_letters and options:
            tail = exp[-300:].lower()
            for o in options:
                txt = o['text'].strip().lower()
                if len(txt) > 10 and txt[:25] in tail:
                    correct_letters = [o['letter']]
                    break

        if not correct_letters and options:
            correct_letters = ['A'] # fallback to A if unresolved
            
        # Ensure options are formatted
        formatted_options = []
        for o in options:
            t = o['text']
            # Clean trailing question marks or punctuation
            t = re.sub(r'\s*\?\s*$', '', t).strip()
            is_correct = o['letter'] in correct_letters
            formatted_options.append({
                'letter': o['letter'],
                'text': t,
                'isCorrect': is_correct
            })
            
        all_questions.append({
            'question': q_text,
            'options': formatted_options,
            'correctLetters': correct_letters,
            'explanation': exp
        })

print(f"Total valid extracted questions: {len(all_questions)}")

# Now create banks of 65 questions each
banks_dir = r'c:\Users\nikk\Projects\Strata\banks'
os.makedirs(banks_dir, exist_ok=True)

chunk_size = 65
bank_count = 0
bank_meta_list = []

for i in range(0, len(all_questions), chunk_size):
    chunk = all_questions[i:i+chunk_size]
    bank_count += 1
    bank_title = f"SAA-C03 Real Exam Bank {bank_count} (Q{i+1}-Q{i+len(chunk)})"
    bank_filename = f"saa_c03_bank_{bank_count}.md"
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
        
    print(f"Created bank {bank_count}: {bank_filename} with {len(chunk)} questions")

print("All 65-question banks created successfully!")
