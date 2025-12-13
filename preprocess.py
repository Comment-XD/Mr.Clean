from tika import parser
import os
import glob
import warnings
from typing import List

from langchain_core.documents import Document
from transformers import pipeline

def extract_transform_load_pipeline(root_dir:str, 
                                    verbose:bool=True, 
                                    summarize:bool=False) -> List[Document]:
    
    docx_paths = glob.glob(f"**.docx", root_dir=root_dir)
    
    # need to do research on what type of summarization is best
    summarize_model = pipeline("summarization")
    db = []
      
    for i, filename in enumerate(docx_paths):
        filepath = os.path.join(root_dir, filename)
        
        parsed_docx = parser.from_file(filepath)
        content = parsed_docx["content"]
        metadata = parsed_docx["metadata"]
        
        if not content:
            print(filepath, "Error")
            content = ""
        
        content = content.replace("\n", "")
        
        if verbose:
            print(f"Loading... {i + 1}/{len(docx_paths)} - filepath: {filepath}")
        
        try: 
            updated_metadata = {
                "name": filename,
                "docx-creation": metadata["dcterms:created"],
                "word-count": metadata["meta:word-count"],
                "file_path": filepath
            }

        except:
            updated_metadata = {"name": filename}
            
        preprocessed_docx = Document(page_content=content, metadata=updated_metadata)
        # Removing Extra White Space, action verbs
        db.append(preprocessed_docx)
    
    if summarize: 
        contexts = [f"{doc.metadata["name"]}{doc.page_content}" for doc in db]
        contexts = summarize_model(
            contexts,
            max_length=150,
            min_length=50,
            do_sample=False
        )
        
        print(contexts)

    return db 

if __name__ == "__main__":
    warnings.filterwarnings("ignore")
    
    downloads_path = os.path.join(os.path.expanduser("~"), "Downloads")
    # Later store the files 
    db = extract_transform_load_pipeline(downloads_path)
    # Store the files later
    
    print(db[0])
    
    