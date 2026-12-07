from kitty.fast_data_types import get_boss, get_options, wcswidth
from kitty.tab_bar import as_rgb, draw_tab_with_powerline

DEFAULT_TITLE = "    "
DEFAULT_LAYOUT = "splits"
LAYOUT_COLOR = 4

MODE_DISPLAY = {
    "p": ("󰄛 ", 4),
    "resize": ("resize  ", 5),
}

active_layout_name = DEFAULT_LAYOUT


def draw_title(data):
    tab = get_boss().tab_for_id(data["tab"].tab_id)

    if tab is None or not tab.name:
        return DEFAULT_TITLE

    return tab.name


def right_status():
    labels = []

    marker = MODE_DISPLAY.get(get_boss().mappings.current_keyboard_mode_name)
    if marker is not None:
        labels.append(marker)

    if active_layout_name != DEFAULT_LAYOUT:
        spacer = " " if labels else ""
        labels.append((f"{spacer}{active_layout_name.lower()} ", LAYOUT_COLOR))

    return labels


def draw_tab(
    draw_data,
    screen,
    tab,
    before,
    max_tab_length,
    index,
    is_last,
    extra_data,
):
    global active_layout_name
    if tab.is_active:
        active_layout_name = tab.layout_name

    end = draw_tab_with_powerline(
        draw_data,
        screen,
        tab,
        before,
        max_tab_length,
        index,
        is_last,
        extra_data,
    )

    if is_last and not extra_data.for_layout:
        labels = right_status()
        if not labels:
            return end

        status_start = screen.columns - sum(len(label) for label, _ in labels)

        if status_start > end:
            screen.cursor.x = status_start
            screen.cursor.bg = 0
            for label, color_index in labels:
                screen.cursor.fg = as_rgb(get_options().color_table[color_index])
                screen.draw(label)

    return end
