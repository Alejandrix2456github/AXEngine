import pygame
import os

class Sprite:
    def __init__(self, image_path, scale=1):
        self.image = pygame.image.load(image_path).convert_alpha()
        if scale != 1:
            original_size = self.image.get_size()
            new_size = (int(original_size[0] * scale), int(original_size[1] * scale))
            self.image = pygame.transform.scale(self.image, new_size)
        self.rect = self.image.get_rect()
        
    def draw(self, surface, position):
        surface.blit(self.image, position)

class Animation:
    def __init__(self, frames, frame_duration, loop=True):
        self.frames = frames
        self.frame_duration = frame_duration
        self.loop = loop
        self.current_frame = 0
        self.elapsed_time = 0
        self.done = False
        
    def update(self, delta_time):
        if self.done:
            return
            
        self.elapsed_time += delta_time
        if self.elapsed_time >= self.frame_duration:
            self.elapsed_time = 0
            self.current_frame += 1
            
            if self.current_frame >= len(self.frames):
                if self.loop:
                    self.current_frame = 0
                else:
                    self.current_frame = len(self.frames) - 1
                    self.done = True
                    
    def get_current_frame(self):
        return self.frames[self.current_frame]
    
    def reset(self):
        self.current_frame = 0
        self.elapsed_time = 0
        self.done = False

class Camera:
    def __init__(self, width, height):
        self.position = pygame.math.Vector2(0, 0)
        self.width = width
        self.height = height
        self.zoom = 1.0
        
    def apply(self, position):
        """Apply camera transformation to a position"""
        return (position[0] - self.position.x) * self.zoom + self.width / 2, \
               (position[1] - self.position.y) * self.zoom + self.height / 2
               
    def update(self, target=None):
        """Update camera position to follow a target"""
        if target:
            self.position.x = target.x - self.width / (2 * self.zoom)
            self.position.y = target.y - self.height / (2 * self.zoom)