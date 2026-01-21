import os
import pandas as pd
from anthropic import Anthropic
from dotenv import load_dotenv
from tools.analysis_tools import get_file_headers, get_file_summary, format_headers_for_ai


class DataAnalystAI:
    """
    Automated Data Analyst Agent powered by Claude AI.
    """

    def __init__(self):
        """Initialize the AI analyst with API credentials."""
        # Load environment variables
        load_dotenv()
        self.api_key = os.getenv('ANTHROPIC_API_KEY')

        if not self.api_key or self.api_key == 'your_api_key_here':
            raise ValueError(
                "Please set your ANTHROPIC_API_KEY in the .env file.\n"
                "Get your API key from: https://console.anthropic.com/settings/keys"
            )

        # Configure Claude
        self.client = Anthropic(api_key=self.api_key)

        # Store current data context
        self.current_file = None
        self.df = None
        self.file_info = None

    def load_file(self, file_path):
        """
        Load a CSV or Excel file into memory.

        Args:
            file_path (str): Path to the file
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        file_extension = os.path.splitext(file_path)[1].lower()

        try:
            # Load the data
            if file_extension == '.csv':
                self.df = pd.read_csv(file_path)
            elif file_extension in ['.xlsx', '.xls']:
                self.df = pd.read_excel(file_path)
            else:
                raise ValueError(f"Unsupported file type: {file_extension}")

            self.current_file = file_path
            self.file_info = get_file_summary(file_path)

            print(f"\n✓ Successfully loaded: {os.path.basename(file_path)}")
            print(f"  Rows: {len(self.df)}, Columns: {len(self.df.columns)}")
            print(f"  Columns: {', '.join(self.df.columns.tolist())}\n")

        except Exception as e:
            raise Exception(f"Error loading file: {str(e)}")

    def analyze_query(self, user_question):
        """
        Analyze user's question and perform the requested analysis.

        Args:
            user_question (str): The user's natural language question

        Returns:
            str: Analysis results
        """
        if self.df is None:
            return "Error: No file loaded. Please load a file first using load_file()."

        # Handle common exploratory questions directly
        question_lower = user_question.lower()
        if any(phrase in question_lower for phrase in ['what information', 'what data', 'what is on', 'show me the data', 'what does this contain']):
            summary = f"""
📊 Dataset Summary:
-----------------
Columns: {', '.join(self.df.columns.tolist())}
Total Rows: {len(self.df)}

Sample Data (first 5 rows):
{self.df.head(5).to_string()}

Data Types:
{self.df.dtypes.to_string()}
"""
            return summary

        # Create context for the AI
        context = f"""
You are a data analyst AI assistant. You have access to a dataset with the following structure:

{format_headers_for_ai(self.current_file)}

Sample data (first 3 rows):
{self.df.head(3).to_string()}

User Question: {user_question}

IMPORTANT RULES:
1. Generate ONLY ONE LINE of Python code - a single expression
2. NO imports, NO print statements, NO multiple lines
3. The dataframe is already loaded as 'df'
4. Return the value directly, not a print statement

Examples:
- "What's the total sales?" -> df['Total'].sum()
- "Average price by category?" -> df.groupby('Category')['Price'].mean()
- "How many products?" -> len(df)
- "Show first 5 rows" -> df.head(5)
- "What columns?" -> df.columns.tolist()
- "Show all data" -> df.to_string()

Generate ONE LINE of code (no markdown, no explanations):
"""

        try:
            # Ask Claude to generate analysis code
            response = self.client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=1024,
                messages=[
                    {"role": "user", "content": context}
                ]
            )

            code = response.content[0].text.strip()

            # Clean up code (remove markdown if present)
            if code.startswith('```'):
                code = code.split('```')[1]
                if code.startswith('python'):
                    code = code[6:]
                code = code.strip()

            # Remove any line breaks or multiple statements
            code_lines = [line.strip() for line in code.split('\n') if line.strip() and not line.strip().startswith('#')]
            if len(code_lines) > 1:
                # Take only the last meaningful line
                code = code_lines[-1]
            else:
                code = code_lines[0] if code_lines else code

            print(f"\n[AI Generated Code]: {code}\n")

            # Execute the code safely
            result = eval(code, {"df": self.df, "pd": pd})

            return result

        except Exception as e:
            return f"Error analyzing question: {str(e)}\nTry rephrasing your question or asking something more specific."

    def chat(self):
        """
        Start an interactive chat session with the AI analyst.
        """
        print("=" * 60)
        print("  AUTOMATED DATA ANALYST AI")
        print("  Powered by Claude AI")
        print("=" * 60)

        if self.current_file is None:
            print("\nNo file loaded. Please load a file first.")
            return

        print("\nAsk me questions about your data!")
        print("Type 'quit' or 'exit' to end the session.\n")

        while True:
            try:
                user_input = input("You: ").strip()

                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("\nGoodbye! Thanks for using the Data Analyst AI.\n")
                    break

                if not user_input:
                    continue

                # Get analysis
                result = self.analyze_query(user_input)

                # Display result
                print(f"\nAI: {result}\n")
                print("-" * 60 + "\n")

            except KeyboardInterrupt:
                print("\n\nSession ended by user.\n")
                break
            except Exception as e:
                print(f"\nError: {str(e)}\n")


def main():
    """Main function to run the Data Analyst AI."""
    try:
        # Initialize the AI
        analyst = DataAnalystAI()

        # Load a sample file (change this to your file path)
        file_path = "data/sample_sales.csv"

        if os.path.exists(file_path):
            analyst.load_file(file_path)
            analyst.chat()
        else:
            print(f"Sample file not found: {file_path}")
            print("Please place a CSV or Excel file in the 'data/' folder.")

    except Exception as e:
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    main()
