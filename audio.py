import pygame

class AudioManager:
    def __init__(self):
        pygame.mixer.init()
        self.sounds = {}
        self.music_volume = 0.5
        self.sound_volume = 0.5
        
    def load_sound(self, name, path):
        """Load a sound effect"""
        self.sounds[name] = pygame.mixer.Sound(path)
        
    def play_sound(self, name, loops=0):
        """Play a sound effect"""
        if name in self.sounds:
            self.sounds[name].set_volume(self.sound_volume)
            self.sounds[name].play(loops)
            
    def stop_sound(self, name):
        """Stop a sound effect"""
        if name in self.sounds:
            self.sounds[name].stop()
            
    def play_music(self, path, loops=-1):
        """Play background music"""
        pygame.mixer.music.load(path)
        pygame.mixer.music.set_volume(self.music_volume)
        pygame.mixer.music.play(loops)
        
    def stop_music(self):
        """Stop background music"""
        pygame.mixer.music.stop()
        
    def set_music_volume(self, volume):
        """Set music volume (0.0 to 1.0)"""
        self.music_volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(self.music_volume)
        
    def set_sound_volume(self, volume):
        """Set sound effects volume (0.0 to 1.0)"""
        self.sound_volume = max(0.0, min(1.0, volume))