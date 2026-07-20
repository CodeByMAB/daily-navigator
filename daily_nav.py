#!/usr/bin/env python3
"""
Daily Navigator — Your Dimensional Decision Companion

A simple daily tool for multi-dimensional path navigation.
Point yourself in the right direction every morning (or whenever you need it).

USAGE:

    # First time setup
    python3 daily_nav.py init

    # Make a daily decision
    python3 daily_nav.py decide "I have three hours free this evening" "Work" "Study" "Rest"

    # Place a commitment forward in time
    python3 daily_nav.py stake "Complete the Dimensional Expansion Engine" "End of July" 0.95

    # Check your current state
    python3 daily_nav.py status

    # See your decision journal
    python3 daily_nav.py journal

    # Update your meaning vector
    python3 daily_nav.py set value "Sovereignty" 0.9
    python3 daily_nav.py set glyph "SEEK" "The seeking blade" 0.85
    python3 daily_nav.py set intent "Build sovereign AI tools"

    # Run the demo (no setup required)
    python3 daily_nav.py demo
"""

import sys
import os
import json
import argparse
from datetime import datetime
from pathlib import Path

# ── PATH SETUP ─────────────────────────────────────────────────────────────────
# Try to import dimensional_expansion if available
DIMENSIONAL_PATH = "/home/mab_ai/.openclaw/workspace/dimensional_expansion"
if os.path.exists(DIMENSIONAL_PATH):
    sys.path.insert(0, DIMENSIONAL_PATH)

try:
    from src import DimensionalEngine, MeaningVector, Glyph, conceptual_blend
    from src.temporal_stake import TemporalLedger, TemporalStake
    HAS_ENGINE = True
except ImportError:
    HAS_ENGINE = False
    # Fallback: define minimal stubs
    class Glyph:
        def __init__(self, name, meaning, energy=0.5):
            self.name = name
            self.meaning = meaning
            self.energy = energy
            self.propagated = 0

    class MeaningVector:
        def __init__(self):
            self.values = []
            self.glyphs = []
            self.intent = ""
            self.identity = ""
            self.choice_history = []
            self._config = {}

        def add_value(self, name, weight=0.5, reason=""):
            self.values.append(type('Value', (), {'name': name, 'weight': weight, 'reason': reason})())
            return self

        def add_glyph(self, glyph):
            self.glyphs.append(glyph)
            return self

        def set_intent(self, intent):
            self.intent = intent
            return self

        def set_identity(self, identity):
            self.identity = identity
            return self

        def log_choice(self, choice, situation, reasoning):
            self.choice_history.append({
                'choice': choice,
                'situation': situation,
                'reasoning': reasoning,
                'timestamp': datetime.now().isoformat()
            })
            return self

        def get_top_values(self, n=3):
            return sorted(self.values, key=lambda v: v.weight, reverse=True)[:n]

        def summary(self):
            lines = ["=== MEANING VECTOR ===", f"Intent: {self.intent or '(not set)'}", f"Values: {len(self.values)}", f"Glyphs: {len(self.glyphs)}"]
            return "\n".join(lines)

    class TemporalStake:
        def __init__(self, *a, **kw): pass

    class TemporalLedger:
        def __init__(self):
            self.stakes = []

        def stake(self, choice, target, weight=0.8, reasoning=""):
            s = TemporalStake()
            s.choice = choice
            s.target = target
            s.weight = weight
            s.reasoning = reasoning
            s.fulfilled = False
            s.created_at = datetime.now()
            self.stakes.append(s)
            return s

        def active_stakes(self):
            return [s for s in self.stakes if not s.fulfilled]

        def alignment_check(self, choice):
            return type('AR', (), {'is_aligned': True, 'alignment_score': 1.0, 'explanation': 'No stakes to check against', 'honored_stakes': [], 'conflicts': []})()

        def summary(self):
            active = self.active_stakes()
            return f"Temporal Ledger: {len(self.stakes)} total, {len(active)} active"

    class DimensionalEngine:
        def __init__(self):
            self.meaning_vector = None
            self.temporal_ledger = TemporalLedger()

        def set_meaning_vector(self, mv):
            self.meaning_vector = mv

        def decide(self, situation, base_options=None, stake_decision=False, stake_target="", stake_weight=0.8):
            if base_options is None:
                base_options = ["Option A", "Option B", "Option C"]
            top = base_options[0] if base_options else "Proceed"
            return type('DR', (), {
                'primary_choice': top,
                'secondary_choices': base_options[1:],
                'blended_options': [],
                'quantum_source': 'unknown',
                'quantum_hex': '00000000',
                'temporal_alignment': self.temporal_ledger.alignment_check(top),
                'explanation': f"Decision: {top}\n(Dimensional Engine not fully available)",
                'decision_dimension': 3,
            })()

    def conceptual_blend(situation, base_options, meaning):
        return type('BR', (), {'blended_options': [], 'bridges_found': {}, 'explanation': 'No blend available'})()

