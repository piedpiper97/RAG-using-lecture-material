
from llama_index.core import SimpleDirectoryReader  #document loader
#Converting pdfs to txt files
documents = SimpleDirectoryReader("path/to/exported_notes").load_data()