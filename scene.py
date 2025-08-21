class Scene:
    def __init__(self, engine):
        self.engine = engine
        self.entities = []
        self.ui_elements = []
        
    def update(self, delta_time):
        """Update scene logic"""
        for entity in self.entities:
            entity.update(delta_time)
            
    def render(self, surface, camera):
        """Render scene"""
        for entity in self.entities:
            entity.render(surface, camera)
            
        for ui_element in self.ui_elements:
            ui_element.render(surface)
            
    def add_entity(self, entity):
        """Add an entity to the scene"""
        self.entities.append(entity)
        
    def remove_entity(self, entity):
        """Remove an entity from the scene"""
        if entity in self.entities:
            self.entities.remove(entity)
            
    def add_ui_element(self, ui_element):
        """Add a UI element to the scene"""
        self.ui_elements.append(ui_element)
        
    def remove_ui_element(self, ui_element):
        """Remove a UI element from the scene"""
        if ui_element in self.ui_elements:
            self.ui_elements.remove(ui_element)

class SceneManager:
    def __init__(self):
        self.scenes = {}
        self.current_scene = None
        
    def add_scene(self, name, scene):
        """Add a scene to the manager"""
        self.scenes[name] = scene
        
    def switch_to(self, name):
        """Switch to a different scene"""
        if name in self.scenes:
            self.current_scene = self.scenes[name]
            
    def get_current_scene(self):
        """Get the current scene"""
        return self.current_scene