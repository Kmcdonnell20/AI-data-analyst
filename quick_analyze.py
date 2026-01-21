#!/usr/bin/env python3
"""
Quick Analyze Script - Analyze any CSV file quickly

Usage:
    python quick_analyze.py data/your_file.csv

Or edit the file_path variable below and run:
    python quick_analyze.py
"""

import sys
from main import DataAnalystAI

def quick_analyze(file_path):
    """Quickly analyze any CSV file"""

    try:
        # Initialize AI
        analyst = DataAnalystAI()

        # Load the file
        analyst.load_file(file_path)

        print("\n" + "="*70)
        print("  🎯 FILE LOADED SUCCESSFULLY!")
        print("="*70)

        # Start interactive chat
        print("\n💡 TIP: Try questions like:")
        print("   - 'What columns do we have?'")
        print("   - 'What's the average of [column]?'")
        print("   - 'Show me the top 5 rows'")
        print("   - 'How many rows are there?'")
        print("\n   Type 'quit' to exit\n")

        analyst.chat()

    except FileNotFoundError:
        print(f"\n❌ Error: File not found: {file_path}")
        print("   Make sure the file exists in the data/ folder\n")
    except Exception as e:
        print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    # Check if file path provided as argument
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        # Default file - CHANGE THIS to analyze your file
        file_path = "data/sample_sales.csv"
        print(f"\n📝 No file specified, using default: {file_path}")
        print(f"   To analyze your file, run: python {sys.argv[0]} data/your_file.csv\n")

    quick_analyze(file_path)
