# PDF RAG Chatbot 📚🤖

A powerful semantic search engine built with Streamlit and LangChain that allows you to chat with your PDF documents using Google's Gemini AI.

## Features ✨

- 📄 Upload and process PDF documents of any length
- 🔍 Smart semantic search using vector embeddings
- 💬 Interactive chat interface
- 🧠 Powered by Google Gemini 2.5 Flash
- ⚡ Fast retrieval with in-memory vector storage
- 📊 Smart document chunking for optimal performance

## Prerequisites 📋

- Python 3.8 or higher
- Google API Key (Gemini)
- LangChain API Key (optional, for tracing)

## Installation 🚀

1. **Clone the repository**
   ```bash
   git clone https://github.com/keshavarora2005/pdf-rag-chatbot.git
   cd pdf-rag-chatbot
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   LANGCHAIN_API_KEY=your_langchain_api_key_here
   ```

## Getting API Keys 🔑

### Google API Key (Required)
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the key to your `.env` file

### LangChain API Key (Optional)
1. Go to [LangChain Smith](https://smith.langchain.com/)
2. Sign up/Login
3. Go to Settings → API Keys
4. Create a new API key
5. Copy the key to your `.env` file

## Usage 💻

1. **Run the application**
   ```bash
   streamlit run app.py
   ```

2. **Upload a PDF**
   - Use the sidebar to upload your PDF file
   - Click "Process PDF" button

3. **Ask Questions**
   - Type your questions in the chat input
   - Get AI-powered answers based on your document

## How It Works 🔧

1. **Document Processing**: PDFs are split into manageable chunks
2. **Embedding Creation**: Text chunks are converted to vector embeddings
3. **Vector Storage**: Embeddings are stored in an in-memory vector database
4. **Retrieval**: User questions retrieve the most relevant chunks
5. **Answer Generation**: Gemini AI generates answers based on retrieved context

## Project Structure 📁

```
pdf-rag-chatbot/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (create this)
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## Technologies Used 🛠️

- **Streamlit**: Web interface
- **LangChain**: RAG framework
- **Google Gemini**: Large Language Model
- **PyPDF**: PDF processing
- **Vector Store**: In-memory semantic search

## Configuration ⚙️

You can modify these parameters in `app.py`:

- `chunk_size`: Size of text chunks (default: 1000)
- `chunk_overlap`: Overlap between chunks (default: 200)
- `k`: Number of chunks to retrieve (default: 3)
- `model`: Gemini model version (default: gemini-2.5-flash)

## Troubleshooting 🔍

**Issue**: PDF not processing
- Ensure your PDF is not corrupted
- Check if the PDF has selectable text (not just images)

**Issue**: No answers generated
- Verify your Google API key is correct
- Check your internet connection
- Ensure the PDF was processed successfully

**Issue**: Out of memory errors
- Try processing smaller PDFs
- Reduce chunk_size in the code

## Contributing 🤝

Contributions are welcome! Please feel free to submit a Pull Request.

## License 📄

This project is open source and available under the MIT License.

## Acknowledgments 🙏

- Google for Gemini AI
- LangChain for the RAG framework
- Streamlit for the web interface

## Contact 📧

For questions or suggestions, please open an issue on GitHub.

---

Made with ❤️ using Streamlit and LangChain
