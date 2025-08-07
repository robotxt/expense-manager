# Data Manager Processor

An AI-powered tool for extracting and processing expense data from PDF documents (bank statements, receipts, invoices) and converting them into structured CSV format.

## Features

- 🔒 **Secure PDF Processing**: Handles password-protected PDF documents
- 🤖 **AI-Powered Extraction**: Uses OpenAI GPT-4o-mini to intelligently extract expense data
- 📊 **Structured Output**: Converts unstructured PDF data into clean CSV format
- 💳 **Comprehensive Data Fields**: Extracts dates, vendors, amounts, categories, payment methods, and more
- 🔧 **Easy Integration**: Simple command-line interface and modular design

## Installation

This project uses [uv](https://docs.astral.sh/uv/) for dependency management. Make sure you have `uv` installed.

```bash
# Clone the repository
git clone <repository-url>
cd data-manager-processor

# Install dependencies
uv sync
```

## Configuration

Set up your OpenAI API key as an environment variable:

```bash
export OPENAI_API_KEY="your-openai-api-key-here"
```

## Usage

### Command Line Interface

```bash
# Basic usage
uv run main.py --path=./path/to/your/document.pdf

# With password-protected PDF
uv run main.py --path=./path/to/your/document.pdf --pwd=your-password
```

### Parameters

- `--path`: Path to the PDF file to process (required)
- `--pwd`: Password for encrypted PDF files (optional)

### Example

```bash
# Process a bank statement
uv run main.py --path=./sources/bank_statement.pdf --pwd=123456
```

## Output

The tool generates a CSV file (`output.csv`) with the following columns:

- **date**: Transaction date (ISO format: MM-DD-YYYY)
- **vendor**: Merchant or vendor name
- **category**: Expense category (if available)
- **description**: Item or transaction description
- **amount**: Transaction amount
- **tax**: Tax amount (if specified)
- **total**: Total amount (can be positive or negative)
- **payment_method**: Payment method used
- **receipt_number**: Receipt or invoice number
- **card_number**: Card number (if available)

## Project Structure

```
data-manager-processor/
├── main.py                 # Main entry point
├── extractor/
│   ├── extract.py          # Core extraction logic
│   ├── models.py           # Pydantic data models
│   └── ai/
│       ├── openai_fn.py    # OpenAI integration
│       └── constants.py    # AI prompts and constants
├── sources/                # Sample PDF files
├── output.csv             # Generated output file
├── pyproject.toml         # Project dependencies
├── Makefile               # Development commands
└── README.md              # This file
```

## Data Models

The application uses Pydantic models for data validation:

### Expense Model
```python
class Expense(BaseModel):
    date: Optional[str]
    vendor: str
    category: Optional[str]
    description: str
    amount: float
    tax: Optional[float]
    total: float
    payment_method: Optional[str]
    receipt_number: Optional[str]
    card_number: Optional[str]
```

### ExpenseReport Model
```python
class ExpenseReport(BaseModel):
    expenses: List[Expense]
```

## Development

### Testing

Use the provided Makefile commands to test with sample files:

```bash
# Test with RCBC bank statement
make test_rcbc

# Test with UB bank statement
make test_ub
```

### Adding New PDF Sources

1. Place your PDF files in the `sources/` directory
2. Add a new target in the `Makefile` if needed
3. Run the processor with appropriate parameters

### Code Quality

The project uses flake8 for code linting with a maximum line length of 120 characters.

```bash
# Install development dependencies
uv sync --group dev

# Run linting
flake8 .
```

## Requirements

- Python ≥ 3.12
- OpenAI API key
- Dependencies listed in `pyproject.toml`:
  - openai ≥ 1.86.0
  - pdfplumber ≥ 0.11.7
  - pycryptodome ≥ 3.23.0
  - pypdf2 ≥ 3.0.1

## How It Works

1. **PDF Text Extraction**: Uses `pdfplumber` to extract text from PDF documents, handling password protection
2. **AI Processing**: Sends extracted text to OpenAI GPT-4o-mini with structured prompts to identify expense data
3. **Data Validation**: Uses Pydantic models to ensure data integrity and type safety
4. **CSV Generation**: Converts structured data into CSV format for easy analysis and import

## Error Handling

The application includes robust error handling for:
- File not found errors
- Password-protected PDF access
- OpenAI API connection issues
- Data validation errors

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## License

[Add your license information here]

## Support

For issues and questions, please [create an issue](link-to-issues) in the repository.