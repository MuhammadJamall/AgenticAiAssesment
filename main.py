import os
import json
from groq import Groq
import os
import json
import re
from dotenv import load_dotenv
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings


client = Groq(api_key=os.environ.get("GROQ_API_KEY"))



