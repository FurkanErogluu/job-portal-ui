
import json
import os
import subprocess
import sys

# Claude Code'un gönderdiği oturum verileri
try:
    data = json.load(sys.stdin)
except (ValueError, TypeError):
    sys.exit(0)

workspace = data.get("workspace") or {}
cwd = workspace.get("current_dir") or os.getcwd()

model = (data.get("model") or {}).get("display_name") or "Claude"
project = os.path.basename(os.path.normpath(cwd))

# Git bilgilerini öğren
def git(*args):
    try:
        result = subprocess.run(
            ["git", "-C", cwd, *args],
            capture_output=True,
            text=True,
            timeout=2
        )
        return result.stdout.strip() if result.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""

branch = git("branch", "--show-current") or git("rev-parse", "--short", "HEAD") or "No Git"
modified = git("status", "--porcelain")
if modified:
    branch += " *"

# Context kullanım yüzdesi
context = data.get("context_window") or {}
used = context.get("used_percentage")

if used is not None:
    pct = max(0, min(100, round(float(used))))
    filled = round(pct / 10)
    progress = "#" * filled + "-" * (10 - filled)
    context_text = f"Context [{progress}] {pct}%"
else:
    context_text = "Context: --"

# Tahmini oturum maliyeti
cost = (data.get("cost") or {}).get("total_cost_usd")
cost_text = f"Est. cost: ${cost:.2f}" if isinstance(cost, (int, float)) else "Est. cost: --"

# Opsiyonel 5 saatlik kullanım limiti
limits = data.get("rate_limits") or {}
five_hour = (limits.get("five_hour") or {}).get("used_percentage")
limit_text = f"5h: {five_hour:.0f}%" if isinstance(five_hour, (int, float)) else ""

# Worktree varsa göster
worktree = workspace.get("git_worktree") or (data.get("worktree") or {}).get("name")
worktree_text = f" | WT: {worktree}" if worktree else ""

# Status Line çıktısı
print(f"{model} | {project} | Git: {branch}{worktree_text}")

details = [context_text, cost_text]
if limit_text:
    details.append(limit_text)

print(" | ".join(details))
