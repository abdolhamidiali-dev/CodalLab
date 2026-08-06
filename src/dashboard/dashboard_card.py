class DashboardCard:
    """
    Reusable dashboard card.

    No rendering.
    Only data structure.
    """

    def __init__(
        self,
        title="",
        value=None,
        subtitle="",
        color="primary",
        icon=None,
    ):

        self.title = title
        self.value = value
        self.subtitle = subtitle
        self.color = color
        self.icon = icon

    def to_dict(self):

        return {
            "title": self.title,
            "value": self.value,
            "subtitle": self.subtitle,
            "color": self.color,
            "icon": self.icon,
        }