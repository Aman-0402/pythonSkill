// What this browser has read: for each lesson, the last slide, how far through it was, and whether it was ever finished.
// Kept only in this browser, so everything here must work when storage is blocked.
export type LessonProgress = { slide: string; pct: number; done: boolean }
export type Progress = Record<string, LessonProgress>

const KEY = 'reading-progress'

export function readProgress(): Progress {
  try {
    const saved = JSON.parse(localStorage.getItem(KEY) || '{}')
    return saved && typeof saved === 'object' ? saved : {}
  } catch {
    return {}
  }
}

export function saveSlide(slug: string, slide: string, pct: number, finished: boolean) {
  try {
    const all = readProgress()
    all[slug] = { slide, pct, done: finished || !!all[slug]?.done }
    localStorage.setItem(KEY, JSON.stringify(all))
  } catch {
    /* storage blocked: nothing is remembered */
  }
}

// Best and latest score of the full quiz of each session.
export type QuizScore = { best: number; last: number; total: number }
const SCORES = 'quiz-scores'

export function readScores(): Record<string, QuizScore> {
  try {
    const saved = JSON.parse(localStorage.getItem(SCORES) || '{}')
    return saved && typeof saved === 'object' ? saved : {}
  } catch {
    return {}
  }
}

// a score is a percentage of the questions in that attempt; the best one is kept
export function saveScore(slug: string, right: number, total: number) {
  try {
    const all = readScores()
    const pct = Math.round((right / total) * 100)
    all[slug] = { best: Math.max(pct, all[slug]?.best ?? 0), last: pct, total }
    localStorage.setItem(SCORES, JSON.stringify(all))
  } catch {
    /* storage blocked */
  }
}

export function clearProgress() {
  try {
    localStorage.removeItem(KEY)
  } catch {
    /* storage blocked */
  }
}
