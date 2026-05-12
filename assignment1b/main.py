"""
Plugin app CLI.

Usage:
    python main.py            # interactive menu
    python main.py list       # list plugins
    python main.py run NAME   # run a plugin by name
"""

from __future__ import annotations

import sys

from plugin_loader import Plugin, discover_plugins


def print_plugins(plugins: dict[str, Plugin]) -> None:
    if not plugins:
        print("No plugins found.")
        return
    print("Available plugins:")
    width = max(len(p.name) for p in plugins.values())
    for plugin in plugins.values():
        print(f"  {plugin.name.ljust(width)}  -  {plugin.description}")


def run_plugin(plugins: dict[str, Plugin], name: str) -> None:
    plugin = plugins.get(name.lower())
    if plugin is None:
        print(f"Plugin '{name}' not found.")
        return
    print(f"--- Running '{plugin.name}' ---")
    plugin.run()
    print(f"--- Finished '{plugin.name}' ---")


def interactive(plugins: dict[str, Plugin]) -> None:
    while True:
        print("\nPlugin App")
        print("  1) List plugins")
        print("  2) Run a plugin")
        print("  3) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            print_plugins(plugins)
        elif choice == "2":
            name = input("Plugin name: ").strip()
            run_plugin(plugins, name)
        elif choice == "3":
            print("Goodbye.")
            return
        else:
            print("Invalid choice.")


def main(argv: list[str]) -> int:
    plugins = discover_plugins()

    if len(argv) == 1:
        interactive(plugins)
        return 0

    cmd = argv[1].lower()
    if cmd == "list":
        print_plugins(plugins)
        return 0
    if cmd == "run":
        if len(argv) < 3:
            print("Usage: python main.py run <plugin-name>")
            return 1
        run_plugin(plugins, argv[2])
        return 0

    print(f"Unknown command: {cmd}")
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
