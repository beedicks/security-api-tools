import PyPDF2
import docx
import os
import zipfile
import json
import xml.dom.minidom
from datetime import datetime

# Extract metadata from PDF files #
def extract_pdf_metadata(file_path):
    with open(file_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        metadata = pdf_reader.metadata
        
        if metadata is None:
            return {}
            
        # Build metadata list #
        meta_dict = {
            "Title": metadata.get('/Title', ''),
            "Author": metadata.get('/Author', ''),
            "Subject": metadata.get('/Subject', ''),
            "Creator": metadata.get('/Creator', ''),
            "Producer": metadata.get('/Producer', ''),
            "CreationDate": metadata.get('/CreationDate', ''),
            "ModDate": metadata.get('/ModDate', ''),
            "Pages": len(pdf_reader.pages)
        }
                    
        return meta_dict

# Extract metadata from DOCX file #
def extract_docx_metadata(file_path):
    doc = docx.Document(file_path)
    core_props = doc.core_properties
    
    return {
        "Title": core_props.title or '',
        "Author": core_props.author or '',
        "Subject": core_props.subject or '',
        "Keywords": core_props.keywords or '',
        "Created": str(core_props.created) if core_props.created else '',
        "Modified": str(core_props.modified) if core_props.modified else '',
        "LastModifiedBy": core_props.last_modified_by or '',
        "Revision": core_props.revision or '',
        "Category": core_props.category or '',
    }

# Extract metadata with XML #
def extract_docx_metadata_raw(file_path):
    meta_dict = {}
    
    with zipfile.ZipFile(file_path) as docx_zip:
        
        if 'docProps/core.xml' in docx_zip.namelist():
            with docx_zip.open('docProps/core.xml') as core_xml:
                dom = xml.dom.minidom.parse(core_xml)
                core_props = dom.documentElement
                
                
                for tag in ['dc:title', 'dc:creator', 'dc:description', 'dc:subject']:
                    elements = core_props.getElementsByTagName(tag)
                    if elements and elements[0].firstChild:
                        prop_name = tag.split(':')[1]
                        meta_dict[prop_name] = elements[0].firstChild.nodeValue
                        
    return meta_dict

# Extract metadata based on file type #
def extract_metadata(file_path):
    if not os.path.exists(file_path):
        return {"error": f"Not found: {file_path}"}
    
    file_extension = os.path.splitext(file_path)[1].lower()
    file_info = {
        "file_name": os.path.basename(file_path),
        "file_path": os.path.abspath(file_path),
        "file_size": os.path.getsize(file_path),
        "file_extension": file_extension,
        "last_modified": str(datetime.fromtimestamp(os.path.getmtime(file_path)))
    }
    
    metadata = {}
    
    try:
        if file_extension == '.pdf':
            metadata = extract_pdf_metadata(file_path)
        elif file_extension == '.docx':
            try:
                metadata = extract_docx_metadata(file_path)
            except Exception:
                metadata = extract_docx_metadata_raw(file_path)
        else:
            metadata = {"error": f"Unsupported file type: {file_extension}"}
            
    except Exception as x:
        metadata = {"error": f"Error: {str(x)}"}
    
    # Combine file info with extracted metadata #
    result = {**file_info, "metadata": metadata}
    return result

# Dump to JSON file #
def save_to_json(data, file_path):
    
    directory = os.path.dirname(file_path)
    base_name = os.path.splitext(os.path.basename(file_path))[0]
    
    
    output_path = os.path.join(directory, f"{base_name}_metadata.json")
    
    with open(output_path, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, indent=4, ensure_ascii=False)
        
    return output_path

# Main function if executing directly #
def main():
    file_path = input("Enter file path: ")
    metadata = extract_metadata(file_path)
    saved_path = save_to_json(metadata, file_path)
    print(f"Saved to {saved_path}")

if __name__ == "__main__":
    main()