# ── CONFIG ─────────────────────────────────────────────────────────────────────
CONFIG_DIR = Path(os.environ.get("HERMES_HOME", "/home/mab_ai/.hermes"))
CONFIG_FILE = CONFIG_DIR / "daily_nav_config.json"
JOURNAL_FILE = CONFIG_DIR / "daily_nav_journal.json"
LEDGER_FILE = CONFIG_DIR / "daily_nav_ledger.json"


def load_config():
    """Load meaning vector and settings from config file."""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE) as f:
            data = json.load(f)
        mv = MeaningVector()
        for v in data.get('values', []):
            mv.add_value(v['name'], v['weight'], v.get('reason', ''))
        for g in data.get('glyphs', []):
            mv.add_glyph(Glyph(g['name'], g['meaning'], g.get('energy', 0.5)))
        mv.set_intent(data.get('intent', ''))
        mv.set_identity(data.get('identity', ''))
        # Restore choice history
        for entry in data.get('choice_history', []):
            mv.log_choice(entry['choice'], entry['situation'], entry['reasoning'])
        return mv, data.get('settings', {})
    return None, {}


def save_config(mv, settings):
    """Save meaning vector to config file."""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    data = {
        'values': [{'name': v.name, 'weight': v.weight, 'reason': getattr(v, 'reason', '')} for v in mv.values],
        'glyphs': [{'name': g.name, 'meaning': g.meaning, 'energy': g.energy} for g in mv.glyphs],
        'intent': mv.intent,
        'identity': mv.identity,
        'choice_history': mv.choice_history[-100:],  # keep last 100
        'settings': settings,
    }
    with open(CONFIG_FILE, 'w') as f:
        json.dump(data, f, indent=2)


def load_ledger():
    """Load temporal ledger from file."""
    ledger = TemporalLedger()
    if LEDGER_FILE.exists():
        try:
            with open(LEDGER_FILE) as f:
                stakes_data = json.load(f)
            for s_data in stakes_data:
                stake = ledger.stake(
                    choice=s_data['choice'],
                    target=s_data['target'],
                    weight=s_data.get('weight', 0.8),
                    reasoning=s_data.get('reasoning', ''),
                )
                stake.created_at = datetime.fromisoformat(s_data['created_at'])
                stake.fulfilled = s_data.get('fulfilled', False)
                stake.fulfilled_at = datetime.fromisoformat(s_data['fulfilled_at']) if s_data.get('fulfilled_at') else None
                stake.deadline = datetime.fromisoformat(s_data['deadline']) if s_data.get('deadline') else None
                stake.tags = s_data.get('tags', [])
                stake.partial_honors = s_data.get('partial_honors', [])
        except Exception:
            pass  # Return empty ledger on error
    return ledger


def save_ledger(ledger):
    """Save temporal ledger to file."""
    LEDGER_FILE.parent.mkdir(parents=True, exist_ok=True)
    stakes_data = []
    for s in ledger.stakes:
        stakes_data.append({
            'choice': s.choice,
            'target': s.target,
            'weight': s.weight,
            'reasoning': getattr(s, 'reasoning', ''),
            'created_at': s.created_at.isoformat() if hasattr(s.created_at, 'isoformat') else str(s.created_at),
            'fulfilled': s.fulfilled,
            'fulfilled_at': s.fulfilled_at.isoformat() if s.fulfilled_at else None,
            'deadline': s.deadline.isoformat() if s.deadline else None,
            'tags': getattr(s, 'tags', []),
            'partial_honors': getattr(s, 'partial_honors', []),
        })
    with open(LEDGER_FILE, 'w') as f:
        json.dump(stakes_data, f, indent=2)


