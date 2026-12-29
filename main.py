from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class CalcApp(App):
    def build(self):
        main_layout = BoxLayout(orientation="vertical", padding=15, spacing=10)
        self.display = TextInput(
            multiline=False, readonly=True, halign="right", font_size=45, size_hint=(1, 0.25)
        )
        main_layout.add_widget(self.display)

        buttons = [
            ["C", "/", "*", "-"],
            ["7", "8", "9", "+"],
            ["4", "5", "6", "."],
            ["1", "2", "3", "0"],
        ]

        grid = GridLayout(cols=4, spacing=8)
        for row in buttons:
            for label in row:
                btn = Button(text=label, font_size=30)
                btn.bind(on_press=self.on_button_press)
                grid.add_widget(btn)

        main_layout.add_widget(grid)

        eq_btn = Button(text="=", font_size=35, size_hint=(1, 0.2), background_color=(0.1, 0.8, 0.3, 1))
        eq_btn.bind(on_press=self.on_result)
        main_layout.add_widget(eq_btn)

        return main_layout

    def on_button_press(self, instance):
        if instance.text == "C":
            self.display.text = ""
        else:
            self.display.text += instance.text

    def on_result(self, instance):
        try:
            self.display.text = str(eval(self.display.text))
        except Exception:
            self.display.text = "Ошибка"

if __name__ == "__main__":
    CalcApp().run()
