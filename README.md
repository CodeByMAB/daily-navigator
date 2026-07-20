# Daily Navigator

**Your personal multi-dimensional path navigation tool.**

A simple daily CLI for making dimensional decisions — decisions that expand your option space rather than just selecting from a fixed menu. Built on the [Dimensional Expansion Engine](https://github.com/CodeByMAB/dimensional-expansion).

---

## What It Does

- **Dimensional decisions**: Enter your situation and options, get a decision processed through all five dimensional layers
- **Meaning vector**: Encode who you are — your values, glyphs, intent — and let it shape your decisions
- **Temporal staking**: Place commitments forward in time and check new decisions against them
- **Decision journal**: Every decision logged with full context — situation, options, alignment, quantum source

---

## Setup

```bash
# First time — guided setup
python3 daily_nav.py init

# Or manually configure your meaning vector
python3 daily_nav.py set intent "Build sovereign AI tools"
python3 daily_nav.py set value Sovereignty 0.9
python3 daily_nav.py set value Creative expression 0.7
python3 daily_nav.py set glyph SEEK "The seeking blade" 0.85
python3 daily_nav.py set glyph BUILD "Construction" 0.75
```

---

## Daily Usage

```bash
# Make a decision (provide situation + options)
python3 daily_nav.py decide "I have three hours free this evening" "Work on project X" "Study calculus" "Rest"

# Place a commitment forward in time
python3 daily_nav.py stake "Complete the Dimensional Engine" "End of July" 0.95

# Check your current state
python3 daily_nav.py status

# See your decision history
python3 daily_nav.py journal

# Run the demo (no setup required)
python3 daily_nav.py demo
```

---

## Commands

| Command | What It Does |
|---------|-------------|
| `init` | Guided first-time setup of your meaning vector |
| `decide <situation> <options...>` | Make a dimensional decision |
| `stake <choice> <target> [weight]` | Place a temporal commitment |
| `status` | See your meaning vector, active stakes, recent journal |
| `journal` | View your decision history |
| `set <field> <name> <value>` | Update values, glyphs, intent |
| `demo` | Run a demo (no setup required) |

---

## What "Dimensional" Means Here

Most decision tools optimize within a fixed option space. This one **expands the option space** — generates possibilities that weren't in your original list, through:

1. **Conceptual blending** — your situation + your meaning vector → genuinely new options
2. **Quantum randomness** — ANU QRNG entropy seeds genuine novelty that wasn't determined by anything prior
3. **Temporal alignment** — new choices checked against what you've already committed to forward in time

The river becomes the ocean.

---

## Files

Your data is stored in:
- `~/.hermes/daily_nav_config.json` — your meaning vector
- `~/.hermes/daily_nav_ledger.json` — your temporal stakes
- `~/.hermes/daily_nav_journal.json` — your decision history

---

## Dependencies

- Python 3.10+
- [Dimensional Expansion Engine](https://github.com/CodeByMAB/dimensional-expansion) (optional — falls back to basic mode if not available)

---

## License

MIT — free to use, modify, build on.

---

## Author

CodeByMAB — [GitHub](https://github.com/CodeByMAB)