from calendar import month
from datetime import datetime
from pathlib import Path

import shell_commands


def GetAndSeperateCommandAndOption() -> tuple[str,str|None]:
	command: str
	option_or_flag: str|None
	text: str = input("\n~> ")
	try:
		command, option_or_flag = text.split(None, 1)
		return command, option_or_flag
	except ValueError:
		command = text.split(None, 1)[0]
		option_or_flag = None
		return command, option_or_flag

HELP_TEXT = """
NOTE: all file paths are relative not absalute
Available commands:
	ls [flags]        List directory contents (-a, -r)
	cd <path>         Change directory (. for parent)
	touch <name>      Create a file
	rm <name>         Remove a file
	mkdir <name>      Create a directory
	rmdir <name>      Remove an empty directory
	echo <text>       Print text (or: echo text | file)
	cat <file>        Show file contents
	pwd               Print working directory
	whoami            Print current user
	clear             Clear the screen
	exit              Exit the shell
	help              Show this help message
	date              Show current date and time
	cal               Show current month calendar
"""

def main():
	cwd = Path.home()
	while True:
		command, option_or_flag = GetAndSeperateCommandAndOption()
		match command:
			case "ls": print(shell_commands.ls(cwd, option_or_flag))
			case "cd": cwd = shell_commands.cd(cwd, option_or_flag)
			case "touch": print(shell_commands.touch(cwd, option_or_flag))
			case "rm": print(shell_commands.rm(cwd, option_or_flag))
			case "mkdir": print(shell_commands.mkdir(cwd, option_or_flag))
			case "rmdir": print(shell_commands.rmdir(cwd, option_or_flag))
			case "echo": print(shell_commands.echo(cwd, option_or_flag))
			case "cat": print(shell_commands.cat(cwd, option_or_flag))
			case "pwd": print(shell_commands.pwd(cwd))
			case "whoami": print(shell_commands.whoami())
			case "help": print(HELP_TEXT)
			case "date": print(datetime.now().strftime("%a %b %d %H:%M:%S %Z %Y").strip())
			case "cal": print(month(datetime.now().year, datetime.now().month))
			case "editor": print(shell_commands.editor(cwd, option_or_flag))
			case "clear": shell_commands.clear()
			case "exit": break
			case _: print("Invalid command. Please try again.")
	print("bye bye")

if __name__ == "__main__":
    main()
