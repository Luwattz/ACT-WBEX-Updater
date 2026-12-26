# Copyright (c) 2026 Intelligent Efficiency Team
# SPDX-License-Identifier: MIT
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.wbex_design import DARK_COLORS, LIGHT_COLORS, PALETTES
from tools.sync_design import shared_tokens, sync


def luminance(color):
    def linear(byte):
        c = byte / 255
        return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4

    return sum(weight * linear(value) for weight, value in
               zip((.2126, .7152, .0722), bytes.fromhex(color[1:])))


class DesignTests(unittest.TestCase):
    def test_sync_detects_then_repairs_only_shared_tokens(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "design-tokens.json"
            tokens = shared_tokens()
            tokens["dark"]["win"] = "#abcdef"
            tokens["color"]["quiet"] = "#707070"
            tokens["breakpoints"] = {"medium": 600}
            path.write_text(json.dumps(tokens), encoding="utf-8")
            self.assertEqual(sync(path), ["dark.win"])
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), tokens)
            self.assertEqual(sync(path, write=True), ["dark.win"])
            tokens["dark"]["win"] = DARK_COLORS["background"]
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), tokens)
            self.assertFalse(sync(path, write=True))

    def test_theme_roles_match_for_animation(self):
        self.assertEqual(DARK_COLORS.keys(), LIGHT_COLORS.keys())
        for palette in PALETTES.values():
            for value in palette.values():
                self.assertRegex(value, r"^#[a-fA-F0-9]{6}$")

    def check_contrast(self, minimum, pairs):
        for mode, colors in PALETTES.items():
            for foreground, backgrounds in pairs.items():
                for background in backgrounds:
                    with self.subTest(mode=mode, foreground=foreground, background=background):
                        a, b = luminance(colors[foreground]), luminance(colors[background])
                        self.assertGreaterEqual((max(a, b) + .05) / (min(a, b) + .05), minimum)

    def test_text_including_hover_press_selection_and_errors(self):
        self.check_contrast(4.5, {
            "text": ("background", "panel", "field", "selection", "button", "toggle_selected",
                     "hover", "pressed"),
            "muted": ("background", "panel", "toggle", "field", "hover", "pressed"),
            "on_accent": ("accent", "primary_hover", "primary_pressed"),
            "error": ("panel",),
            "disabled_text": ("disabled",),
        })

    def test_interactive_boundaries_and_keyboard_focus(self):
        self.check_contrast(3, {
            "control_edge": ("panel", "background", "field", "toggle", "button"),
            "focus": ("background", "button", "panel", "field", "toggle", "accent"),
        })
