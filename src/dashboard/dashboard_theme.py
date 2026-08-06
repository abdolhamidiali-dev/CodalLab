class DashboardTheme:
    """
    Dashboard visual theme.

    No rendering.
    No UI framework.
    Only style definitions.
    """

    COLORS = {

        "background": "#111827",

        "panel": "#1F2937",

        "primary": "#2563EB",

        "success": "#16A34A",

        "warning": "#F59E0B",

        "danger": "#DC2626",

        "text": "#F9FAFB",

        "muted": "#9CA3AF",
    }

    FONTS = {

        "title": "Vazirmatn",

        "body": "Vazirmatn",

        "number": "IRANSansX",
    }

    LAYOUT = {

        "direction": "rtl",

        "language": "fa",

        "border_radius": 10,

        "panel_padding": 12,

        "panel_spacing": 12,
    }

    @classmethod
    def color(cls, name):

        return cls.COLORS.get(name)

    @classmethod
    def font(cls, name):

        return cls.FONTS.get(name)

    @classmethod
    def layout(cls):

        return cls.LAYOUT