#!/usr/bin/env python3
"""
Safe Dial Puzzle Solver
The dial has numbers 0-99, starts at 50.
Count how many times the dial passes through 0 during rotations.
"""

def solve_safe_dial(filename):
    # Read rotations from file
    with open(filename, 'r') as f:
        rotations = [line.strip() for line in f if line.strip()]
    
    position = 50
    zero_count = 0
    
    print(f"Starting position: {position}")
    print("-" * 50)
    
    # Process each rotation
    for i, rotation in enumerate(rotations, 1):
        direction = rotation[0]
        distance = int(rotation[1:])
        
        # Calculate crossings and new position
        if direction == 'R':
            crossings = (position + distance) // 100
            position = (position + distance) % 100
        else:  # direction == 'L'
            if position == 0:
                crossings = distance // 100  # Only count full cycles, not starting at 0
            else:
                crossings = (distance - position) // 100 + 1 if distance >= position else 0
            position = (position - distance) % 100
        
        # Add crossings to count
        zero_count += crossings
        if crossings > 0:
            print(f"Rotation {i}: {rotation} -> {position} *** CROSSED {crossings}x - Total: {zero_count} ***")
    q
    print("-" * 50)
    print(f"\nTotal times dial passed through 0: {zero_count}")
    print(f"Final position: {position}")
    print(f"\n🔓 PASSWORD: {zero_count}")
    
    return zero_count

if __name__ == "__main__":
    answer = solve_safe_dial("code.py")
