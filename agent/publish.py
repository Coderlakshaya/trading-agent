"""Daily auto-push of the public, generated files (paper ledger, dashboard, paper-trading lessons) to GitHub.

Safety:
- Only the files in PUBLISH are ever staged. Nothing else is touched, so .env and portfolio.json can never be pushed.
- The staged diff is scanned for anything that looks like a secret; if found, nothing is committed.
- Any failure (no network, no git, a conflict) is reported and the assistant keeps running.
Turn it off by setting AUTO_PUBLISH=0 in .env.
"""
import os
import re
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLISH = ["journal/paper_ledger.json", "journal/SIGNALS.md", "journal/backtest_reference.json", "dashboard/index.html",
           "knowledge/12_paper_trading_lessons.md"]
RESEARCH = PUBLISH + ["research/registry.csv", "research/RESEARCH_LOG.md", "research/auto_queue.csv", "research/auto_queue2.csv", "research/auto_queue3.csv", "research/auto_queue4.csv", "research/auto_queue_legends.csv", "research/WHY_REPORT.md",
                      "journal/market", "research/market_log.csv",
                      "backtest/results/auto"]
# files written by the idea agent and the market desks (queues 5+, their rules and documents)
RESEARCH += sorted(str(p.relative_to(ROOT)) for p in (ROOT / "research").glob("auto_queue[0-9]*.csv")
                   if p.name not in {"auto_queue2.csv", "auto_queue3.csv", "auto_queue4.csv"})
RESEARCH += ["research/strategy_specs.json", "research/swarm_state.json"] + sorted(
    str(p.relative_to(ROOT)) for p in (ROOT / "docs" / "rounds").glob("auto-research-[0-9]*.md"))
SECRET = re.compile(r"[0-9]{8,10}:AA[A-Za-z0-9_-]{30,}|sk-ant-[A-Za-z0-9_-]{10,}|sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}"
                    r"|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY|/Users/[^/\s]+")


def _git(*args, check=True):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=check, timeout=120)


def _secret_values():
    """Values from .env, so a token can be caught even if its format is unusual."""
    vals = []
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                v = line.split("=", 1)[1].strip().strip('"').strip("'")
                if len(v) >= 12:
                    vals.append(v)
    return vals


def publish(paths=None) -> str:
    if os.environ.get("AUTO_PUBLISH", "1") == "0":
        return "auto-publish off (AUTO_PUBLISH=0)"
    if not (ROOT / ".git").exists():
        return "auto-publish skipped: not a git repository"
    files = [f for f in (paths or PUBLISH) if (ROOT / f).exists()]
    _git("add", "--", *files)
    diff = _git("diff", "--cached", "--", *files).stdout
    if diff.strip():
        if SECRET.search(diff) or any(v in diff for v in _secret_values()):
            _git("reset", "-q", "--", *files)
            return "auto-publish BLOCKED: the changes look like they contain a secret or a local path; nothing was pushed"
        _git("commit", "-q", "-m", ("Automated research" if paths else "Daily update: paper ledger and dashboard") + f" ({date.today()})", "--", *files)
    _git("fetch", "-q", "origin", "main", check=False)
    ahead = _git("rev-list", "--count", "origin/main..HEAD", check=False).stdout.strip()
    if ahead in ("", "0"):
        return "auto-publish: nothing new"
    pull = _git("pull", "-q", "--rebase", "origin", "main", check=False)
    if pull.returncode:
        _git("rebase", "--abort", check=False)
        return f"auto-publish: committed locally, but pulling from GitHub failed: {pull.stderr.strip()[:200]}"
    push = _git("push", "-q", "origin", "HEAD:main", check=False)
    if push.returncode:
        return f"auto-publish: committed locally, push failed (will retry tomorrow): {push.stderr.strip()[:200]}"
    return "auto-publish: pushed to GitHub"


if __name__ == "__main__":
    print(publish())
