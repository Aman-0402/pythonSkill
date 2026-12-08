import { useEffect, useState } from 'react'

// A countdown on the full-screen board: the trainer picks 30 to 90 seconds and presses Start,
// and the students write the code before the time runs out (it trains them to type faster).
const CHOICES = [30, 40, 50, 60, 70, 80, 90]

// a short beep when the time is up; quietly does nothing if the browser has no sound
function beep() {
  try {
    const ctx = new AudioContext()
    for (const [at, f] of [[0, 880], [0.25, 880], [0.5, 1175]]) {
      const osc = ctx.createOscillator()
      const gain = ctx.createGain()
      osc.frequency.value = f
      gain.gain.setValueAtTime(0.2, ctx.currentTime + at)
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + at + 0.2)
      osc.connect(gain).connect(ctx.destination)
      osc.start(ctx.currentTime + at)
      osc.stop(ctx.currentTime + at + 0.2)
    }
    setTimeout(() => ctx.close(), 1000)
  } catch {
    // no sound: the screen still shows "Time's up"
  }
}

const clock = (s: number) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`

export default function BoardTimer() {
  const [open, setOpen] = useState(false) // the menu of times is showing
  const [pick, setPick] = useState(60)
  const [end, setEnd] = useState<number | null>(null) // when the running countdown finishes (ms)
  const [left, setLeft] = useState(0)
  const [done, setDone] = useState(false)

  useEffect(() => {
    if (end === null) return
    const tick = () => {
      const s = Math.max(0, Math.ceil((end - Date.now()) / 1000))
      setLeft(s)
      if (s === 0) {
        setEnd(null)
        setDone(true)
        beep()
      }
    }
    tick()
    const t = setInterval(tick, 200)
    return () => clearInterval(t)
  }, [end])

  const start = () => {
    setDone(false)
    setOpen(false)
    setLeft(pick)
    setEnd(Date.now() + pick * 1000)
  }
  const stop = () => {
    setEnd(null)
    setDone(false)
  }

  const running = end !== null
  return (
    <>
      <button
        className={'draw-board-close board-timer-btn' + (open ? ' on' : '')}
        onClick={() => (running || done ? stop() : setOpen((v) => !v))}
        title="Give the students a time limit to write the code"
      >
        {running ? '■ Stop timer' : done ? '✕ Clear timer' : '⏱ Timer'}
      </button>
      {open && !running && (
        <div className="board-timer-menu" role="group" aria-label="Choose the time">
          {CHOICES.map((s) => (
            <button key={s} className={s === pick ? 'on' : ''} aria-pressed={s === pick} onClick={() => setPick(s)}>
              {s}s
            </button>
          ))}
          <button className="board-timer-start" onClick={start}>▶ Start</button>
        </div>
      )}
      {(running || done) && (
        <div className={'board-timer-show' + (done ? ' up' : left <= 10 ? ' low' : '')} role="timer" aria-live="polite">
          {done ? "⏰ Time's up!" : clock(left)}
        </div>
      )}
    </>
  )
}
