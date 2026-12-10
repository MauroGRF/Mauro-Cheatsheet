# main.py — Aplicación Kivy generada por Kivy Studio Builder
from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.animation import Animation

# Configuración de dimensiones del viewport
Window.size = (360, 640)

class MainScreen(Screen):
    pass

class Screen2(Screen):
    def saludar(self):
        anim = Animation(x=100, y=100) +  Animation(x=100, y=100)
        anim.start(self.ids.texto_screen)


class RootScreenManager(ScreenManager):
    pass

class KivyGeneratedApp(App):
    def build(self):
        Builder.load_file('design.kv')
        return RootScreenManager()

if __name__ == '__main__':
    KivyGeneratedApp().run()
