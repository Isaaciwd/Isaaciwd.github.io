import type { Theme, ThemeColors, ThemeName } from "../types/themes";

export { type Theme, type ThemeName, type ThemeColors };

export const THEMES: Record<string, Theme> = {
    dark_cu: {
        background: "#111214",
        surface: "#191a1d",
        foreground: "#e9e7e2",
        muted: "#a19f99",
        border: "#2b2c30",
        accent: "#CFB87C", // CU Boulder gold
        isDark: true,
    },
    light_cu: {
        background: "#fbfaf8",
        surface: "#f3f1ec",
        foreground: "#16171a",
        muted: "#5f5d58",
        border: "#e3dfd6",
        accent: "#7a6128", // darkened CU gold, readable on white
        isDark: false,
    },
    light_default: {
        background: "#f9fafb",
        foreground: "#111827",
        accent: "#3b82f6",
        muted: "#6b7280",
        border: "#e5e7eb",
        surface: "#f9fafb",
        isDark: false,
    },
    dark_default: {
        background: "#212737",
        foreground: "#eaedf3",
        accent: "#ff6b01",
        muted: "#343f60",
        border: "#ab4b08",
        surface: "#212737",
        isDark: true,
    },
    light_notepad: {
        isDark: false,
        background: '#fdf8e9',
        surface: '#fdf8e9',
        foreground: '#29231c',
        muted: '#736658',
        border: '#eaddc6',
        accent: '#b84c30',
    },
    dark_notepad: {
        isDark: true,
        background: '#241f1c',
        surface: '#241f1c',
        foreground: '#e6dfd3',
        muted: '#8a7d71',
        border: '#3d342d',
        accent: '#d97757',
    }
};