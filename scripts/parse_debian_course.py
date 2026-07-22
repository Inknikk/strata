import os, sys, re, json

sys.stdout.reconfigure(encoding='utf-8')
folder = r'C:\Users\nikk\Downloads\yt-dlp-web\sources\debian course'
files = sorted([f for f in os.listdir(folder) if f.endswith('.vtt')])

all_debian_questions = []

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

    # Clean intro lines
    text = re.sub(r'Hello\.\s+Today\s+we\'ll\s+be\s+going\s+through[^\.]*\.', '', text, flags=re.IGNORECASE)
    text = re.sub(r'Let\'s\s+begin\.', '', text, flags=re.IGNORECASE)
    
    # Questions start with problem statement and end with 'Therefore, the correct answer is X.'
    blocks = re.split(r'Therefore,\s+the\s+correct\s+answer\s+is\s+([A-E])\.', text, flags=re.IGNORECASE)
    
    # blocks alternate: [q_and_explanation, correct_letter, next_q_and_explanation, correct_letter, ...]
    for idx in range(0, len(blocks)-1, 2):
        q_block = blocks[idx].strip()
        corr_letter = blocks[idx+1].strip().upper()
        
        if not q_block: continue
        
        # In q_block, we have question stem + correct answer statement + why others are incorrect
        # Example: "A company needs... What should the architect do? The correct answer is C. Use Athena... Why the other options are incorrect? A. Redshift... B. CloudWatch... D. Glue..."
        
        # 1. Separate question stem (ends at '?' or 'The correct answer is')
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
                
        # Clean stem prefix if any
        stem = re.sub(r'^Question\s+\d+[\.\:]\s*', '', stem, flags=re.IGNORECASE).strip()
        
        # 2. Extract options from rest
        # Correct option text is after "The correct answer is X. <Option Text>"
        correct_opt_text = ""
        co_match = re.search(r'The\s+correct\s+answer\s+is\s+[A-E]\.\s*(.*?)(?:Why\s+the\s+other|A\.|B\.|C\.|D\.|E\.|\Z)', rest, re.IGNORECASE)
        if co_match:
            correct_opt_text = co_match.group(1).strip()
            
        # Incorrect options text from "Why the other options are incorrect? A. ... B. ... C. ... D. ..."
        incorrect_opts = {}
        inc_matches = list(re.finditer(r'\b([A-E])\.\s+', rest))
        for k in range(len(inc_matches)):
            let = inc_matches[k].group(1).upper()
            st = inc_matches[k].end()
            en = inc_matches[k+1].start() if k+1 < len(inc_matches) else len(rest)
            o_text = rest[st:en].strip()
            # Stop if explanation trails off
            o_text = re.split(r'(?:This\s+requires|This\s+needs|This\s+introduces|This\s+changes|Therefore)', o_text)[0].strip()
            incorrect_opts[let] = o_text
            
        # Reconstruct full options dictionary for A, B, C, D (and E if present)
        all_letters = sorted(list(set(list(incorrect_opts.keys()) + [corr_letter])))
        if 'A' not in all_letters: all_letters.append('A')
        if 'B' not in all_letters: all_letters.append('B')
        if 'C' not in all_letters: all_letters.append('C')
        if 'D' not in all_letters: all_letters.append('D')
        all_letters = sorted(list(set(all_letters)))
        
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
            'raw_block': q_block
        })

print(f"Extracted {len(all_debian_questions)} questions from Debian course VTT files")
with open(r'c:\Users\nikk\Projects\Strata\parsed_debian.json', 'w', encoding='utf-8') as f:
    json.dump(all_debian_questions, f, indent=2)
