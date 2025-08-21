import pygame

class InputManager:
    def __init__(self):
        self.keys = {}
        self.mouse_buttons = {}
        self.mouse_position = (0, 0)
        self.mouse_rel = (0, 0)
        self.reset()
        
    def reset(self):
        """Reset input states that should be cleared each frame"""
        self.mouse_rel = (0, 0)
        
    def update(self):
        """Update input states"""
        self.keys = pygame.key.get_pressed()
        self.mouse_buttons = pygame.mouse.get_pressed()
        self.mouse_position = pygame.mouse.get_pos()
        
    def process_event(self, event):
        """Process individual events"""
        if event.type == pygame.MOUSEMOTION:
            self.mouse_rel = event.rel
            
    def get_key(self, key):
        """Check if a key is pressed"""
        return self.keys[key]
    
    def get_mouse_button(self, button):
        """Check if a mouse button is pressed"""
        return self.mouse_buttons[button]
    
    def get_mouse_position(self):
        """Get current mouse position"""
        return self.mouse_position
    
    def get_mouse_rel(self):
        """Get mouse relative movement"""
        return self.mouse_rel