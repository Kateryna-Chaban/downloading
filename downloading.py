import time

# Define ANSI color codes for console text formatting
color_green = "\033[92m"
color_red = "\033[91m"
color_reset = "\033[0m"

# Initialize progress bar assets
base_track = "-" * 10
filled_blocks = 0

# Main loop tracking percentage from 0 to 100
for percentage in range(0, 101):
    time.sleep(0.2)
    
    # Set color threshold: red for 50% and below, green for the rest
    if percentage >= 0 and percentage <= 50:
        color = color_red
    else:
        color = color_green
        
    # Process progress visualization for active steps
    if percentage > 0:
        if percentage % 10 == 0:
            filled_blocks = filled_blocks + 1
            print(f"\r{color}[{base_track.replace('-', '\U000025A0', filled_blocks)}]{percentage:4}%", end="")
        else:
            print(f"\r{color}[{base_track.replace('-', '\U000025A0', filled_blocks)}]{percentage:4}%", end="")
            
    # Process the initial zero state
    elif percentage == 0:
        print(f"\r{color}[{base_track.replace('-', '\U000025A0', filled_blocks)}]{percentage:4}%", end="")

# Reset terminal color formatting to default after completion
print(color_reset)