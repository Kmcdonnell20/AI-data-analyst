import pandas as pd
import os


def get_file_headers(file_path):
    """
    Extract column headers from a CSV or Excel file.

    Args:
        file_path (str): Path to the CSV or Excel file

    Returns:
        dict: Contains 'headers' list, 'file_type', and 'row_count'

    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If file type is not supported
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    # Get file extension
    file_extension = os.path.splitext(file_path)[1].lower()

    try:
        # Read file based on extension
        if file_extension == '.csv':
            df = pd.read_csv(file_path)
            file_type = 'CSV'
        elif file_extension in ['.xlsx', '.xls']:
            df = pd.read_excel(file_path)
            file_type = 'Excel'
        else:
            raise ValueError(f"Unsupported file type: {file_extension}. Only CSV and Excel files are supported.")

        # Extract headers and metadata
        headers = df.columns.tolist()
        row_count = len(df)

        return {
            'headers': headers,
            'file_type': file_type,
            'row_count': row_count,
            'column_count': len(headers)
        }

    except Exception as e:
        raise Exception(f"Error reading file: {str(e)}")


def get_file_summary(file_path):
    """
    Get a detailed summary of the file including headers and sample data.

    Args:
        file_path (str): Path to the CSV or Excel file

    Returns:
        dict: Contains headers, data types, sample rows, and statistics
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    file_extension = os.path.splitext(file_path)[1].lower()

    try:
        # Read file
        if file_extension == '.csv':
            df = pd.read_csv(file_path)
        elif file_extension in ['.xlsx', '.xls']:
            df = pd.read_excel(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_extension}")

        # Build detailed summary
        summary = {
            'file_name': os.path.basename(file_path),
            'headers': df.columns.tolist(),
            'data_types': df.dtypes.astype(str).to_dict(),
            'row_count': len(df),
            'column_count': len(df.columns),
            'sample_rows': df.head(3).to_dict('records'),  # First 3 rows as example
            'missing_values': df.isnull().sum().to_dict()
        }

        return summary

    except Exception as e:
        raise Exception(f"Error reading file: {str(e)}")


def format_headers_for_ai(file_path):
    """
    Format file headers in a way that's easy for AI to understand.

    Args:
        file_path (str): Path to the CSV or Excel file

    Returns:
        str: Formatted string describing the file structure
    """
    try:
        info = get_file_headers(file_path)

        output = f"File Type: {info['file_type']}\n"
        output += f"Total Rows: {info['row_count']}\n"
        output += f"Total Columns: {info['column_count']}\n\n"
        output += "Available Columns:\n"

        for i, header in enumerate(info['headers'], 1):
            output += f"  {i}. {header}\n"

        return output

    except Exception as e:
        return f"Error: {str(e)}"


# Example usage (you can uncomment to test):
# if __name__ == "__main__":
#     file_path = "../data/your_file.csv"
#
#     # Get basic headers
#     headers = get_file_headers(file_path)
#     print("Headers:", headers)
#
#     # Get detailed summary
#     summary = get_file_summary(file_path)
#     print("\nSummary:", summary)
#
#     # Get AI-friendly format
#     ai_format = format_headers_for_ai(file_path)
#     print("\nAI Format:\n", ai_format)
