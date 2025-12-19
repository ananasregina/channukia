#!/usr/bin/env python3
import sys
import os

# --- Cross-platform key-press detection ---
def get_key():
    """Reads a single key press from the user without waiting for Enter."""
    if os.name == 'nt':  # Windows
        import msvcrt
        try:
            char = msvcrt.getch()
            if char in (b'\x00', b'\xe0'): # Special keys (arrows, etc)
                msvcrt.getch()
                return None
            return char.decode('utf-8')
        except:
            return None
    else:  # Unix (macOS, Linux)
        import tty
        import termios
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch

def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

# Colors
C_FLAME = "\033[93m" # Bright Yellow
C_BODY  = "\033[96m" # Bright Cyan
C_TEXT  = "\033[92m" # Bright Green
C_RESET = "\033[0m"

def draw_chanukiah(candles):
    """
    Renders the Chanukiah based on the state of candles using the spiced-up ASCII art template.
    """
    
    # Flame segments for each candle (1-8) and Shamash (0)
    # Format: (Top, Mid, Bot)
    # Widths must be consistent: 6, 7, 7, 7, [4], 7, 7, 7, 7 (approx)
    
    # helper to colorize a tuple of strings
    def color_flame(parts):
        return [f"{C_FLAME}{p}{C_RESET}" for p in parts]

    # Shamash Flame (Appears ABOVE the main row)
    shamash_on = color_flame([
        "                             (      ",
        "                             )\\     ",
        "                            (( )    "
    ])
    shamash_off = [
        "                                    ",
        "                                    ",
        "                                    "
    ]
    
    # Main Candle Flames (Left to Right: 8, 7, 6, 5, [Stick], 4, 3, 2, 1)
    
    flames = {
        8: {
            'on':  color_flame(["  (   ", "  )\\  ", " ( ,) "]),
            'off': ["      ", "      ", "      "]
        },
        7: {
            'on':  color_flame(["   )   ", "   /(  ", "  (( ) "]),
            'off': ["       ", "       ", "       "]
        },
        6: {
            'on':  color_flame(["   )   ", "   /(  ", "  ( )) "]),
            'off': ["       ", "       ", "       "]
        },
        5: {
            'on':  color_flame(["  (    ", "   )\\  ", "  (( ) "]),
            'off': ["       ", "       ", "       "]
        },
        4: {
            'on':  color_flame(["    )  ", "   /(  ", "  ( )) "]),
            'off': ["       ", "       ", "       "]
        },
        3: {
            'on':  color_flame(["   (   ", "    )\\ ", "   ( ))"]),
            'off': ["       ", "       ", "       "]
        },
        2: {
            'on':  color_flame(["    /  ", "     /(", "   (())"]),
            'off': ["       ", "       ", "       "]
        },
        1: {
            'on':  color_flame(["      )", "     /(", "   ( ))"]),
            'off': ["       ", "       ", "       "]
        }
    }
    
    # Shamash Stick parts (Always visible in the flame rows)
    # We color these as BODY
    shamash_stick = [
        f"{C_BODY}.-'|{C_RESET}", 
        f"{C_BODY}|  |{C_RESET}", 
        f"{C_BODY}|  |{C_RESET}"
    ]

    # 1. Print Shamash Flame (if on)
    s_parts = shamash_on if candles[0] else shamash_off
    print("\n")
    print(s_parts[0])
    print(s_parts[1])
    print(s_parts[2])

    # 2. Construct Main Flame Rows
    # Order: 8, 7, 6, 5, Stick, 4, 3, 2, 1
    
    row_top = ""
    row_mid = ""
    row_bot = ""
    
    # Left side (8, 7, 6, 5)
    for i in [8, 7, 6, 5]:
        state = 'on' if candles[i] else 'off'
        row_top += flames[i][state][0]
        row_mid += flames[i][state][1]
        row_bot += flames[i][state][2]
        
    # Center (Shamash Stick)
    row_top += shamash_stick[0]
    row_mid += shamash_stick[1]
    row_bot += shamash_stick[2]
    
    # Right side (4, 3, 2, 1)
    for i in [4, 3, 2, 1]:
        state = 'on' if candles[i] else 'off'
        row_top += flames[i][state][0]
        row_mid += flames[i][state][1]
        row_bot += flames[i][state][2]
        
    print(row_top)
    print(row_mid)
    print(row_bot)

    # 3. Print Static Base (colored in BODY color)
    # We construct the body lines nicely
    body_lines = [
        " .-'|   |`-.   |`-.   .-'|  |  |  |`-.   .-'|   |`-.   .-'|",
        " |  |   |  |   |  |   |  |  |  |  |  |   |  |   |  |   |  |",
        " |  |   |  |   |  |   |  |  |__|  |  |   |  |   |  |   |  |",
        " |__|   |__|   |__|   |__| (____) |__|   |__|   |__|   |__|",
        "(____) (____) (____) (____) |  | (____) (____) (____) (____)",
        "  ||     ||     ||     ||   |  |   ||     ||     ||     ||",
        "  \\`.____\\`.____\\`.____\\`.__|/\\|__.'/____.'/____.'/____.'/",
        "   `-.____`-.____`-.____`-._/  \\_.-'____.-'____.-'____.-'",
        "                     ______/____\\______",
        "                     \\    /      \\    /",
        "                      \\  /        \\  /",
        "                       \\/          \\/",
        "                       /\\          /\\",
        "                      /  \\        /  \\",
        "                     /____\\______/____\\",
        "                           \\    /",
        "                            \\  /",
        "                            |\\/|        ",
        "    _______________________ |  | _______________________",
        "                            |  |",
        "                            )  (",
        "                        .-'/    \\`-.",
        "                       (            )",
        "                        `--.____.--'"
    ]
    
    for line in body_lines:
        print(f"{C_BODY}{line}{C_RESET}")

    print(f"\n{C_TEXT}Press 0-8 to toggle candles. Press 'q' to quit.{C_RESET}")

def main():
    if os.name == 'nt':
        os.system('') # Hack to enable ANSI colors in Windows cmd
        
    # Index 0 is Shamash, 1-8 are candles.
    candle_state = {i: False for i in range(9)}
    
    while True:
        clear_screen()
        draw_chanukiah(candle_state)
        
        key = get_key()
        
        if key is None:
            continue
            
        if key.lower() == 'q':
            break
            
        if key in "012345678":
            idx = int(key)
            candle_state[idx] = not candle_state[idx]

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    print(f"\n{C_FLAME}Happy Hanukkah!{C_RESET}")
