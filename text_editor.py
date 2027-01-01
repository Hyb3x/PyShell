import idlelib.colorizer as ic
import idlelib.percolator as ip
import tkinter as tk
from math import floor
from pathlib import Path
from re import DOTALL, compile

from functions import write_file_data

COLORS: dict[str, str] = {
	"crust": "#11111b",
	"mantle": "#181825",
	"base": "#1e1e2e",
	"text": "#cdd6f4",
	"mauve": "#cba6f7",
	"green": "#a6e3a1",
	"peach": "#fab387",
	"blue": "89b4fa",
	"comments": "#9399b2",
	"red": "f38ba8",
	"yellow": "f9e2af",
	"pink": "f5c2e7"
}


def FONT(font_family: str = "Jetbrains nerd mono", font_size: int = 12, font_type: str = "bold") -> tuple[str, int, str]:
	return (font_family, font_size, font_type)

def return_hight_and_length_as_text(multiplier: float = 1) -> str:
	window_length: float = floor(1920 * multiplier)
	window_hight: float = floor(1080 * multiplier)
	return f"{window_length}x{window_hight}"

def execute_text_editor(file_path: Path, file_contents: str) -> None:
	def save_and_quit():
		current_data: str = text_box.get(1.0, "end-1c")
		write_file_data(file_path, current_data)
		window.destroy()

	def paste_clipboard():
		try:
			clipboard_text: str = window.clipboard_get()
		except tk.TclError:
			return
		text_box.insert(tk.INSERT, clipboard_text)
		text_box.focus_set()

	def load_string_into_text_box():
		text_box.insert(1.0, file_contents)

	# main window
	window: tk.Tk = tk.Tk()
	window.geometry()
	window.title("TEXT EDITOR")
	# window.iconphoto(True, tk.PhotoImage(file='path to file.png'))
	window.config(background=COLORS["base"])
	window.rowconfigure(0, weight=1)
	window.columnconfigure(1, weight=1)

	# buttons
	button_frame:tk.Frame = tk.Frame(window, background=COLORS["base"])
	button_frame.grid(column=0, row=0, sticky="nw", padx=10, pady=10)

	button_style = {
		"font": FONT(),
		"fg": COLORS["text"],
		"bd": 1,
		"bg": COLORS["mantle"],
		"padx": 15,
		"pady": 5,
		"activebackground": COLORS["mauve"],
		"width": 12,
	}

	save_button = tk.Button(
		button_frame,
		text="save & exit",
		command=save_and_quit,
		**button_style,
	)

	paste_button = tk.Button(
		button_frame,
		text="paste",
		command=paste_clipboard,
		**button_style,
	)

	# text box
	text_box = tk.Text(
		window,
		width=70,
		height=40,
		font=FONT(),
		background=COLORS["base"],
		fg=COLORS["text"],
		insertbackground=COLORS["text"],
	)
	load_string_into_text_box()

	# syntax highlighting for the text box, No idea how this works, copied from stack overflow and gemini
	cdg: ic.ColorDelegator = ic.ColorDelegator()
	cdg.prog = compile(r'\b(?P<MYGROUP>tkinter)\b|' + ic.make_pat().pattern, DOTALL)
	cdg.idprog = compile(r'\s+(\w+)', DOTALL)

	cdg.tagdefs['MYGROUP'] = {'foreground': '#7F7F7F', 'background': '#FFFFFF'}

	# These five lines are optional. If omitted, default colours are used.
	cdg.tagdefs['COMMENT'] = {'foreground': COLORS["comments"], 'background': COLORS["base"]}
	cdg.tagdefs['KEYWORD'] = {'foreground': COLORS["mauve"], 'background': COLORS["base"]}
	cdg.tagdefs['BUILTIN'] = {'foreground': COLORS["red"], 'background': COLORS["base"]}
	cdg.tagdefs['STRING'] = {'foreground': COLORS["green"], 'background': COLORS["base"]}
	cdg.tagdefs['DEFINITION'] = {'foreground': COLORS["mauve"], 'background': COLORS["base"]}

	ip.Percolator(text_box).insertfilter(cdg)
	text_box.grid(column=1, row=0, sticky="nsew")
	save_button.grid(column=0, row=0, sticky="ew", pady=(0, 8))
	paste_button.grid(column=0, row=1, sticky="ew")
	window.mainloop()
