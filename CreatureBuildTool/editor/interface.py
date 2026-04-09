# CreatureBuildTool/editor/interface.py

from dataclasses import dataclass
from typing import Callable

from CreatureBuildTool.editor.materials import Material
from WindowManager.interface import Interface
from WindowManager.vec2 import Vec2

@dataclass
class EditorInterface(Interface):
	get_pixel				: Callable[[Vec2],int]		
	get_material			: Callable[[int],Material]	
	set_pixel				: Callable[[Vec2, int],None]
	shift_z					: Callable[[int],None]		
	get_selected_material	: Callable[[],int]			
	set_selected_material	: Callable[[int],None]		
	get_material_list		: Callable[[], list[Material]]
	get_width				: Callable[[],int]			
	get_height				: Callable[[],int]			
	get_meshes				: Callable[[int, int, int, int],list[tuple[int, int, int, int, int]]]
	get_brush_mode			: Callable[[], 		int]	
	set_brush_mode			: Callable[[int], 	None]	
