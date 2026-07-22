# Strata

AWS Certified Solutions Architect – Associate (SAA-C03) Exam Prep Platform.

Strata is a clean, modern quiz and exam simulation tool designed for mastering SAA-C03 exam domains with scenario-based questions, real-time timer tracking, blunder review, and instant feedback.

## Key Features

- **Flagship "Aurora" Default Theme** — Sleek cosmic slate aesthetics with electric cyan and violet high-contrast accents designed for extended study sessions.
- **SAA-C03 Domain Banks** — Focused question banks for Resilient Architectures, High-Performing Architectures, Secure Architectures, and Cost-Optimized Architectures.
- **Exam Mode Simulation** — 65-question randomized scenario test simulating real exam conditions.
- **Blunder Review** — Tracks missed questions so you can targetedly practice weak areas.
- **Rapid Practice** — Quick 20-question randomized sets for quick daily practice.
- **5 Custom Themes** — Aurora (Default), Midnight, Dawn, Forest, Ember.
- **Local Dev Fallback** — Built-in SAA-C03 practice questions load automatically in local offline development without needing database setup.

## Tech Stack

- **Frontend**: React 19, Vite 8, React Router v7
- **Styling**: Modern CSS design system with custom properties and theme tokens
- **Backend**: Firebase Auth + Firestore (with automatic local fallback)
- **Icons**: Lucide React
- **Notifications**: React Hot Toast

## Quick Start

```bash
# 1. Navigate to directory
cd c:\Users\nikk\Projects\Strata

# 2. Install dependencies
npm install

# 3. Launch local dev server
npm run dev
```

Open `http://localhost:5173/` in your browser. The app runs with local SAA-C03 fallback banks out of the box!

## Available Scripts

| Command | Description |
|---|---|
| `npm run dev` | Start local Vite dev server (`http://localhost:5173/`) |
| `npm run build` | Build production bundle |
| `npm run preview` | Preview production build locally |
| `npm run lint` | Run ESLint check |
| `npm run seed` | Seed markdown SAA-C03 banks to Firestore |
