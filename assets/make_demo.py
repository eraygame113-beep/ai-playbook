# Draws assets/demo.svg: the first two turns of a real "set me up" run (Claude Code, Sonnet,
# 28 Nov 2026), replayed line by line in about 20 seconds. Lines are cut from that run, not reworded.
import html

W, LH, PAD, TOP = 900, 21, 22, 52
SCRIPT = [  # (kind, text, seconds before this line appears)
    ("cmd", "$ git clone https://github.com/eraygame113-beep/stale-rules", 0.5),
    ("cmd", "$ cd stale-rules && claude", 1.5),
    ("you", "> set me up", 2.0),
    ("ai", "Three quick questions:", 2.5),
    ("ai", "1. What do you build? \"Nothing yet\" is a fine answer.", 0.6),
    ("ai", "2. How much have you used AI agents? You can say never, sometimes, or every day.", 0.6),
    ("ai", "3. Which plan do you have? Many people have a single Claude Pro plan.", 0.6),
    ("you", "> a small python script for my class. never used an agent before. pro plan", 3.0),
    ("ai", "Next is a short rules file. That's a text file the agent reads at the start of", 2.5),
    ("ai", "every session, so you don't have to repeat yourself. Here's the draft:", 0.4),
    ("file", "# My rules (all projects)", 1.0),
    ("file", "- Answer me in English.", 0.4),
    ("file", "- Keep answers short. Give me your one best suggestion, not a list of options.", 0.4),
    ("file", "- Tell me when I'm wrong, and why. Say \"I'm not sure\" when you aren't.", 0.4),
    ("file", "- Don't just agree with me. If I push back without a new reason, keep your answer.", 0.4),
    ("file", "- When you say something is done, tell me how you checked it.", 0.4),
    ("file", "- Make the smallest change that does the job. Ask before adding new files or tools.", 0.4),
    ("file", "- Ask me before anything that costs money, deletes something or can't be undone.", 0.4),
    ("file", "- When we finish a piece of work, write down what we decided in HANDOFF.md.", 0.4),
    ("ai", "It would go in ~/.claude/CLAUDE.md. You'll see a box asking to allow the write.", 1.2),
    ("ai", "Do you want it, yes or no?", 0.6),
]
COLOR = {"cmd": "#9fe39f", "you": "#ffd28a", "ai": "#e8e4f0", "file": "#b9c7ff"}

H = TOP + LH * len(SCRIPT) + PAD
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="13.5">',
       '<style>.l{opacity:0;animation:show .25s forwards}@keyframes show{to{opacity:1}}</style>',
       f'<rect width="{W}" height="{H}" rx="10" fill="#17141f"/>',
       f'<rect width="{W}" height="32" rx="10" fill="#2a2536"/><rect y="22" width="{W}" height="10" fill="#2a2536"/>',
       '<circle cx="20" cy="16" r="6" fill="#ff5f57"/><circle cx="40" cy="16" r="6" fill="#febc2e"/><circle cx="60" cy="16" r="6" fill="#28c840"/>',
       f'<text x="{W/2}" y="20" fill="#9a93ab" text-anchor="middle" font-size="12">stale-rules: "set me up" (real run, shortened)</text>']
t = 0.0
for i, (kind, text, gap) in enumerate(SCRIPT):
    t += gap
    x = PAD + (16 if kind == "file" else 0)
    out.append(f'<text class="l" style="animation-delay:{t:.1f}s" x="{x}" y="{TOP + i * LH}" fill="{COLOR[kind]}">{html.escape(text)}</text>')
out.append("</svg>")
open(__file__.replace("make_demo.py", "demo.svg"), "w").write("\n".join(out))
print(f"{len(SCRIPT)} lines, {t:.0f} s")
