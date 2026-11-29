-------------------------------
---- WINDOWS AND WORKSPACES ----
-------------------------------

hl.window_rule({
    name  = "suppress-maximize-events",
    match = { class = ".*" },

    suppress_event = "maximize",
})

-- Controllers do not count as input, so fullscreen games must hold off idle.
hl.window_rule({
    name  = "idle-inhibit-fullscreen",
    match = { class = ".*" },

    idle_inhibit = "fullscreen",
})

-- XWayland drag fix.
hl.window_rule({
    name  = "fix-xwayland-drags",
    match = {
        class      = "^$",
        title      = "^$",
        xwayland   = true,
        float      = true,
        fullscreen = false,
        pin        = false,
    },

    no_focus = true,
})

hl.window_rule({
    name  = "move-hyprland-run",
    match = { class = "hyprland-run" },

    move  = "20 monitor_h-120",
    float = true,
})

require("hypr.apps.surfshark")
require("hypr.apps.steam")
require("hypr.apps.firefox")
require("hypr.apps.thunar")
require("hypr.apps.qalculate")
