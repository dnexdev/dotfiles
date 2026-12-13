local wezterm = require("wezterm")
local config = wezterm.config_builder()

config.font = wezterm.font("Maple Mono NF")

config.window_background_opacity = 0.8

return config
