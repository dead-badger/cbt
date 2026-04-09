# WindowManager/window.py

from WindowManager.ID_manager import IDManager
from WindowManager.vec2 import Vec2
from WindowManager import pygame as pg
from WindowManager.passdowninfo import Passdowninfo
# from WindowManager.program import DemoProgram, FPSProgram
from WindowManager.floating_panel import FloatingPanel

class Window:
	def __init__(self, width:int=500, height:int=500):
		self.ID = IDManager.new_ID()									# Unique ID for debugging
		self.win = pg.display.set_mode((width, height), pg.RESIZABLE)	# Creates a resizeable pygame window
		self.alive = True												# Variable for the program to be running

		# List to contain any floating panels
		self.floating_panels: list[FloatingPanel] = []
		self.container = None
		self.prev_size = ()

		# WindowManager/window.py.Window:__init__
		self.focus_captured_by: int|None = None

	# def load_demo(self)-> None:
	# 	# A basic layout for testing
	# 	root = Container(self.capture_focus, self.release_focus)
	# 	parent = Container(self.capture_focus, self.release_focus, ContainerSplit.SPLIT_Y)
	# 	child1 = Container(self.capture_focus, self.release_focus)
	# 	t = Panel(DemoProgram())
	# 	child1.add_child(Panel(DemoProgram()))
	# 	child1.add_child(Panel(DemoProgram()))
	# 	parent.add_child(child1)
	# 	parent.add_child(Panel(DemoProgram()))
	# 	parent.add_child(Panel(DemoProgram()))
	# 	parent.make_dividers_top()
	# 	root.add_child(Panel(DemoProgram()))
	# 	root.add_child(parent)
	# 	self.container = root

	# 	# Turns the window into a container to carry all the sub panels
	# 	fp = FloatingPanel((50,50), (100,100), self.close_floater)
	# 	fp.child = Container(self.capture_focus, self.release_focus)
	# 	fp.child.add_child(Panel(DemoProgram()))
	# 	fp.child.add_child(Panel(FPSProgram()))
	# 	self.floating_panels.append(fp)
	
	def move_floater_top(self, ID: int) -> None:
		target_floater = None
		i = -1
		for i, floater in enumerate(self.floating_panels):
			if floater.ID == ID:
				target_floater = i
		
		if target_floater == None: raise ValueError(f"{ID} not found.")

		target_floater = self.floating_panels.pop(i)
		self.floating_panels.insert(0, target_floater)

	# Attempt to capture mouse and return if it was successful
	def capture_focus(self, ID:int) -> bool:
		if self.focus_captured_by == None:
			self.focus_captured_by = ID
			return True
		return False
	
	def release_focus(self, ID:int) -> bool:
		if ID == self.focus_captured_by:
			self.focus_captured_by = None
			return True
		return False
	
	def close_floater(self, ID: int) -> bool:
		# Find index of target panel
		target = None
		for i, panel in enumerate(self.floating_panels):
			if panel.ID == ID:
				target = i
		# Return false if target not found
		if target == None: return False
		# Remove target
		self.floating_panels.pop(target)
		# Return true as target was found and removed
		return True
	
	# Adds a floating panel to the floating panel array
	def add_floating_panel(self, panel:FloatingPanel) -> None:
		self.floating_panels.append(panel)

	# Root update function
	def _update(self) -> None: 
		# Check for key presses
		self._event()
		# Basic Passdowninfo creation for the root window
		pdi = Passdowninfo(Vec2(0,0), self.win)
		# Update the window with the Passdowninfo above
		self.update(pdi)

	# Root draw function
	def _draw(self) -> None:
		pdi = Passdowninfo(Vec2(0,0), self.win)
		self.draw(pdi)

	# Default draw function
	def draw(self, passdown: Passdowninfo) -> None:
		self.win.fill((255,255,255))
		if self.container:
			self.container.draw(self.win, passdown)

		# Draw floating panels
		for panel in reversed(self.floating_panels):	# Draw the top panel last but process first so reverse in draw function
			surface = pg.surface.Surface(panel.size)
			panel.draw(surface, Passdowninfo(panel.position))
			self.win.blit(surface, panel.position)

		# Update the window at the end of the draw function so all changes are sent to it
		self.update_window()

	# Default quit function that only closes the window
	def quit(self) -> None:
		self.alive = False

	# root event handling function
	def _event(self) -> None:
		## Iterate through all the events sent to the pygame event stream for the window
		for event in pg.event.get():
			if event.type == pg.QUIT:
				# Calls the quit function to close the window
				self.quit()

	# Default update function 
	def update(self, passdown: Passdowninfo) -> None:
		for floater in self.floating_panels:
			surface = pg.surface.Surface(floater.size)
			floater.update(surface, Passdowninfo(floater.position))
		if self.container:
			self.container.update(self.win, passdown)

	def run(self) -> None:
		# Run function loops over updating and drawing whist the window has not been quit
		import time
		elapsed  = 0
		before = time.time()
		while self.alive:
			framerate = 1/(elapsed  if elapsed  != 0 else 1)
			if framerate < 30: 
				before = time.time()
				self._draw()
				# print("FPS:", round(framerate, 3))


			self._update()
			after = time.time()
			elapsed  = after - before

	def update_window(self) -> None:
		# Calls display update which places any updates to the display windows
		# Used so that all changes are displayed at once
		pg.display.update()


