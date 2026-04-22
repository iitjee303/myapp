from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

steps = [
    "Go to Desktop",
    "Open Browser",
    "Click Address Bar",
    "Type youtube.com",
    "Open YouTube"
]

class MyApp(App):
    def build(self):
        self.step_index = 0

        layout = BoxLayout(orientation='vertical')

        self.label = Label(text=steps[self.step_index])
        btn = Button(text="Next Step")

        btn.bind(on_press=self.next_step)

        layout.add_widget(self.label)
        layout.add_widget(btn)

        return layout

    def next_step(self, instance):
        self.step_index += 1
        if self.step_index < len(steps):
            self.label.text = steps[self.step_index]
        else:
            self.label.text = "All Steps Completed ✅"

MyApp().run()