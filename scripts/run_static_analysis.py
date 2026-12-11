from pathlib import Path
from shlex import join
from subprocess import PIPE, STDOUT, run
import sys

CHECKS = (
    ("Black", ("black", "--check", "--diff", "src", "tests")),
    ("Flake8", ("flake8", "src", "--extend-ignore=CCR001")),
    (
        "Когнитивная сложность",
        ("flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"),
    ),
    ("Pyrefly", ("pyrefly", "check", "--config", "pyrefly.toml")),
    ("Vulture", ("vulture", "src", "vulture_whitelist.py")),
    ("Bandit", ("bandit", "-r", "src")),
    ("pytest", ("pytest", "-q")),
)
ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "static-analysis-report.md"


def main() -> int:
    results = []
    for title, arguments in CHECKS:
        command = [sys.executable, "-m", *arguments]
        print(f">>> python -m {join(arguments)}", flush=True)
        result = run(
            command, cwd=ROOT, stdout=PIPE, stderr=STDOUT, text=True, check=False
        )
        print(result.stdout, end="", flush=True)
        results.append((title, arguments, result))

    sections = [
        "# Результаты проверок",
        "",
        "| Проверка | Код возврата |",
        "| --- | ---: |",
    ]
    sections.extend(
        f"| {title} | {result.returncode} |" for title, _, result in results
    )
    for title, arguments, result in results:
        output = result.stdout.rstrip() or "(без вывода)"
        sections.extend(["", f"## {title}", "", f"`python -m {join(arguments)}`", ""])
        sections.extend(["````text", output, "````"])

    REPORT.write_text("\n".join(sections) + "\n", encoding="utf-8")
    return int(any(result.returncode for _, _, result in results))


if __name__ == "__main__":
    sys.exit(main())