def load_journal():
    """Load decision journal."""
    if JOURNAL_FILE.exists():
        with open(JOURNAL_FILE) as f:
            return json.load(f)
    return []


def save_journal(journal):
    """Save decision journal."""
    JOURNAL_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(JOURNAL_FILE, 'w') as f:
        json.dump(journal[-200:], f, indent=2)  # keep last 200 entries


# ── COMMANDS ───────────────────────────────────────────────────────────────────

def cmd_init(args):
    """Initialize the daily navigator with a guided setup."""
    print("\n=== DAILY NAVIGATOR — INITIALIZATION ===\n")
    print("This will set up your meaning vector — who you are, what you value, what you're building toward.")
    print("You can update any of this later with: daily_nav.py set <field> <value>\n")

    mv = MeaningVector()

    # Intent
    intent = input("Your intent (what you're building toward): ").strip()
    if intent:
        mv.set_intent(intent)

    # Identity
    identity = input("\nYour identity statement (who you are): ").strip()
    if identity:
        mv.set_identity(identity)

    # Values
    print("\n--- VALUES ---")
    print("What do you value? Enter name and weight (0.0–1.0). Press Enter on name to stop.")
    while True:
        name = input("  Value name: ").strip()
        if not name:
            break
        weight_str = input(f"  Weight for '{name}' (0.0–1.0, default 0.7): ").strip()
        try:
            weight = float(weight_str) if weight_str else 0.7
        except ValueError:
            weight = 0.7
        mv.add_value(name, weight)
        print(f"  Added: {name} ({weight:.0%})")

    # Glyphs
    print("\n--- GLYPHS ---")
    print("Any symbols, archetypes, or 'glyphs' that represent modes you operate in?")
    print("Enter name, meaning, and energy. Press Enter on name to stop.")
    while True:
        name = input("  Glyph name: ").strip()
        if not name:
            break
        meaning = input(f"  Meaning of '{name}': ").strip()
        energy_str = input(f"  Energy for '{name}' (0.0–1.0, default 0.6): ").strip()
        try:
            energy = float(energy_str) if energy_str else 0.6
        except ValueError:
            energy = 0.6
        mv.add_glyph(Glyph(name, meaning, energy))
        print(f"  Added: {name} — {meaning} (energy {energy:.0%})")

    # Save
    save_config(mv, {})
    print(f"\n✓ Meaning vector saved to {CONFIG_FILE}")
    print("\nRun 'python3 daily_nav.py status' to see your current state.")
    print("Run 'python3 daily_nav.py decide <situation> <option1> <option2> ...' to make a decision.\n")


def cmd_decide(args):
    """Make a dimensional decision."""
    mv, settings = load_config()
    if mv is None:
        print("Not initialized. Run: python3 daily_nav.py init")
        return

    ledger = load_ledger()

    # Parse situation and options from args
    situation = args.situation if args.situation else input("What's your situation? ").strip()
    if not situation:
        print("No situation provided. Usage: daily_nav.py decide <situation> [option1] [option2] ...")
        return

    base_options = args.options if args.options else []
    if not base_options:
        print("No options provided. Usage: daily_nav.py decide <situation> [option1] [option2] ...")
        return

    # Quick check: did they forget to put options?
    # If situation contains what looks like an option, treat first arg as situation
    # (already handled by argparse)

    # Run engine
    engine = DimensionalEngine()
    engine.set_meaning_vector(mv)
    engine.temporal_ledger = ledger

    stake_decision = args.stake if args.stake else False
    stake_target = args.stake_target if args.stake_target else ""

    result = engine.decide(
        situation=situation,
        base_options=base_options,
        stake_decision=stake_decision,
        stake_target=stake_target,
        stake_weight=args.stake_weight if args.stake_weight else 0.8,
    )

    # Print decision
    print("\n" + "=" * 50)
    print("DIMENSIONAL DECISION")
    print("=" * 50)
    print(f"\n  Situation: {situation}")
    print(f"\n  Options considered: {', '.join(base_options)}")
    print(f"\n  ▸ PRIMARY CHOICE: {result.primary_choice}")
    if result.secondary_choices:
        print(f"\n  Other paths:")
        for i, s in enumerate(result.secondary_choices[:3], 1):
            print(f"    {i}. {s}")
    print(f"\n  Temporal alignment: {result.temporal_alignment.alignment_score:.0%}")
    print(f"  Decision dimension: D{result.decision_dimension}")
    print(f"  Quantum source: {result.quantum_source}")

    # Parse and display explanation
    print("\n" + "-" * 50)
    print("PROCESS:")
    for line in result.explanation.split('\n'):
        if line.strip() and not line.startswith('===') and not line.startswith('---'):
            print(f"  {line.strip()}")
    print("-" * 50)

    # Log to journal
    journal = load_journal()
    journal.append({
        'timestamp': datetime.now().isoformat(),
        'situation': situation,
        'options': base_options,
        'choice': result.primary_choice,
        'secondary': result.secondary_choices,
        'alignment': result.temporal_alignment.alignment_score,
        'quantum_source': result.quantum_source,
        'dimension': result.decision_dimension,
    })
    save_journal(journal)

    # Save updated ledger
    save_ledger(ledger)

    print(f"\n  Logged to journal. ({len(journal)} total entries)")
    print("=" * 50)


