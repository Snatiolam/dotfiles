-- Qalculate restores its saved fullscreen state, so that request is ignored.
hl.window_rule({
    name  = "qalculate-float",
    match = { class = "^io\\.github\\.Qalculate\\.qalculate-qt$" },

    float          = true,
    center         = true,
    size           = { 600, 500 },
    suppress_event = "fullscreen maximize",
})
