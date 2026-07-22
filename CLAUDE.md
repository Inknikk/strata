# Strata — CLAUDE.md

## Project Overview
AWS Certified Solutions Architect – Associate (SAA-C03) quiz application built with React 19 + Vite.

## Commands
- `npm run dev` — Start dev server (http://localhost:5173/)
- `npm run build` — Production build
- `npm run lint` — ESLint check
- `npm run seed` — Seed SAA-C03 quiz banks to Firestore

## Code Style & Structure
- **React 19** with functional components and hooks
- **Plain JSX** throughout
- **CSS** per-page files in page directories, global tokens & theme system in `src/index.css`
- **Themes**: Flagship default theme is `aurora` (`:root:not([data-theme])`), with `midnight`, `dawn`, `forest`, `ember` options.
- **Local Fallback**: Built-in fallback SAA-C03 questions in `src/data/saaFallbackQuestions.js` ensure offline dev mode works seamlessly.
