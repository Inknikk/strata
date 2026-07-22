import os, re, json

base_dir = r'C:\Users\nikk\Downloads\yt-dlp-web\sources\CertPro Deep Dive'

# Sort folders logically by part number (Part 1, Part 2, ... Part 21)
def get_part_num(foldername):
    m = re.search(r'Part\s+(\d+)', foldername, re.IGNORECASE)
    return int(m.group(1)) if m else 999

folders = sorted(os.listdir(base_dir), key=get_part_num)

parsed_questions = []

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
        
        q_label = matches[i].group(1)
        
        # Regex to find option letters: A. , B. , C. , D. , E. 
        # Note: in transcripts options may be written as "A. ", "B. ", etc.
        opt_matches = list(re.finditer(r'\b([A-E])\.\s+', block))
        
        if not opt_matches:
            continue
            
        q_text = block[0:opt_matches[0].start()].strip()
        # Clean question prefix like "Question 1." or "Question one."
        q_text = re.sub(r'^Question\s+[\w\d]+[\.\:]\s*', '', q_text, flags=re.IGNORECASE).strip()
        
        options = []
        for j in range(len(opt_matches)):
            opt_letter = opt_matches[j].group(1)
            opt_start = opt_matches[j].end()
            if j + 1 < len(opt_matches):
                opt_end = opt_matches[j+1].start()
            else:
                # Last option end is where explanation begins or conclusion begins
                # Look for "Okay," or "This question" or "Option A is" or "Therefore"
                tail = block[opt_start:]
                exp_match = re.search(r'\b(Okay|This question|Let\'s|Therefore|Option [A-E]|First|Addressing|First,)\b', tail)
                if exp_match:
                    opt_end = opt_start + exp_match.start()
                else:
                    opt_end = len(block)
            opt_content = block[opt_start:opt_end].strip()
            options.append({'letter': opt_letter, 'text': opt_content})
        
        explanation_and_tail = block[opt_matches[-1].start():]
        
        # Extract claimed answer
        # Look for "Therefore, the correct ... is A and E" or "correct solution is A" or "correct option is B"
        ans_match = re.search(r'therefore[^\.]*correct[^\.]*is\s+([A-E\s\,and]+)[\.\,]', explanation_and_tail, re.IGNORECASE)
        if not ans_match:
            ans_match = re.search(r'correct\s+(?:solution|architecture|combination|option|answer)[^\.]*is\s+([A-E\s\,and]+)[\.\,]', explanation_and_tail, re.IGNORECASE)
        
        claimed_ans = ans_match.group(1).strip() if ans_match else ""
        
        parsed_questions.append({
            'raw_num': q_label,
            'part': get_part_num(folder),
            'question': q_text,
            'options': options,
            'claimed_answer': claimed_ans,
            'full_block': block
        })

print(f"Total parsed questions: {len(parsed_questions)}")

with open(r'c:\Users\nikk\Projects\Strata\scratch_parsed_questions.json', 'w', encoding='utf-8') as f:
    json.dump(parsed_questions, f, indent=2)
