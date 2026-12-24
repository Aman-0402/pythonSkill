import { useState } from 'react'
import { Link } from './router'
import { sheets } from './cheatsheet-data'

// Printable one-page summaries: pick a topic, press Print (or Save as PDF in the print window).
export default function CheatSheets() {
  const [id, setId] = useState(() => {
    const wanted = decodeURIComponent(window.location.hash.slice(1))
    return sheets.some((s) => s.id === wanted) ? wanted : sheets[0].id
  })
  const sheet = sheets.find((s) => s.id === id) ?? sheets[0]

  return (
    <div className="light-page cheat-page">
      <main className="contents wrap">
        <div className="no-print">
          <Link href="/contents" className="back">← Contents</Link>
          <header className="contents-head">
            <h1>Cheat sheets</h1>
            <p>One page for each topic: what you want to do, and what to write. Print it or save it as a PDF.</p>
          </header>
          <div className="practice-chips" role="group" aria-label="Choose a topic">
            {sheets.map((s) => (
              <button type="button" key={s.id} aria-pressed={s.id === sheet.id} onClick={() => { setId(s.id); window.history.replaceState(null, '', '#' + s.id) }}>
                {s.title}
              </button>
            ))}
          </div>
        </div>

        <article className="cheat">
          <div className="cheat-head">
            <div>
              <h2>{sheet.title}</h2>
              <p>Sessions {sheet.sessions}</p>
            </div>
            <button type="button" className="quiz-next no-print" onClick={() => window.print()}>Print / Save as PDF</button>
          </div>
          {sheet.groups.map((g) => (
            <section key={g.title} className="cheat-group">
              <h3>{g.title}</h3>
              <table>
                <thead>
                  <tr><th>I want to…</th><th>I write</th><th>Note</th></tr>
                </thead>
                <tbody>
                  {g.rows.map(([what, code, note]) => (
                    <tr key={what}>
                      <td>{what}</td>
                      <td><pre>{code}</pre></td>
                      <td>{note}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </section>
          ))}
        </article>
      </main>
    </div>
  )
}
