import os
from src.cli import CLI
from src.api_client import APIClient


def main():
    # Initialize CLI
    cli = CLI({})
    
    # Initialize API client with key from environment
    api_key = os.getenv('API_KEY')
    if not api_key:
        raise ValueError('API_KEY environment variable not set')
    api_client = APIClient(api_key)
    
    # Run CLI
    cli.run()
    return 0

if __name__ == '__main__':
    main()