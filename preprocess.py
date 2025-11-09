from tika import parser
import os
import glob
import warnings
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore

def extract_transform_load_pipeline(root_dir:str):
    docx_paths = glob.glob(f"**.docx", root_dir=root_dir)
    db = []
      
    for i, filename in enumerate(docx_paths):
        filepath = os.path.join(root_dir, filename)
        
        parsed_docx = parser.from_file(filepath)
        content = parsed_docx["content"]
        metadata = parsed_docx["metadata"]
        
        if not content:
            content = ""
            
        content = content.replace("\n", "")
        print(f"Loading... {i + 1}/{len(docx_paths)} - filepath: {filepath}")
        
        try: 
            updated_metadata = {
                "name": filename,
                "docx-creation": metadata["dcterms:created"],
                "word-count": metadata["meta:word-count"],
            }

        except:
            updated_metadata = {"name": filename}
            
        preprocessed_docx = Document(page_content=content, metadata=updated_metadata)
        # Removing Extra White Space, action verbs
        db.append(preprocessed_docx)
        
        # Taking these documents, could we extract the most relevant information using a LLM?

    return db 

if __name__ == "__main__":
    warnings.filterwarnings("ignore")
    
    downloads_path = os.path.join(os.path.expanduser("~"), "Downloads")
    db = extract_transform_load_pipeline(downloads_path)
    
    print(db)
    
    