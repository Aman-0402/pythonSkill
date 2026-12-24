// Builds the demo code for every session: code/session_N/ with numbered .py files, one per lesson section.
// The files come from the lessons themselves, so they always match the website. Session 9 is hand-written and is never touched.
//
// usage (from the project root):
//   node --experimental-strip-types --no-warnings scripts/session-code.mjs          all sessions
//   node --experimental-strip-types --no-warnings scripts/session-code.mjs 12       one session
//
// In each folder:  01_..., 02_...   the code of each section, with the slide text as comments, ready to run in VS Code
//                  NN_common_mistakes.py   the mistakes, commented out (remove the # to see the error)
//                  NN_practice.py          the "Your turn" exercises to solve live
//                  NN_practice_solutions.py  a worked answer for each exercise (trainer only)
//                  README.txt              what to install and how to run
import fs from 'node:fs'
import path from 'node:path'
import { lessons } from '../src/content.ts'

const root = path.resolve(import.meta.dirname, '..')
const outRoot = path.join(root, 'code')
const only = process.argv[2] ? Number(process.argv[2]) : 0
const HAND_WRITTEN = new Set([9])

// reference answers for the practice exercises (made by scripts/exercise-solutions.json)
const solFile = path.join(import.meta.dirname, 'exercise-solutions.json')
const solutions = fs.existsSync(solFile) ? JSON.parse(fs.readFileSync(solFile, 'utf8')) : {}

