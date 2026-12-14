#!/usr/bin/env bash
# Idempotent, project-local bootstrap for the 2D Video Gemini skill.
set -u
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROJECT_DIR="${GEMINI_2DVIDEO_PROJECT_DIR:-$PWD/2dvideo-studio}"
mkdir -p "$PROJECT_DIR"
cd "$PROJECT_DIR"

log_dir="$PROJECT_DIR/production"
mkdir -p "$log_dir" "$PROJECT_DIR/tools" "$PROJECT_DIR/references"
status=0
have() { command -v "$1" >/dev/null 2>&1; }
version_of() { if have "$1"; then "$@" --version 2>&1 | head -n 1; else printf 'NOT FOUND'; fi; }

{
  echo "# 2D Video Studio Environment"
  echo
  echo "- Setup timestamp: $(date -u +%Y-%m-%dT%H:%M:%SZ 2>/dev/null || echo unknown)"
  echo "- OS: $(uname -a 2>/dev/null || echo unknown)"
  echo "- Python: $(version_of python3)"
  echo "- Node: $(version_of node)"
  echo "- npm: $(version_of npm)"
  echo "- Git: $(version_of git)"
  echo "- FFmpeg: $(version_of ffmpeg)"
  echo "- ffprobe: $(version_of ffprobe)"
  echo "- Disk: $(df -h . 2>/dev/null | tail -n 1 || echo unknown)"
  echo
} > "$log_dir/environment.md"

# Scaffold only missing files; init_studio is used only for a new project.
if [ ! -f "$PROJECT_DIR/package.json" ] || [ ! -f "$PROJECT_DIR/src/index.ts" ]; then
  if have python3; then
    python3 "$SKILL_DIR/scripts/init_studio.py" "$PROJECT_DIR" >> "$log_dir/bootstrap.log" 2>&1 || status=1
  else
    echo "Python 3 unavailable; cannot scaffold Remotion project." >> "$log_dir/environment.md"
    status=1
  fi
fi

# Keep helpers and references available within the project.
cp -n "$SKILL_DIR/scripts/build_audio_and_srt.py" "$PROJECT_DIR/tools/" 2>/dev/null || true
cp -n "$SKILL_DIR/scripts/make_rms.py" "$PROJECT_DIR/tools/" 2>/dev/null || true
cp -n "$SKILL_DIR/references/VISUAL_DIRECTION.md" "$PROJECT_DIR/references/" 2>/dev/null || true
cp -n "$SKILL_DIR/references/ANIMATION_QA.md" "$PROJECT_DIR/references/" 2>/dev/null || true

# Install project-local JS dependencies, never globally.
if have node && have npm && [ -f package.json ]; then
  if [ ! -d node_modules ]; then
    npm install --no-audit --no-fund >> "$log_dir/bootstrap.log" 2>&1 || status=1
  fi
else
  echo "Node.js/npm unavailable; Remotion dependencies were not installed." >> "$log_dir/environment.md"
  status=1
fi

# Install Python helpers in the current user environment only when missing.
if have python3; then
  python3 - <<'PY' >> "$log_dir/bootstrap.log" 2>&1
import importlib.util, subprocess, sys
missing=[p for p in ("pydub","numpy") if importlib.util.find_spec(p) is None]
if missing:
    subprocess.check_call([sys.executable,"-m","pip","install","--user",*missing])
PY
  [ $? -eq 0 ] || echo "Python helper dependencies unavailable or pip install failed." >> "$log_dir/environment.md"
fi

# Reuse system Devanagari fonts when present. Never silently substitute broken glyphs.
mkdir -p public/fonts
for f in NotoSansDevanagari-Regular.ttf NotoSansDevanagari-Bold.ttf NotoSerifDevanagari-Bold.ttf; do
  if [ ! -f "public/fonts/$f" ]; then
    for d in /usr/share/fonts/truetype/noto /usr/share/fonts/opentype/noto /usr/share/fonts/truetype/; do
      if [ -f "$d/$f" ]; then cp "$d/$f" public/fonts/; break; fi
    done
  fi
done
if ! find public/fonts -type f \( -iname '*Devanagari*.ttf' -o -iname '*Hind*.ttf' -o -iname '*Mukta*.ttf' \) | grep -q .; then
  echo "No local Devanagari font detected. Skill must fetch a properly licensed font if network is enabled, otherwise use verified browser/system fallback and report limitation." >> "$log_dir/environment.md"
fi

# Ask Remotion to provision its browser runtime if supported by installed CLI.
if [ -x node_modules/.bin/remotion ]; then
  npx remotion browser ensure >> "$log_dir/bootstrap.log" 2>&1 || echo "Remotion browser provisioning unavailable; use available browser runtime." >> "$log_dir/environment.md"
fi

python3 - <<'PY' 2>/dev/null || true
import json, os, platform, shutil, subprocess, time
p="production/setup-state.json"
def ver(cmd):
    if not shutil.which(cmd[0]): return None
    try: return subprocess.check_output(cmd,stderr=subprocess.STDOUT,text=True).splitlines()[0]
    except Exception: return "present; version unavailable"
data={"setup_completed_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),
      "os":platform.platform(),
      "tools":{k:ver(v) for k,v in {
       "python":["python3","--version"],"node":["node","--version"],"npm":["npm","--version"],
       "git":["git","--version"],"ffmpeg":["ffmpeg","-version"],"ffprobe":["ffprobe","-version"]}.items()},
      "node_modules_present":os.path.isdir("node_modules"),
      "fonts":os.listdir("public/fonts") if os.path.isdir("public/fonts") else []}
os.makedirs("production",exist_ok=True)
with open(p,"w") as f: json.dump(data,f,indent=2)
PY

echo "2D Video Studio bootstrap finished. Review production/environment.md and production/setup-state.json."
exit "$status"
