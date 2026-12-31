from calendar import month
from datetime import datetime
from pathlib import Path

import shell_commands


def GetAndSeperateCommandAndOption() -> tuple[str,str|None]:
	local_command: str
	local_option: str|None
	text = input("\n~> ")
	try:
		local_command, local_option = text.split(None, 1)
		return local_command, local_option
	except ValueError:
		local_command = text.split(None, 1)[0]
		local_option = None
		return local_command, local_option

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
		command, option = GetAndSeperateCommandAndOption()
		match command:
			case "ls": print(shell_commands.ls(cwd, option))
			case "cd": cwd = shell_commands.cd(cwd, option)
			case "touch": print(shell_commands.touch(cwd, option))
			case "rm": print(shell_commands.rm(cwd, option))
			case "mkdir": print(shell_commands.mkdir(cwd, option))
			case "rmdir": print(shell_commands.rmdir(cwd, option))
			case "echo": print(shell_commands.echo(cwd, option))
			case "cat": print(shell_commands.cat(cwd, option))
			case "pwd": print(shell_commands.pwd(cwd))
			case "whoami": print(shell_commands.whoami())
			case "clear": shell_commands.clear()
			case "exit": break
			case "help": print(HELP_TEXT)
			case "date": print(datetime.now().strftime("%a %b %d %H:%M:%S %Z %Y").strip())
			case "cal": print(month(datetime.now().year, datetime.now().month))
			case "editor": print(shell_commands.editor(cwd, option))
			case _: print("Invalid command. Please try again.")
	print("bye bye")

if __name__ == "__main__":
    main()