def cmd_stake(args):
    """Place a temporal stake (commitment forward in time)."""
    ledger = load_ledger()
    mv, _ = load_config()

    choice = args.choice if args.choice else input("What are you committing to? ").strip()
    target = args.target if args.target else input("What are you staking toward? ").strip()

    if not choice or not target:
        print("Usage: daily_nav.py stake <choice> <target> [weight] [reasoning]")
        return

    weight = args.weight if args.weight else 0.8
    reasoning = args.reasoning if args.reasoning else ""

    stake = ledger.stake(choice=choice, target=target, weight=weight, reasoning=reasoning)
    save_ledger(ledger)

    print(f"\n✓ Stake placed:")
    print(f"  Choice: {choice}")
    print(f"  Target: {target}")
    print(f"  Weight: {weight:.0%}")
    if reasoning:
        print(f"  Reasoning: {reasoning}")
    print(f"\n  Active stakes: {len(ledger.active_stakes())}")


def cmd_status(args):
    """Show current meaning vector and temporal ledger state."""
    mv, settings = load_config()
    ledger = load_ledger()

    if mv is None:
        print("Not initialized. Run: python3 daily_nav.py init")
        return

    print("\n" + "=" * 50)
    print("DAILY NAVIGATOR STATUS")
    print("=" * 50)

    # Meaning Vector
    print("\n[MEANING VECTOR]")
    if mv.intent:
        print(f"  Intent: {mv.intent}")
    else:
        print("  Intent: (not set — run: daily_nav.py set intent <your intent>)")

    if mv.values:
        print(f"\n  Top Values:")
        for v in mv.get_top_values(5):
            bar = "█" * int(v.weight * 10) + "░" * (10 - int(v.weight * 10))
            print(f"    {bar} {v.name} ({v.weight:.0%})")
    else:
        print("  Values: (none set)")

    if mv.glyphs:
        print(f"\n  Active Glyphs:")
        for g in mv.glyphs:
            bar = "█" * int(g.energy * 10) + "░" * (10 - int(g.energy * 10))
            print(f"    {bar} {g.name} — {g.meaning} (energy {g.energy:.0%})")
    else:
        print("  Glyphs: (none set)")

    # Temporal Ledger
    print("\n[TEMPORAL LEDGER]")
    active = ledger.active_stakes()
    print(f"  Total stakes: {len(ledger.stakes)}")
    print(f"  Active: {len(active)}")
    print(f"  Fulfilled: {len(ledger.stakes) - len(active)}")

    if active:
        print(f"\n  Active Commitments:")
        for s in active[:5]:
            print(f"    • {s.choice}")
            print(f"      Target: {s.target} (weight {s.weight:.0%})")
    else:
        print("  No active commitments. Use: daily_nav.py stake <choice> <target>")

    # Recent Journal
    journal = load_journal()
    if journal:
        print(f"\n[JOURNAL] ({len(journal)} total entries)")
        for entry in journal[-3:]:
            ts = datetime.fromisoformat(entry['timestamp']).strftime("%Y-%m-%d %H:%M")
            print(f"  {ts} — {entry['choice']}")

    print("\n" + "=" * 50)


