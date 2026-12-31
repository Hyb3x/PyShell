from getpass import getuser
from os import name
from pathlib import Path
from subprocess import run

from colorama import init

import functions
from text_editor import execute_text_editor


def ls(path: Path, flag: str | None) -> str:
	"""displays current directies contents"""
	# initial settings
	init(autoreset=True)
	show_hidden: bool = False
	is_reversed: bool = False

	# command flags if no flags (as in None type) then the check gets skipped
	if isinstance(flag, str):
		stripped_flags = flag.strip("-")
		valid_flags = {"a", "r"}

		if functions.is_flag_valid(valid_flags, stripped_flags):
			return f"flag '{flag}' invalid"

		show_hidden = "a" in stripped_flags
		is_reversed = "r" in stripped_flags

	# printing the contents alongside the name of the current directory at the top
	file_tree_2D_view: str = f"Contents of {path}:\n"

	for item in sorted(path.iterdir(), reverse=is_reversed):
		# checks for hiddens
		if functions.is_hidden(show_hidden, item.name):
			continue

		# checks for dirs and files
		if item.is_dir():
			file_tree_2D_view += functions.file_or_directory_strings(item.name, True)
			continue
		file_tree_2D_view += functions.file_or_directory_strings(item.name)

	# returns the entire file tree
	return file_tree_2D_view


def cd(path: Path, string_of_target_path: str|None) -> Path:
	"""changes the current directory"""
	# check if flag is None
	if string_of_target_path is None:
		print("cd expected path")
		return path

	# check for root and parent
	if string_of_target_path == ".":
		if path == Path.root:
			print("Already at root")
			return path
		return path.parent

	target_directory = Path(string_of_target_path)
	target_path = Path(path / target_directory)
	if not target_path.is_dir():
		print(f"{target_directory} is not a valid directory. Please try again.")
		return path
	else:
		return Path(target_path)

def touch(path: Path, file_name: str|None) -> str:
	"""creates files at current directory, returns a string as a error or a finnished message"""
	if not functions.is_name_valid(file_name, "file")[0]:
		return functions.is_name_valid(file_name, "file")[1]
	else:
		file = Path(path / str(file_name))
		try:
			Path.touch(file)
			return f"""file '{file_name}' created."""
		except FileExistsError:
			return f"""file '{file_name}' already exists."""


def mkdir(path: Path, directory_name: str|None) -> str:
	"""creates a directory at current directory, returns a string as a error or a finnished message"""

	if not functions.is_name_valid(directory_name, "directory"):
		return functions.is_name_valid(directory_name, "directory")[1]
	else:
		directory = Path(path / str(directory_name))
		try:
			directory.mkdir()
			return f"""directory '{directory_name}' created."""
		except FileExistsError:
			return f"Directory {directory_name} already exists."


def rm(path: Path, file_name: str|None) -> str:
	"""removes a file at current directory, returns a string as a error or finnished message"""
	if file_name is None:
		return "file name expected"
	try:
		(path / file_name).unlink()
		return f"file '{file_name}' seccesfully removed"
	except FileNotFoundError:
		return f"file '{file_name}' does not exist."
	except PermissionError:
		return f"file '{file_name}' is not accecible by user."

def rmdir(path: Path, directory_name: str|None) -> str:
	"""removes a directory at current directory, returns a string as a error or finnished message"""
	if directory_name is None:
		return "directory name expected"
	try:
		(path / directory_name).rmdir()
	except FileNotFoundError:
		return f"Directory {directory_name} does not exist."
	except NotADirectoryError:
		return "That is not a directory try running 'rm' instead"
	except PermissionError:
		return f"directory '{directory_name}' is not accecivle by user."
	except OSError:
		return f"Directory {directory_name} is not empty."
	else:
		return f"Directory {directory_name} removed from {path}."

def echo(path: Path, option: str|None) -> str:
	is_piped_, text, location = functions.is_location_text_location(option)

	if not is_piped_:
		return text
	else:
		with open(path / Path(str(location)), "w") as file:
			file.write(text)
			return "written seccessfully"

def cat(path: Path, file_name: str|None) -> str:
	if file_name is None:
		return "file name expected"

	data = [f"     │contents of {file_name}\n"]
	text_of_data = "─────┬───────────────────────────────────────────────────────────\n" + data[0] + "─────┼───────────────────────────────────────────────────────────"
	try:
		with open(path / Path(file_name), "r", encoding="utf-8") as file:
			for line, text in enumerate(file, start=1):
				data.append(f"\n{functions.format_centered_line_numbers(line)}│{text.strip()}")

		for line in data[1::]:
			text_of_data = text_of_data + line

		text_of_data += "\n─────┴───────────────────────────────────────────────────────────\n"
		return text_of_data

	except FileNotFoundError:
		return f"file '{file_name}' does not exist."
	except PermissionError:
		return f"file '{file_name}' is not accecible by user."

def editor(cwd: Path, file_name: str|None) -> str | None:
	valid, message = functions.is_name_valid(file_name, "file")
	if not valid:
		return message

	absolute_path = cwd / str(file_name)

	try:
		with open(absolute_path, "r", encoding="utf-8") as file:
			content = file.read()
	except FileNotFoundError:
		return f"file '{file_name}' does not exist."
	except PermissionError:
		return f"file '{file_name}' is not accecible by user."
	except IsADirectoryError:
		return f"'{file_name}' is a directory, not a file."

	execute_text_editor(absolute_path, content)
	return None


def pwd(path: Path):
	return path

def whoami():
	return getuser()

def clear():
	clear = 'cls' if name == 'nt' else 'clear'
	run(clear, shell=True, check=False)
