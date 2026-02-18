import os
import time
import PyPDF2
import json

path = "C:\\Users\\ASUS\\Downloads\\Research Paper.pdf"
filename = path

if not os.path.exists(filename):
    print("File does not exist.")
    exit()

if not filename.lower().endswith(".pdf"):
    print("Only PDF files are allowed.")
    exit()

file_stats = os.stat(filename)

file_size = file_stats.st_size
creation_time = time.ctime(file_stats.st_ctime)
modification_time = time.ctime(file_stats.st_mtime)
absolute_path = os.path.abspath(filename)


with open(filename, "rb") as file:
    reader = PyPDF2.PdfReader(file)

    metadata = reader.metadata

    pdf_creation_date = metadata.get("/CreationDate")
    pdf_mod_date = metadata.get("/ModDate")
    producer = metadata.get("/Producer")
    creator = metadata.get("/Creator")

    num_pages = len(reader.pages)
    is_encrypted = reader.is_encrypted

pdf_metadata = {
    "File_Path": absolute_path,
    "File_Size_Bytes": file_size,
    "OS_Creation_Time": creation_time,
    "OS_Modification_Time": modification_time,
    "PDF_Internal_Creation_Date": pdf_creation_date,
    "PDF_Internal_Modification_Date": pdf_mod_date,
    "Producer": producer,
    "Creator": creator,
    "Number_of_Pages": num_pages,
    "Encrypted": is_encrypted
}

with open("metadata_output.json", "w") as json_file:
    json.dump(pdf_metadata, json_file, indent=4)

print("Metadata extracted successfully!")
print("Saved as metadata_output.json")
