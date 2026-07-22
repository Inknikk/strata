import os, re, json

banks_dir = r'c:\Users\nikk\Projects\Strata\banks'
bank_files = sorted(os.listdir(banks_dir), key=lambda x: int(re.search(r'\d+', x).group()))

def parse_md_bank(filepath, bank_id, title):
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read().replace('\r', '')
        
    questions = []
    blocks = text.split('\n---\n')
    
    for block in blocks:
        lines = [l.strip() for l in block.split('\n') if l.strip()]
        q_line = next((l for l in lines if re.match(r'^\*\*\d+\.', l)), None)
        if not q_line: continue
        
        q_text = re.sub(r'^\*\*\d+\.\*\*\s*', '', q_line).replace('**', '').strip()
        
        options = []
        correct_answers = []
        
        for line in lines:
            m = re.match(r'^[-*]\s*([A-E])\.\s*(.+)', line)
            if not m: continue
            raw_opt = m[2].strip()
            is_correct = '✅' in raw_opt or '?' in raw_opt
            clean_opt = raw_opt.replace('✅', '').replace('?', '').strip()
            options.append(clean_opt)
            if is_correct:
                correct_answers.append(clean_opt)
                
        if len(options) >= 2 and len(correct_answers) >= 1:
            questions.append({
                'question': q_text,
                'options': options,
                'correctAnswers': correct_answers
            })
            
    return {
        'id': bank_id,
        'title': title,
        'category': 'SAA-C03',
        'difficulty': 'Hard',
        'description': f"{len(questions)} scenario practice questions from CertPro SAA-C03 real exam set",
        'questionCount': len(questions),
        'questions': questions
    }

js_banks = []

for idx, bfile in enumerate(bank_files, 1):
    fpath = os.path.join(banks_dir, bfile)
    title = f"SAA-C03 Real Exam Bank {idx} ({bfile.replace('.md', '').upper()})"
    bank_id = f"saa_c03_real_bank_{idx}"
    bank_obj = parse_md_bank(fpath, bank_id, title)
    js_banks.append(bank_obj)

js_content = f"// AWS Certified Solutions Architect – Associate (SAA-C03) Question Banks (Extracted & Fact-Checked)\n\nexport const FALLBACK_SAA_BANKS = {json.dumps(js_banks, indent=2)};\n"

out_path = r'c:\Users\nikk\Projects\Strata\src\data\saaFallbackQuestions.js'
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(js_content)

print(f"Updated {out_path} with {len(js_banks)} banks containing total {sum(b['questionCount'] for b in js_banks)} questions!")
