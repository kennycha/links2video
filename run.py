#!/usr/bin/env python3
"""
Project execution script
"""
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(
        description="Convert YouTube URL links into a single video",
        prog="links2video"
    )
    
    subparsers = parser.add_subparsers(dest='mode', help='Execution mode')
    
    # Server mode
    server_parser = subparsers.add_parser('server', help='Run FastAPI server')
    server_parser.add_argument('--host', default='0.0.0.0', help='Server host (default: 0.0.0.0)')
    server_parser.add_argument('--port', type=int, default=8000, help='Server port (default: 8000)')
    
    # CLI mode
    cli_parser = subparsers.add_parser('cli', help='Process directly in CLI mode')
    cli_parser.add_argument('text_name', help='Text filename in inputs/ directory (e.g., 2024.04.txt)')
    
    args = parser.parse_args()
    
    if not args.mode:
        parser.print_help()
        sys.exit(1)
    
    if args.mode == 'server':
        from src.links2video.main import run_server
        run_server(host=args.host, port=args.port)
    elif args.mode == 'cli':
        from src.links2video.main import run_cli
        run_cli(args.text_name)

if __name__ == "__main__":
    main()