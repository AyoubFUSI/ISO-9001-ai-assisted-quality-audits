"""Generate one synthetic audit draft using an authenticated provider CLI."""

import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from audit_demo import evaluate, load_json

ROOT = Path(__file__).resolve().parent
COMMANDS = {
    "claude": ["--print", "--output-format", "text", "--tools", "",
               "--strict-mcp-config", "--no-session-persistence"],
    "codex": ["exec", "--ephemeral", "--skip-git-repo-check",
              "--sandbox", "read-only", "-"],
    "gemini": ["--prompt", "Follow the supplied skill and return only draft JSON.",
               "--approval-mode", "plan", "--output-format", "text"],
}


def generate(provider, packet):
    executable = next(
        (path for suffix in (".exe", ".cmd", "") if (path := shutil.which(provider + suffix))),
        None,
    )
    if executable is None:
        raise RuntimeError(f"Install and authenticate the {provider} CLI first.")
    skill = (ROOT / "skills/audit-evidence-drafting/SKILL.md").read_text(encoding="utf-8")
    prompt = (
        "Draft from the fictional data only. Return only draft JSON. "
        "No tool calls or file operations are required.\n\n"
        + skill + "\nSynthetic packet:\n" + json.dumps(packet, indent=2)
    )
    with tempfile.TemporaryDirectory(prefix="audit-draft-") as workdir:
        result = subprocess.run(
            [executable, *COMMANDS[provider]],
            input=prompt, capture_output=True, encoding="utf-8",
            errors="replace", timeout=120, cwd=workdir,
        )
    if result.returncode:
        raise RuntimeError(f"{provider} exited with code {result.returncode}. Check its sign-in and configuration.")
    response = result.stdout.strip()
    fenced = re.fullmatch(r"```(?:json)?[ \t]*\r?\n(.*?)\r?\n```", response, re.DOTALL)
    try:
        return json.loads(fenced[1] if fenced else response)
    except ValueError as error:
        raise RuntimeError(f"{provider} did not return valid draft JSON.") from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provider", choices=COMMANDS)
    parser.add_argument("--out", type=Path, required=True, help="New draft JSON file")
    args = parser.parse_args()
    if args.out.exists() or not args.out.parent.is_dir():
        parser.error("Choose a new file in an existing directory.")
    try:
        packet = load_json(ROOT / "examples/packet.json")
        draft = generate(args.provider, packet)
        verdict = evaluate(packet, draft)
        if verdict["status"] == "AWAITING_REVIEW":
            with args.out.open("x", encoding="utf-8") as file:
                json.dump(draft, file, ensure_ascii=False, indent=2)
                file.write("\n")
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        parser.error(str(error))

    print(json.dumps(verdict, indent=2))
    return 0 if verdict["status"] == "AWAITING_REVIEW" else 1


if __name__ == "__main__":
    raise SystemExit(main())
