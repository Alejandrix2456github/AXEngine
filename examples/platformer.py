import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from ax_engine import AXEngine, Scene, PhysicsEntity

class PlatformerScene(Scene):
    def __init__(self, engine):
        super().__init__(engine)
        
        # Create player
        self.player = PhysicsEntity(100, 100, 32, 64)
        self.player.velocity.x = 200  # Move right
        
        # Add player to scene
        self.add_entity(self.player)
        
    def update(self, delta_time):
        super().update(delta_time)
        
        # Simple ground collision
        if self.player.position.y > 400:
            self.player.position.y = 400
            self.player.velocity.y = 0
            self.player.on_ground = True
            
        # Input handling
        if self.engine.input.get_key(pygame.K_SPACE) and self.player.on_ground:
            self.player.velocity.y = -400  # Jump
            
def main():
    engine = AXEngine("AX Engine Platformer Example", 800, 600)
    
    # Create and set scene
    scene = PlatformerScene(engine)
    engine.scenes.add_scene("main", scene)
    engine.scenes.switch_to("main")
    
    # Run the game
    engine.run()

if __name__ == "__main__":
    main()