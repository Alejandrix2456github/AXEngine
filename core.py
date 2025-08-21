import pygame
import time
from .graphics import Camera
from .input import InputManager
from .audio import AudioManager
from .scene import SceneManager

class AXEngine:
    def __init__(self, title="AX Engine Game", width=800, height=600, target_fps=60):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        
        self.clock = pygame.time.Clock()
        self.target_fps = target_fps
        self.running = False
        self.delta_time = 0
        
        # Initialize subsystems
        self.camera = Camera(width, height)
        self.input = InputManager()
        self.audio = AudioManager()
        self.scenes = SceneManager()
        
        # Engine statistics
        self.frame_count = 0
        self.fps = 0
        self.last_time = time.time()
        
    def run(self):
        """Start the game loop"""
        self.running = True
        while self.running:
            # Calculate delta time
            current_time = time.time()
            self.delta_time = current_time - self.last_time
            self.last_time = current_time
            
            # Handle events
            self._handle_events()
            
            # Update game state
            self._update()
            
            # Render
            self._render()
            
            # Update FPS counter
            self.frame_count += 1
            if current_time - self.last_time >= 1.0:
                self.fps = self.frame_count
                self.frame_count = 0
                self.last_time = current_time
                
            # Cap framerate
            self.clock.tick(self.target_fps)
            
        self.quit()
        
    def _handle_events(self):
        """Process all events"""
        self.input.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            self.input.process_event(event)
            
    def _update(self):
        """Update game logic"""
        if self.scenes.current_scene:
            self.scenes.current_scene.update(self.delta_time)
            
    def _render(self):
        """Render the current frame"""
        self.screen.fill((0, 0, 0))  # Clear screen with black
        
        if self.scenes.current_scene:
            self.scenes.current_scene.render(self.screen, self.camera)
            
        pygame.display.flip()
        
    def quit(self):
        """Clean up resources"""
        pygame.quit()