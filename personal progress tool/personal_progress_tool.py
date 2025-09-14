# Define the file name
file_name = "previous_experience.txt"

# Define the content to write
content_to_write = [
    'athleticism, 0',
    'intelligence, 0',
    'social, 0',
    'endurance, 0',
    'vitality, 0',
    'creativity, 0',
    'job, 0',
    'writing, 0',
    'cooking, 0',
    'choresm, 0'
]

# Open the file in write mode ('w') and write the content
# 'w' mode will create the file if it doesn't exist, or overwrite it if it does.
with open(file_name, 'w') as file:
    for line in content_to_write:
        file.write(line + "\n")  # Add a newline character to separate lines

print(f"Content successfully written to '{file_name}'.")

