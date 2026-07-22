import { readFileSync, readdirSync, existsSync } from 'fs';
import { createRequire } from 'module';
import { initializeApp, cert } from 'firebase-admin/app';
import { getFirestore, FieldValue } from 'firebase-admin/firestore';

const require = createRequire(import.meta.url);

if (existsSync('./serviceAccount.json')) {
  const serviceAccount = require('./serviceAccount.json');
  initializeApp({ credential: cert(serviceAccount) });
} else {
  console.log('ℹ No serviceAccount.json found. Skipping Firebase Admin SDK init.');
}

const db = getFirestore();

function parseMarkedBank(text) {
  const questions = [];
  text = text.replace(/\r/g, '');
  const blocks = text.split(/\n---\n/).filter(b => b.trim());
  for (const block of blocks) {
    const lines = block.split('\n').map(l => l.trim()).filter(Boolean);
    const qLine = lines.find(l => /^\*\*\d+\./.test(l) || /^\d+\./.test(l));
    if (!qLine) continue;
    const question = qLine.replace(/^\*\*\d+\.\*\*\s*/, '').replace(/^\d+\.\s*/, '').replace(/\*\*(.*?)\*\*/g, '$1').trim();
    const options = [], correctAnswers = [];
    for (const line of lines) {
      const m = line.match(/^[-*]\s*([A-E])\.\s*(.+)/);
      if (!m) continue;
      const raws = m[2].replace(/\*\*/g, '').trim();
      const t = raws.replace(/\s*\?\s*$/, '').replace(/✅\s*$/, '').trim();
      if (raws.includes('?') || raws.includes('✅')) correctAnswers.push(t);
      options.push(t);
    }
    if (options.length >= 2 && correctAnswers.length >= 1)
      questions.push({ question, options, correctAnswers });
  }
  return questions;
}

const SAA_DIR = 'C:/Users/nikk/Documents/Crawlspace/50-Learning/AWS/SAA-C03';

async function seed() {
  console.log('🌱 Starting SAA-C03 Question Bank Seeder...');
  if (!existsSync(SAA_DIR)) {
    console.log(`ℹ SAA-C03 input directory (${SAA_DIR}) not found yet. The app uses built-in local SAA fallback banks during local dev.`);
    return;
  }
  const files = readdirSync(SAA_DIR).filter(f => f.endsWith('.md'));
  console.log(`Found ${files.length} markdown file(s) in ${SAA_DIR}`);
  for (const f of files) {
    try {
      const text = readFileSync(`${SAA_DIR}/${f}`, 'utf-8');
      const questions = parseMarkedBank(text);
      const title = f.replace(/\.md$/i, '');
      const docId = title.replace(/[^a-zA-Z0-9]/g, '_');
      await db.collection('quizBanks').doc(docId).set({
        title,
        category: 'SAA-C03',
        difficulty: 'Medium',
        description: `${questions.length} SAA-C03 scenario practice questions`,
        questions,
        questionCount: questions.length,
        timeLimit: Math.ceil(questions.length * 80 / 65),
        updatedAt: FieldValue.serverTimestamp(),
      });
      console.log(`✅ Seeded "${title}" (${questions.length} questions)`);
    } catch (err) {
      console.error(`❌ Failed seeding ${f}:`, err.message);
    }
  }
}

seed().catch(err => console.error('Seed error:', err));