const plain = (s) => s.replace(/\*\*([^*]+)\*\*/g, '$1').replace(/`([^`]+)`/g, '$1').replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
const slug = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 40) || 'part'

function comment(text, width = 86) {
  const out = []
  for (const para of String(text).split('\n')) {
    let line = ''
    for (const word of plain(para).split(/\s+/).filter(Boolean)) {
      if (line && (line + ' ' + word).length > width) {
        out.push('# ' + line)
        line = word
      } else line = line ? line + ' ' + word : word
    }
    out.push(line ? '# ' + line : '#')
  }
  return out
}

const commentOut = (code) => code.split('\n').map((l) => (l ? '# ' + l : '#')).join('\n')
const failsOnPurpose = (b) => /^Try it|on purpose|^Broken/i.test(b.label ?? "")
const isExercise = (b) => /^Your turn/i.test(b.label ?? '')

// a slide = the blocks under one sub-heading (or the intro of a section)
function slides(section) {
  const out = []
  let current = { title: section.title, blocks: [] }
  for (const b of section.blocks) {
    if (b.type === 'h3') {
      if (current.blocks.length || out.length) out.push(current)
      current = { title: b.text, blocks: [] }
    } else current.blocks.push(b)
  }
  out.push(current)
  return out.filter((s) => s.blocks.length)
}

function describe(blocks) {
  const lines = []
  for (const b of blocks) {
    if (b.type === 'p') lines.push(...comment(b.text))
    else if (b.type === 'ul' || b.type === 'ol') for (const i of b.items) lines.push(...comment('- ' + i).map((l, k) => (k ? '#   ' + l.slice(2) : l)))
    else if (b.type === 'note') lines.push(...comment(`${b.title}: ${b.text}`))
  }
  return lines
}

const imports = (text) => {
  const found = new Set()
  for (const m of text.matchAll(/^\s*(?:import|from)\s+(numpy|pandas|matplotlib|seaborn|openpyxl|scipy|sklearn)\b/gm)) found.add(m[1] === 'sklearn' ? 'scikit-learn' : m[1])
  return found
}

function build(lesson, n) {
  const dir = path.join(outRoot, `session_${n}`)
  fs.rmSync(dir, { recursive: true, force: true })
  fs.mkdirSync(dir, { recursive: true })
  const needs = new Set()
  const files = []
  let no = 0
  const exercises = []
  const mistakes = []
  const named = [] // programs the lesson shows as whole files, such as shapes.py

  for (const section of lesson.sections) {
    const isPractice = /practice$|^s\d+-practice/.test(section.id) || /^Practice/i.test(section.title)
    const isMistakes = /mistakes/.test(section.id)
    const isHomework = /homework/.test(section.id)
    const parts = []
    for (const slide of slides(section)) {
      const lines = []
      const intro = describe(slide.blocks)
      for (const b of slide.blocks) {
        if (b.type !== 'code') continue
        if (isExercise(b)) {
          exercises.push(b)
          continue
        }
        if (isMistakes || failsOnPurpose(b)) {
          mistakes.push({ title: slide.title, b })
          continue
        }
        const fileName = (b.label ?? '').match(/(?:^|[\s:])([\w-]+\.py)\b/)?.[1]
        if (!b.runnable) {
          if (fileName) named.push({ name: fileName, title: slide.title, code: b.code })
          continue
        }
        lines.push('', `# ---- ${b.label ? plain(b.label) : 'Example'} ----`, b.code.replace(/\n+$/, ''))
        if (b.output) lines.push(...['', '# Output:', ...b.output.replace(/\n+$/, '').split('\n').map((l) => '#   ' + l)])
        imports(b.code).forEach((i) => needs.add(i))
      }
      if (lines.length) parts.push({ title: slide.title, intro, lines })
    }
    if (isPractice || isMistakes || isHomework || !parts.length) continue
    no += 1
    const name = `${String(no).padStart(2, '0')}_${slug(section.title)}.py`
    const head = [`# Step ${no}: ${plain(section.title)}`, `# Session ${n}: ${plain(lesson.title)}`, '']
    const body = parts.flatMap((p) => ['', `# ==== ${plain(p.title)} ====`, ...p.intro, ...p.lines])
    files.push([name, [...head, ...body].join('\n').replace(/\n{4,}/g, '\n\n\n') + '\n'])
  }

  const used = new Set()
  for (const f of named) {
    // a program keeps its own name, so that "import shapes" finds shapes.py
    let name = n === 12 ? f.name : `${String((no += 1)).padStart(2, '0')}_${f.name}`
    for (let k = 2; used.has(name); k++) name = name.replace(/(_\d+)?\.py$/, `_${k}.py`)
    used.add(name)
    files.push([name, `# ${plain(f.title)}\n# Save this as ${f.name} in the same folder as the other files of this session.\n\n${f.code.replace(/\n+$/, '')}\n`])
  }

  if (mistakes.length) {
    no += 1
    const body = mistakes.flatMap(({ title, b }) => ['', `# ==== ${plain(title)} ====`, `# ${plain(b.label ?? '')}`, '# This fails on purpose. Remove the # signs to see the error.', commentOut(b.code.replace(/\n+$/, ''))])
    files.push([`${String(no).padStart(2, '0')}_common_mistakes.py`, [`# Common mistakes: session ${n}, ${plain(lesson.title)}`, ...body].join('\n') + '\n'])
  }

  if (exercises.length) {
    no += 1
    const body = exercises.flatMap((b, i) => ['', `# ==== Exercise ${i + 1} ====`, `# ${plain(b.label.replace(/^Your turn:\s*/i, ''))}`, b.code.replace(/\n+$/, '')])
    files.push([`${String(no).padStart(2, '0')}_practice.py`, [`# Practice: session ${n}, ${plain(lesson.title)}`, '# Solve each exercise live. Run the whole file, or one exercise at a time.', ...body].join('\n') + '\n'])
    const done = exercises.map((b, i) => solutions[`${n}:${b.label}`]).filter(Boolean)
    if (done.length) {
      no += 1
      const body = exercises.flatMap((b, i) => {
        const s = solutions[`${n}:${b.label}`]
        return s ? ['', `# ==== Exercise ${i + 1} ====`, `# ${plain(b.label.replace(/^Your turn:\s*/i, ''))}`, s.replace(/\n+$/, '')] : []
      })
      files.push([`${String(no).padStart(2, '0')}_practice_solutions.py`, [`# Worked answers for the practice of session ${n}: ${plain(lesson.title)}`, '# Show these after the class has tried.', ...body].join('\n') + '\n'])
    }
  }

  for (const [name, text] of files) fs.writeFileSync(path.join(dir, name), text, 'utf8')
  const install = [...needs].sort()
  fs.writeFileSync(
    path.join(dir, 'README.txt'),
    [`Session ${n}: ${plain(lesson.title)}`, '', 'Open this folder in VS Code and run the files in order (right-click, Run Python File, or: python 01_....py).',
      install.length ? `Install once:  pip install ${install.join(' ')}` : 'Nothing to install: only built-in Python is used.',
      'Some files write small files (such as nums.txt) into this folder. That is expected.',
      'Files that ask a question with input() wait for you to type an answer in the terminal.', '',
      'Files:', ...files.map(([f]) => '  ' + f)].join('\n') + '\n',
    'utf8',
  )
  return files.length
}

let total = 0
lessons.forEach((lesson, i) => {
  const n = i + 1
  if (HAND_WRITTEN.has(n) || (only && only !== n)) return
  const count = build(lesson, n)
  total += count
  console.log(`session_${n}: ${count} files  (${lesson.title})`)
})

if (!only) {
  const index = ['Demo code for every session', '', 'Open a folder in VS Code and run the files in numbered order. Each file has the slide text as comments.', '']
  lessons.forEach((l, i) => index.push(`session_${i + 1}: ${plain(l.title)}${HAND_WRITTEN.has(i + 1) ? '  (hand-written)' : ''}`))
  fs.writeFileSync(path.join(outRoot, 'README.txt'), index.join('\n') + '\n', 'utf8')
}
console.log('files written:', total)