def cmd_journal(args):
    """Show the decision journal."""
    journal = load_journal()

    if not journal:
        print("No journal entries yet. Make a decision first: daily_nav.py decide ...")
        return

    print(f"\n=== DECISION JOURNAL ({len(journal)} entries) ===\n")
    for entry in reversed(journal[-20:]):  # show last 20
        ts = datetime.fromisoformat(entry['timestamp']).strftime("%Y-%m-%d %H:%M")
        print(f"  [{ts}]")
        print(f"    Situation: {entry['situation']}")
        print(f"    Chose: {entry['choice']}")
        print(f"    Options: {', '.join(entry['options'])}")
        print(f"    Alignment: {entry['alignment']:.0%} | D{entry['dimension']} | {entry['quantum_source']}")
        print()


def cmd_set(args):
    """Update the meaning vector."""
    mv, settings = load_config()
    if mv is None:
        print("Not initialized. Run: python3 daily_nav.py init")
        return

    field = args.field.lower()
    name = args.name.strip() if args.name else ""
    value = args.value.strip() if args.value else ""

    if field == "intent":
        mv.set_intent(value)
        print(f"✓ Intent set: {value}")

    elif field == "identity":
        mv.set_identity(value)
        print(f"✓ Identity set: {value}")

    elif field == "value":
        if not name:
            print("Usage: daily_nav.py set value <name> <weight>")
            return
        try:
            weight = float(value) if value else 0.7
        except ValueError:
            weight = 0.7
        # Check if value already exists
        existing = [v for v in mv.values if v.name.lower() == name.lower()]
        if existing:
            existing[0].weight = weight
            print(f"✓ Updated value: {name} ({weight:.0%})")
        else:
            mv.add_value(name, weight)
            print(f"✓ Added value: {name} ({weight:.0%})")

    elif field == "glyph":
        if not name:
            print("Usage: daily_nav.py set glyph <name> <meaning> [energy]")
            return
        meaning = value
        energy_str = args.extra.strip() if args.extra else "0.6"
        try:
            energy = float(energy_str)
        except ValueError:
            energy = 0.6
        existing = [g for g in mv.glyphs if g.name.lower() == name.lower()]
        if existing:
            existing[0].meaning = meaning
            existing[0].energy = energy
            print(f"✓ Updated glyph: {name} — {meaning} (energy {energy:.0%})")
        else:
            mv.add_glyph(Glyph(name, meaning, energy))
            print(f"✓ Added glyph: {name} — {meaning} (energy {energy:.0%})")

    else:
        print(f"Unknown field: {field}")
        print("Valid fields: intent, identity, value, glyph")
        return

    save_config(mv, settings)


def cmd_demo(args):
    """Run a demo of the system (no setup required)."""
    print("\n=== DAILY NAVIGATOR — DEMO ===\n")

    # Set up a demo meaning vector
    mv = MeaningVector()
    mv.add_value("Sovereignty", weight=0.9)
    mv.add_value("Creative expression", weight=0.7)
    mv.add_value("Truth and intellectual honesty", weight=0.85)
    mv.add_value("Building things that last", weight=0.75)
    mv.add_glyph(Glyph("SEEK", "The seeking blade — curiosity in motion", energy=0.85))
    mv.add_glyph(Glyph("BUILD", "Construction — making things that last", energy=0.75))
    mv.add_glyph(Glyph("HOLD", "Steadfastness — not folding under pressure", energy=0.6))
    mv.set_intent("Build sovereign AI tools that expand human agency")

    # Demo temporal ledger
    ledger = TemporalLedger()
    ledger.stake(
        choice="Build the Dimensional Expansion Engine",
        target="First working prototype",
        weight=0.95,
        reasoning="Core project of the summer"
    )
    ledger.stake(
        choice="Maintain Bitcoin infrastructure",
        target="Keep services running",
        weight=0.8,
        reasoning="Sovereignty requires maintained systems"
    )

    engine = DimensionalEngine()
    engine.set_meaning_vector(mv)
    engine.temporal_ledger = ledger

    print("Meaning Vector: SET")
    print(f"  Intent: {mv.intent}")
    print(f"  Values: {[v.name for v in mv.values]}")
    print(f"  Glyphs: {[g.name for g in mv.glyphs]}")
    print(f"\nTemporal Ledger: {len(ledger.stakes)} stakes placed")
    print()

    # Demo decision 1
    print("-" * 50)
    print("DECISION 1: Evening time allocation")
    print("-" * 50)
    result1 = engine.decide(
        situation="I have three hours free this evening and several projects I could work on",
        base_options=["Work on Bitcoin-Seconds", "Study calculus III", "Rest and recover"],
    )
    print(f"\n  ▸ {result1.primary_choice}")
    print(f"  Alignment: {result1.temporal_alignment.alignment_score:.0%}")
    print(f"  Options generated: {len(result1.blended_options)}")

    # Demo decision 2
    print("\n" + "-" * 50)
    print("DECISION 2: A conflicting choice")
    print("-" * 50)
    result2 = engine.decide(
        situation="A friend invites me to a social event that will take most of the day",
        base_options=["Go to the social event", "Stay home and work", "Offer to meet later in the week"],
    )
    print(f"\n  ▸ {result2.primary_choice}")
    print(f"  Alignment: {result2.temporal_alignment.alignment_score:.0%}")
    print(f"  Alignment explanation: {result2.temporal_alignment.explanation}")

    # Ledger summary
    print("\n" + "-" * 50)
    print("UPDATED TEMPORAL LEDGER:")
    print("-" * 50)
    active = ledger.active_stakes()
    print(f"Active stakes: {len(active)}")
    for s in active:
        print(f"  • {s.choice} → {s.target} ({s.weight:.0%})")

    print("\n" + "=" * 50)


