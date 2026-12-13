
#!/usr/bin/env python
import os
import sys

# Main function to execute Django commands
def main():
    # Set the settings file location
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Members.settings')

    from django.core.management import execute_from_command_line

    # Execute the command entered in terminal
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
