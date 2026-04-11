# WindowManager/interface.py

from typing import Any, Callable
from dataclasses import dataclass

@dataclass
class Interface:
	move_to_top : 			Callable[[int], None]
	capture_focus : 		Callable[[int], bool]
	release_focus : 		Callable[[int], bool]
	close_floater : 		Callable[[int], bool]
	create_floater : 		Callable[[Any], None]
	quit_window : 			Callable[[], None]
	window_id:				int