import customtkinter as ctk


class HoverButton(ctk.CTkButton):

    def __init__(self, *args, hover_color=None, **kwargs):

        super().__init__(*args, **kwargs)

        self.default_color = kwargs.get("fg_color")
        self.hover_color_custom = hover_color

        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)

    def on_enter(self, event):

        if self.hover_color_custom:
            self.configure(
                fg_color=self.hover_color_custom
            )

    def on_leave(self, event):

        self.configure(
            fg_color=self.default_color
        )


class RoundedCard(ctk.CTkFrame):

    def __init__(self, master, **kwargs):

        super().__init__(
            master,
            corner_radius=20,
            **kwargs
        )