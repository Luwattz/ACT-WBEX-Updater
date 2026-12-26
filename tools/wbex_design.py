# Copyright (c) 2026 Intelligent Efficiency Team
# SPDX-License-Identifier: MIT
"""Design tokens. Font sizes in pt, geometry in logical pixels at 96 DPI."""

FAMILY = "Microsoft YaHei UI"
FONT = {
    "body": (FAMILY, 10),
    "title": (FAMILY, 17, "bold"),
    "heading": (FAMILY, 12, "bold"),
    "icon": ("Segoe MDL2 Assets", 12),
    "log": ("Consolas", 10),
}
SPACE = {"unit": 4, "icon": 8, "row": 12, "group": 16, "vertical": 20, "page": 24}
GRID = {
    "page": (SPACE["page"], SPACE["vertical"]),
    "card": (SPACE["group"], SPACE["row"]),
    "flex_column": 1,
    "action_column": 2,
}
RADIUS = {"button": 10, "card": 12, "track": 11, "thumb": 8}
SHADOW = {"window": "system", "card": "none"}
SIZE = {
    "switch": (132, 34, 3),
    "button": (SPACE["group"], 10),
    "field": (SPACE["row"], SPACE["icon"]),
    "quiet": (SPACE["icon"], SPACE["icon"]),
    "progress": 100, "thickness": SPACE["unit"],
    "arrow": 16, "scroll_arrow": 10,
    "check_chars": 10, "update_chars": 13,
}
WINDOW = {
    "default": (700, 384), "minimum": (560, 360), "dialog": (850, 550),
    "dialog_minimum": (320, 200), "screen_margin": (60, 80),
}

LIGHT_COLORS = {
    "background": "#f5f5f7", "panel": "#ffffff", "field": "#ffffff",
    "border": "#dedee3", "control_edge": "#83838c", "on_accent": "#ffffff",
    "text": "#1d1d1f", "muted": "#636369",
    "accent": "#0865c8", "error": "#b4232d",
    "button": "#ffffff", "hover": "#f0f0f3", "pressed": "#e7e7eb",
    "disabled": "#ededf0", "disabled_text": "#64646b", "selection": "#cce4ff",
    "primary_hover": "#075bb5", "primary_pressed": "#064c97", "focus": "#001331",
    "scrollbar": "#ccccd2", "scrollbar_hover": "#aaaab3",
    "toggle": "#e8e8ed", "toggle_selected": "#ffffff",
}
DARK_COLORS = {
    "background": "#161618", "panel": "#232326", "field": "#19191c",
    "border": "#3d3d43", "control_edge": "#83838c", "on_accent": "#ffffff",
    "text": "#f5f5f7", "muted": "#b5b5be",
    "accent": "#0b6bd5", "error": "#ff888f",
    "button": "#303035", "hover": "#3b3b42", "pressed": "#45454d",
    "disabled": "#29292e", "disabled_text": "#94949f", "selection": "#184c7e",
    "primary_hover": "#1371dc", "primary_pressed": "#095ab4", "focus": "#c6e4ff",
    "scrollbar": "#55555f", "scrollbar_hover": "#737380",
    "toggle": "#2a2a2f", "toggle_selected": "#50505b",
}
PALETTES = {"dark": DARK_COLORS, "light": LIGHT_COLORS}
