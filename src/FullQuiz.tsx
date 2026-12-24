import { useEffect, useRef, useState } from 'react'
import { Link } from './router'
import { Code } from './Highlight'
import { lessons } from './content'
import { loadBank, looksLikeCode, shuffle, type Question } from './Quiz'
import { readScores, saveScore } from './progress'

type Item = { question: string; right: string; why: string; options: string[] }
const toItem = (q: Question): Item => ({ question: q[0], right: q[1], why: q[3], options: shuffle([q[1], ...q[2]]) })

// The whole question bank of one session as a single quiz, with a score at the end and a retry of the missed questions.
export default function FullQuiz({ slug }: { slug: string }) {
  const lesson = lessons.find((l) => l.slug === slug)
  const session = lesson ? lessons.indexOf(lesson) + 1 : 0
  const [bank, setBank] = useState<Question[] | null>(null)
  const [failed, setFailed] = useState(false)
  const [items, setItems] = useState<Item[]>([])
  const [answers, setAnswers] = useState<(string | null)[]>([])
  const [at, setAt] = useState(0)
  const [retry, setRetry] = useState(false)
  const top = useRef<HTMLDivElement>(null)

  const begin = (qs: Item[], isRetry: boolean) => {
    setItems(qs)
    setAnswers(qs.map(() => null))
    setAt(0)
    setRetry(isRetry)
    top.current?.scrollIntoView({ block: 'start' })
  }

  useEffect(() => {
    if (!session) return
    const load = loadBank(session)
    if (!load) {
      setFailed(true)
      return
    }
    load.then((b) => {
      setBank(b)
      begin(shuffle(b).map(toItem), false)
    }, () => setFailed(true))
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [session])

  const current = items[at]
  const choice = answers[at] ?? null
  const finished = items.length > 0 && at >= items.length
  const right = answers.filter((a, i) => a !== null && a === items[i]?.right).length

  // the score is saved once, when the last question is answered (a retry of the missed ones is not saved: it is easier)
  useEffect(() => {
    if (finished && !retry && lesson) saveScore(lesson.slug, right, items.length)
  }, [finished, retry, lesson, right, items.length])

  // keyboard: A to F answer, Enter goes on
  useEffect(() => {
    if (!current) return
    const onKey = (e: KeyboardEvent) => {
      if (e.altKey || e.ctrlKey || e.metaKey || e.repeat || (e.target as HTMLElement).closest('textarea, input, select')) return
      const key = e.key.toLowerCase()
      const index = 'abcdef'.indexOf(key)
      if (!choice && key.length === 1 && index >= 0 && index < current.options.length) {
        e.preventDefault()
        setAnswers((list) => list.map((a, i) => (i === at ? current.options[index] : a)))
      } else if (choice && (key === 'enter' || key === 'n')) {
        e.preventDefault()
        setAt((n) => n + 1)
      }
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [current, choice, at])

  if (!lesson) {
    return (
      <div className="light-page"><main className="contents wrap">
        <Link href="/contents" className="back">← Contents</Link>
        <header className="contents-head"><h1>Quiz not found</h1><p>Go back to the contents page and pick a session.</p></header>
      </main></div>
    )
  }

  const missed = items.filter((it, i) => answers[i] !== it.right)
  const best = readScores()[lesson.slug]?.best
  const state = (o: string) => (!choice ? '' : o === current.right ? ' right' : o === choice ? ' wrong' : ' dim')
  const split = current ? current.question.indexOf('\n\n') : -1

  return (
    <div className="light-page">
      <main className="contents wrap fullquiz" ref={top}>
        <Link href={`/contents/${lesson.slug}`} className="back">← Session {session}: {lesson.title}</Link>
        <header className="contents-head">
          <h1>Full quiz: {lesson.title}</h1>
          <p>
            {bank ? `${bank.length} questions from this session.` : 'Loading the questions…'}
            {best !== undefined && ` Your best score: ${best}%.`}
            {retry && ' This round has only the questions you missed.'}
          </p>
        </header>

        {failed && <p>This quiz could not be loaded. Check your internet connection and reload the page.</p>}

        {current && !finished && (
          <div className="quiz">
            <div className="quiz-progress">
              <span>Question {at + 1} of {items.length}</span>
              <span>{right} right so far</span>
            </div>
            <p className="quiz-q">{split < 0 ? current.question : current.question.slice(0, split)}</p>
            {split >= 0 && <pre className="quiz-code"><Code code={current.question.slice(split + 2)} /></pre>}
            <div className="quiz-options">
              {current.options.map((o, i) => (
                <button type="button" key={o} className={'quiz-option' + state(o)} onClick={() => !choice && setAnswers((l) => l.map((a, k) => (k === at ? o : a)))} disabled={!!choice}>
                  <b>{'ABCDEF'[i]}</b>
                  <span className={looksLikeCode(o) ? 'quiz-mono' : undefined}>{o}</span>
                </button>
              ))}
            </div>
            <div className="quiz-foot" aria-live="polite">
              {choice && (
                <p className="quiz-why">
                  <strong>{choice === current.right ? '✓ Correct.' : `✗ The answer is: ${current.right}.`}</strong> {current.why}
                </p>
              )}
              <div className="quiz-actions">
                <small className="quiz-keys">{choice ? 'Press Enter to go on' : `Press A to ${'ABCDEF'[current.options.length - 1]}, or click`}</small>
                {choice && <button type="button" className="quiz-next" onClick={() => setAt((n) => n + 1)}>{at === items.length - 1 ? 'See my score →' : 'Next question →'}</button>}
              </div>
            </div>
          </div>
        )}

        {finished && bank && (
          <div className="quiz">
            <div className="quiz-score" aria-live="polite">
              <p className="quiz-score-big">{right} of {items.length} right ({Math.round((right / items.length) * 100)}%)</p>
              <p>
                {right === items.length ? 'All correct. Well done!' : right / items.length >= 0.7 ? 'Good work. Look at the ones you missed below.' : 'Read the session again, then try the missed ones.'}
                {!retry && best !== undefined && ` Best score: ${best}%.`}
              </p>
            </div>
            {missed.length > 0 && (
              <section className="fullquiz-missed">
                <h2>Questions to revise ({missed.length})</h2>
                <ol>
                  {missed.map((m) => (
                    <li key={m.question}>
                      <p className="fq-q">{m.question}</p>
                      <p><strong>Answer:</strong> <span className={looksLikeCode(m.right) ? 'quiz-mono' : undefined}>{m.right}</span></p>
                      <p className="fq-why">{m.why}</p>
                    </li>
                  ))}
                </ol>
              </section>
            )}
            <div className="quiz-actions">
              <Link href={`/contents/${lesson.slug}`} className="lesson-end-btn">← Back to the session</Link>
              {missed.length > 0 && <button type="button" className="quiz-next" onClick={() => begin(shuffle(missed.map((m) => ({ ...m, options: shuffle(m.options) }))), true)}>Retry the {missed.length} I missed</button>}
              <button type="button" className="quiz-next" onClick={() => begin(shuffle(bank).map(toItem), false)}>Start again, new order</button>
            </div>
          </div>
        )}
      </main>
    </div>
  )
}
