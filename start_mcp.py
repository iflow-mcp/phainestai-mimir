#!/usr/bin/env python
"""
MCP Server launcher script.
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import and run main
from mcp_integration.__main__ import main
if __name__ == "__main__":
    main()