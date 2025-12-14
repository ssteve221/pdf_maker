# pdf_maker

A simple Flask application that converts user input (Title, Author, Content) into a downloadable PDF document using `wkhtmltopdf`.

## Features
- 📝 Web Interface to input document details.
- 🚀 API Endpoint for programmatic PDF generation.
- 🎨 Custom CSS formatting for professional-looking PDFs.
- 🛡️ Error handling for seamless user experience.

## Prerequisites
Before running this project, you must install **wkhtmltopdf**, the engine that renders the PDFs.

- **Windows:** Download from [wkhtmltopdf.org](https://wkhtmltopdf.org/downloads.html).
- **macOS:** `brew install wkhtmltopdf`
- **Linux:** `sudo apt-get install wkhtmltopdf`

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ssteve221/pdf_maker
   cd pdf-generator
