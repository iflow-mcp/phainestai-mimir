#!/usr/bin/env python
"""
MCP Server entry point for uvx/npx execution.

This script initializes Django and runs the MCP server with stdio transport.
"""
import os
import sys
import argparse


def main():
    """Run the MCP server."""
    parser = argparse.ArgumentParser(description='MCP Server')
    parser.add_argument('--user', type=str, default='testuser',
                        help='Username for MCP context')
    args = parser.parse_args()
    
    # Set Django settings
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mimir.settings")
    
    # Initialize Django
    import django
    django.setup()
    
    # Get user from database
    from django.contrib.auth import get_user_model
    User = get_user_model()
    try:
        user = User.objects.get(username=args.user)
    except User.DoesNotExist:
        print(f"Error: User '{args.user}' not found in database", file=sys.stderr)
        sys.exit(1)
    
    # Set user context
    from mcp_integration.context import set_current_user
    set_current_user(user)
    
    # Import MCP tools
    from mcp_integration.tools import initialize_mcp
    
    # Initialize and run MCP server
    mcp = initialize_mcp()
    mcp.run(transport="stdio", show_banner=False, log_level="ERROR")


if __name__ == "__main__":
    main()