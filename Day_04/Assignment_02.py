# Day 04 - Assignment 02: Ollama CLI Exploration
# Reference guide and local status checker for essential Ollama CLI commands.

import subprocess


OLLAMA_COMMANDS = [
    ("ollama --version", "Check installed Ollama version"),
    ("ollama serve", "Start Ollama server (default port 11434)"),
    ("ollama list", "List downloaded local models"),
    ("ollama pull <model-name>", "Download a model (e.g., ollama pull llama3)"),
    ("ollama run <model-name>", "Run a model interactively (auto-downloads if missing)"),
    ("ollama show <model-name>", "Show model details and parameters"),
    ("ollama ps", "Show currently running models in memory"),
    ("ollama stop <model-name>", "Stop a running model"),
    ("ollama rm <model-name>", "Delete a downloaded model from disk"),
]


def run_safe(cmd_list):
    """Run an Ollama CLI command safely without failing if Ollama is not installed."""
    try:
        result = subprocess.run(cmd_list, capture_output=True, text=True, timeout=10)
        return result.returncode, result.stdout.strip(), result.stderr.strip()
    except FileNotFoundError:
        return -1, "", "Ollama CLI is not installed or not in PATH."
    except Exception as err:
        return -1, "", str(err)


def main():
    print("=== Ollama CLI Commands Reference ===")
    for cmd, desc in OLLAMA_COMMANDS:
        print(f"  {cmd:<28} : {desc}")

    print("\n=== Checking Local Ollama Status ===")
    for cmd_args in [["ollama", "--version"], ["ollama", "list"], ["ollama", "ps"]]:
        code, out, err = run_safe(cmd_args)
        print(f"\n> {' '.join(cmd_args)}")
        if code == 0:
            print(out if out else "(no output)")
        else:
            print("Note:", err)


if __name__ == "__main__":
    main()
