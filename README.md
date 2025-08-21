# Getting Started with AX Engine

## Installation

1. Install Python 3.7+
2. Clone the repository: `git clone https://github.com/Alejandrix2456github/AXEngine/AX-Engine.git`
3. Install dependencies: `pip install -r requirements.txt`

## Your First Game

```python
from ax_engine import AXEngine, Scene, Entity

class MyScene(Scene):
    def __init__(self, engine):
        super().__init__(engine)
        self.entity = Entity(400, 300, 50, 50)
        self.add_entity(self.entity)
        
    def update(self, delta_time):
        self.entity.position.x += 100 * delta_time

def main():
    engine = AXEngine("My Game")
    scene = MyScene(engine)
    engine.scenes.add_scene("main", scene)
    engine.scenes.switch_to("main")
    engine.run()

if __name__ == "__main__":
    main()
