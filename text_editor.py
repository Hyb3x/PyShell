import tkinter as tk
from math import floor

COLORS: dict[str, str] = {
	"crust": "#11111b",
	"mantle": "#181825",
	"base": "#1e1e2e",
	"text": "#cdd6f4",
	"accent": "#cba6f7"
}


def FONT(font_family: str = "Jetbrains nerd mono", font_size: int = 12, font_type: str = "bold") -> tuple[str, int, str]:
	return (font_family, font_size, font_type)

def return_hight_and_length_as_text(multiplier: float = 1) -> str:
	window_length = floor(1920 * multiplier)
	window_hight = floor(1080 * multiplier)
	return f"{window_length}x{window_hight}"

def execute_text_editor() -> None:
	def save_and_quit() -> None:
		data = text_box.get(1.0, 'end')
		window.quit()


	window = tk.Tk()
	window.geometry()
	window.title("TEXT EDITOR")
	# window.iconphoto(True, tk.PhotoImage(file='path to file.png'))
	window.config(background=COLORS["base"])

	save_button = tk.Button(
		window,
		text="save & exit",
		background=COLORS["crust"],
		font=(FONT()),
		fg=COLORS["text"],
		bd=1,
		bg=COLORS["mantle"],
		padx=15,
		pady=5,
		command=(save_and_quit),
		# hovered button
		activebackground=COLORS["accent"]
	)

	text_box = tk.Text(
		window,
		width=70,
		height=40,
		font=FONT(),
		background=COLORS["base"],
		fg=COLORS["text"],
		insertbackground=COLORS["text"],
	)
	text_box.grid(column=100, row=0)
	save_button.grid(column=0, row=0)
	window.mainloop()

if __name__ == "__main__":
	execute_text_editor()
