#go to tools>pcb console and import ledarranger and run arrange
import pcbnew
print("ROW_SPACING = 1.0,COLUMN_SPACING = 1.0,CHAR_SPACING = 5.0,PAIR_SPACING=8.0")

def arrange(ROW_SPACING=1.0, COLUMN_SPACING=1.0,
            CHAR_SPACING=4.0, PAIR_SPACING=8.0):

    # =========================
    # CONFIGURATION (mm)
    # =========================

    CENTER_X = 100.0
    CENTER_Y = 100.0


    # Your bitmap template
    PATTERN = [
        "...",
        ".#.",
        "...",
        ".#.",
        "..."
    ]

    # =========================
    # GET BOARD AND LEDS
    # =========================

    board = pcbnew.GetBoard()

    leds = {
        fp.GetReference(): fp
        for fp in board.GetFootprints()
    }

    # Strictly D1-D52
    ordered_leds = []

    for i in range(1, 53):
        ref = f"D{i}"

        if ref not in leds:
            raise Exception(f"Missing footprint: {ref}")

        ordered_leds.append(leds[ref])

    # =========================
    # BUILD BITMAP POSITIONS
    # =========================

    occupied = []

    for row, line in enumerate(PATTERN):
        for col, cell in enumerate(line):
            if cell == ".":
                occupied.append((row, col))

    if len(occupied) != 13:
        raise Exception(
            f"Pattern contains {len(occupied)} LEDs, expected 13."
        )

    # =========================
    # PLACE FOUR CHARACTERS
    # =========================

    for char_index in range(4):

        for led_index, (row, col) in enumerate(occupied):

            led = ordered_leds[char_index * 13 + led_index]


            x = (
                CENTER_X
                + char_index * (2 * COLUMN_SPACING + CHAR_SPACING)
                + (PAIR_SPACING - CHAR_SPACING) * (char_index % 2)
                + (PAIR_SPACING - CHAR_SPACING) * (char_index // 2)
                + col * COLUMN_SPACING
            )


            y = (
                CENTER_Y
                + row * ROW_SPACING
            )

            led.SetPosition(
                pcbnew.VECTOR2I(
                    pcbnew.FromMM(x),
                    pcbnew.FromMM(y)
                )
            )

            print(
                f"{led.GetReference()}: "
                f"character={char_index + 1}, "
                f"row={row}, col={col}, "
                f"x={x}, y={y}"
            )
            led.SetOrientation(
                pcbnew.EDA_ANGLE(90, pcbnew.DEGREES_T)
            )
    pcbnew.Refresh()
    print("Successfully positioned D1-D52.")
