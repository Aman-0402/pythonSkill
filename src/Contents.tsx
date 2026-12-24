import { useState } from 'react'
import { Link } from './router'
import { lessons } from './content'
import { isLocked } from './lock'
import { clearProgress, readProgress, readScores } from './progress'

// the course in stages, by session number
const stages = [
  { name: 'Python basics', from: 1, to: 4 },
  { name: 'Loops and collections', from: 5, to: 9 },
  { name: 'Organising code', from: 10, to: 14 },
  { name: 'NumPy', from: 15, to: 16 },
  { name: 'Pandas', from: 17, to: 22 },
  { name: 'Charts', from: 23, to: 24 },
  { name: 'Projects', from: 25, to: 29 },
  { name: 'Bonus', from: 30, to: 30 },
]

export default function Contents() {
  const [progress, setProgress] = useState(readProgress)
  const [scores] = useState(readScores)
  const finished = lessons.filter((l) => progress[l.slug]?.done).length
  const started = Object.keys(progress).length > 0

  // the one next step: carry on with an unfinished session, otherwise the first one not read yet
  const open = lessons.filter((_, i) => !isLocked(i))
  const reading = open.find((l) => progress[l.slug] && !progress[l.slug].done)
  const next = open.find((l) => !progress[l.slug])
  const target = reading ?? next
  const targetHref = reading ? `/contents/${reading.slug}#${progress[reading.slug].slide}` : `/contents/${(next ?? lessons[0]).slug}`
  const targetLabel = reading ? 'Continue' : started ? 'Next session' : 'Start session 1'

  return (
    <div className="light-page">
      <header className="practice-hero">
        <div className="wrap practice-hero-grid">
          <div>
            <Link href="/" className="back">← Home</Link>
            <h1>Contents</h1>
            <p>{lessons.length} sessions, from your first line of Python to a finished data project.</p>
            <div className="contents-actions">
              {target && (
                <Link href={targetHref} className="practice-all">
                  {targetLabel}
                  {started && <small>session {lessons.indexOf(target) + 1}</small>}
                </Link>
              )}
              <Link href="/practice" className="hero-secondary">Practice files</Link>
              <Link href="/cheatsheets" className="hero-secondary">Cheat sheets</Link>
            </div>
            {started && (
              <div className="contents-progress">
                <span>{finished} of {lessons.length} finished</span>
                <span className="contents-bar" aria-hidden="true"><i style={{ width: `${(finished / lessons.length) * 100}%` }} /></span>
                <button
                  type="button"
                  onClick={() => {
                    clearProgress()
                    setProgress({})
                  }}
                >
                  Clear my progress
                </button>
              </div>
            )}
          </div>
          <nav className="contents-stages" aria-label="Jump to a stage">
            {stages.map((s) => (
              <a href={`#session-${s.from}`} key={s.name}>
                <b>{s.name}</b>
                <span>{s.from} to {s.to}</span>
              </a>
            ))}
          </nav>
        </div>
      </header>

      <main className="contents wrap">
        <div className="topic-grid">
          {lessons.map((t, i) => {
            const locked = isLocked(i)
            const read = progress[t.slug]
            const inProgress = !!read && !read.done
            const inner = (
              <>
                <div className="topic-top">
                  <div className="topic-icon" aria-hidden="true">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round">
                      <path d="m8 8-5 4 5 4M16 8l5 4-5 4M14 5l-4 14" />
                    </svg>
                  </div>
                  <span className="topic-no">Session {i + 1}</span>
                </div>
                {read?.done && <span className="topic-tick" title="Finished">✓</span>}
                {scores[t.slug] && <span className="topic-score" title="Best score in the full quiz">Quiz {scores[t.slug].best}%</span>}
                <h2>{t.title}</h2>
                <p>{t.summary}</p>
                {inProgress && (
                  <span className="topic-bar" aria-hidden="true">
                    <i style={{ width: `${read.pct}%` }} />
                  </span>
                )}
                <span className="topic-open">
                  {locked ? '🔒 Locked' : read?.done ? 'Finished · read again →' : inProgress ? `Continue from ${read.pct}% →` : 'Open notes →'}
                </span>
              </>
            )
            return locked ? (
              <div className="topic locked" id={`session-${i + 1}`} aria-disabled="true" key={t.slug}>{inner}</div>
            ) : (
              <Link href={`/contents/${t.slug}${inProgress ? '#' + read.slide : ''}`} className="topic" id={`session-${i + 1}`} key={t.slug}>{inner}</Link>
            )
          })}
        </div>
      </main>
    </div>
  )
}
