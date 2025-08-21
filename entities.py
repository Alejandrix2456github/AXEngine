import pygame

class Entity:
    def __init__(self, x, y, width, height):
        self.position = pygame.math.Vector2(x, y)
        self.velocity = pygame.math.Vector2(0, 0)
        self.size = pygame.math.Vector2(width, height)
        self.sprite = None
        
    def update(self, delta_time):
        """Update entity logic"""
        self.position += self.velocity * delta_time
        
    def render(self, surface, camera):
        """Render entity"""
        if self.sprite:
            screen_pos = camera.apply((self.position.x, self.position.y))
            self.sprite.draw(surface, screen_pos)
        else:
            # Draw a placeholder rectangle
            rect = pygame.Rect(
                self.position.x - self.size.x / 2,
                self.position.y - self.size.y / 2,
                self.size.x,
                self.size.y
            )
            screen_rect = pygame.Rect(
                camera.apply((rect.x, rect.y)),
                (rect.width * camera.zoom, rect.height * camera.zoom)
            )
            pygame.draw.rect(surface, (255, 255, 255), screen_rect)
            
    def set_sprite(self, sprite):
        """Set the entity's sprite"""
        self.sprite = sprite

class PhysicsEntity(Entity):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self.gravity = 980  # pixels per second squared
        self.on_ground = False
        
    def update(self, delta_time):
        """Update physics entity"""
        # Apply gravity
        if not self.on_ground:
            self.velocity.y += self.gravity * delta_time
            
        # Update position
        super().update(delta_time)
        
        # Reset ground state
        self.on_ground = False