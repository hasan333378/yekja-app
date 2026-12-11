from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (1, 1, 1, 1)


class MyApp(App):

    def build(self):
        self.root_layout = FloatLayout()
        self.show_page_1()
        return self.root_layout

    def show_page_1(self):
        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="yekja",
            color=(0, 0, 1, 1),
            bold=True,
            font_size="40sp",
            size_hint=(None, None),
            size=(300, 60),
            pos_hint={"center_x": 0.5, "top": 0.95},
        ))

        self.rect = Button(
            text="Enter your phone number...",
            color=(0, 0, 1, 1),
            background_normal="",
            background_color=(0.68, 0.85, 0.9, 1),
            font_size="14sp",
            size_hint=(None, None),
            size=(500, 150),
            pos_hint={"center_x": 0.5, "center_y": 0.45},
        )
        self.rect.bind(on_release=self.show_keyboard)
        self.root_layout.add_widget(self.rect)

        self.next_btn = Button(
            text="Next",
            color=(1, 1, 1, 1),
            background_normal="",
            background_color=(1, 0.84, 0, 1),
            font_size="20sp",
            size_hint=(None, None),
            size=(500, 150),
            pos_hint={"center_x": 0.5, "y": 0.02},
        )
        self.next_btn.bind(on_release=self.go_to_next_page)
        self.root_layout.add_widget(self.next_btn)

    def show_keyboard(self, instance):
        if getattr(self, "entry", None) and self.entry.parent:
            self.entry.focus = True
            return

        self.entry = TextInput(
            input_type="number",
            input_filter="int",
            multiline=False,
            font_size="18sp",
            background_color=(0.68, 0.85, 0.9, 1),
            foreground_color=(0, 0, 1, 1),
            size_hint=(None, None),
            size=(500, 150),
            pos_hint={"center_x": 0.5, "center_y": 0.45},
        )
        self.root_layout.add_widget(self.entry)
        self.entry.focus = True

    def go_to_next_page(self):
        self.root_layout.clear_widgets()

        self.root_layout.add_widget(Label(
            text="yekja",
            color=(0, 0, 1, 1),
            font_size="40sp",
            size_hint=(None, None),
            size=(300, 60),
            pos_hint={"center_x": 0.5, "top": 0.95},
        ))

        back_btn = Button(
            text="Back",
            size_hint=(None, None),
            size=(150, 60),
            pos_hint={"x": 0.02, "top": 0.98},
        )
        back_btn.bind(on_release=lambda x: self.show_page_1())
        self.root_layout.add_widget(back_btn)


MyApp().run()
