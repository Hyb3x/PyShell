from pathlib import Path

from colorama import Fore, init

invalid_characters = """! @ # $ % ^ & * ( ) - _ + = < > , / ' " ; : [ ] { }"""

init(autoreset=True)
def is_name_valid(content_name: str|None, type: str) -> tuple[bool, str]:
	"""checks if a name is valid and returns a bool if its valid and a string for a error message"""
	if content_name is None:
		return False, "file name expected"
	if not set(content_name).isdisjoint(invalid_characters):
		return False, f"""invalid {type} name '{content_name}', {type} name cannot contain any of --{invalid_characters}--"""
	return True, "NULL"

def is_location_text_location(string: str|None) -> tuple[bool, str, Path|None]:
	"""seperates a string into text and location using a pipe symbol>'|'"""
	if string is None:
		return False, "option expected.", None

	if "|" not in string:
		return False, string, None

	extracted_string: list[str] = string.split("|", 1)
	if extracted_string[1] == "":
		return False, "location expected after |.", None

	text: str
	location: Path
	text= extracted_string[0]
	location = Path(extracted_string[1])

	if location.is_dir():
		return False, "can only pipe into files not directories", None

	location = Path(location)
	return True, text, location

def format_centered_line_numbers(number: int) -> str:
	match len(str(number)):
		case 1: return f"  {number}  "
		case 2: return f" {number}  "
		case 3: return f" {number} "
		case 4: return f"{number} "
		case 5: return f"{number}"
		case _: return f"{str(number)[::4]}"

def is_flag_valid(valid_flags: set[str], stripped_flags: str) -> bool:
	return not stripped_flags or not set(stripped_flags).issubset(valid_flags)

def file_or_directory_strings(content_name: str, is_directory: bool=False) -> str:
	if is_directory:
		return Fore.GREEN + f" |-\uf413 {content_name} /...\n"
	return Fore.BLUE + f" |-\uf15b {content_name}\n"

def is_hidden(showing_hidden: bool, content_name: str) -> bool:
	return (not showing_hidden) and content_name.startswith('.')


def write_file_data(path: Path, content: str) -> None:
	with open(path, "w") as file:
		file.write(content)