# ── MAIN ───────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Daily Navigator — Multi-dimensional path navigation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 daily_nav.py init              # First-time setup
  python3 daily_nav.py decide "I have three hours free" "Work" "Study" "Rest"
  python3 daily_nav.py stake "Finish project X" "End of week" 0.9
  python3 daily_nav.py status            # See current state
  python3 daily_nav.py journal           # See past decisions
  python3 daily_nav.py set value Sovereignty 0.9
  python3 daily_nav.py set glyph SEEK "The seeking blade" 0.85
  python3 daily_nav.py demo              # Run demo (no setup needed)
        """
    )

    sub = parser.add_subparsers(dest='cmd')

    # init
    sub.add_parser('init', help='Initialize the daily navigator (guided setup)')

    # decide
    decide_parser = sub.add_parser('decide', help='Make a dimensional decision')
    decide_parser.add_argument('situation', nargs='?', help='The current situation')
    decide_parser.add_argument('options', nargs='*', help='Options to consider')
    decide_parser.add_argument('--stake', action='store_true', help='Stake this choice forward in time')
    decide_parser.add_argument('--stake-target', default='', help='What you are staking toward')
    decide_parser.add_argument('--stake-weight', type=float, default=0.8, help='Stake weight (0.0–1.0)')

    # stake
    stake_parser = sub.add_parser('stake', help='Place a temporal stake (commitment)')
    stake_parser.add_argument('choice', nargs='?', help='What you are committing to')
    stake_parser.add_argument('target', nargs='?', help='What you are staking toward')
    stake_parser.add_argument('weight', type=float, nargs='?', default=0.8, help='Weight (0.0–1.0)')
    stake_parser.add_argument('reasoning', nargs='?', default='', help='Why you are committing')

    # status
    sub.add_parser('status', help='Show current meaning vector and ledger state')

    # journal
    sub.add_parser('journal', help='Show decision journal')

    # set
    set_parser = sub.add_parser('set', help='Update the meaning vector')
    set_parser.add_argument('field', help='Field to update: intent, identity, value, glyph')
    set_parser.add_argument('name', nargs='?', default='', help='Name (for value/glyph)')
    set_parser.add_argument('value', nargs='?', default='', help='Value or meaning')
    set_parser.add_argument('extra', nargs='?', default='', help='Extra arg (energy for glyph)')

    # demo
    sub.add_parser('demo', help='Run demo (no setup required)')

    args = parser.parse_args()

    if args.cmd == 'init':
        cmd_init(args)
    elif args.cmd == 'decide':
        cmd_decide(args)
    elif args.cmd == 'stake':
        cmd_stake(args)
    elif args.cmd == 'status':
        cmd_status(args)
    elif args.cmd == 'journal':
        cmd_journal(args)
    elif args.cmd == 'set':
        cmd_set(args)
    elif args.cmd == 'demo':
        cmd_demo(args)
    else:
        # Default: show status
        if os.path.exists(CONFIG_FILE):
            cmd_status(args)
        else:
            print("Daily Navigator not initialized. Run: python3 daily_nav.py init")
            print("Or try: python3 daily_nav.py demo (no setup needed)")


if __name__ == "__main__":
    main()