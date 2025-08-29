import pikepdf
import subprocess
import os

print(pikepdf.__version__)

# input_pdf = "Form_pdf_179405430220625.pdf"
# # input_pdf = "conciousness research.pdf"
# # input_pdf = "email_Leaseplan.pdf"
# # input_pdf = "team.pdf"
# # input_pdf = "Copilot learning.pdf"

# interim_pdf = input_pdf.replace(".pdf","_")+"interim.pdf"
# final_pdf = input_pdf.replace(".pdf","_")+"final.pdf"
# final2_pdf = input_pdf.replace(".pdf","_")+"final2.pdf"

# Removes unused objects and metadata
def remove_metadata(input_pdf, output_pdf):
    with pikepdf.open(input_pdf) as pdf:
        pdf.remove_unreferenced_resources() # Removes unused objects and metadata
        pdf.save(output_pdf,compress_streams=True) #basic optimization 
    #print(f"Step 1 : remove_metadata PDF saved as {output_pdf}")

# compression using ghostscript
def compress_with_ghostscript(input_pdf, output_pdf, quality='screen'):
    gs_executable = "gswin64c"
    gs_command = [
        gs_executable,
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",
        f"-dPDFSETTINGS=/{quality}",
        "-dNOPAUSE",
        "-dQUIET",
        "-dBATCH",
        f"-sOutputFile={output_pdf}",
        input_pdf
    ]
    try:
        subprocess.run(gs_command, check=True)
        #print(f"Step 2: Ghostscript compression done → {output_pdf}")
    except subprocess.CalledProcessError as e:
        print(f"Ghostscript failed: {e}")


# 6. Combine All for Maximum Compression
def compress_image_with_ghostscript(input_pdf, output_pdf, quality='screen'):
    gs_executable = "gswin64c"
    gs_command = [
        gs_executable,
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",
        f"-dPDFSETTINGS=/{quality}",
        "-dNOPAUSE",
        "-dQUIET",
        "-dBATCH",
        "-dSAFER",
        "-dEmbedAllFonts=true",
        "-dSubsetFonts=true",
        "-dColorImageDownsampleType=/Bicubic",
        "-dColorImageResolution=72",
        "-dGrayImageDownsampleType=/Bicubic",
        "-dGrayImageResolution=72",
        "-dMonoImageDownsampleType=/Subsample",
        "-dMonoImageResolution=150",
        "-dAutoFilterColorImages=false",
        "-dColorImageFilter=/DCTEncode",
        "-dAutoFilterGrayImages=false -dGrayImageFilter=/DCTEncode",
        "-dPassThroughJPEGImages=false -dPassThroughJPXImages=false",
        "-dDetectDuplicateImages=true",
        f"-sOutputFile={output_pdf}",
        input_pdf
    ]
    try:
        subprocess.run(gs_command, check=True)
        #print(f"Step max: Ghostscript compression done → {output_pdf}")
    except subprocess.CalledProcessError as e:
        print(f"Ghostscript failed: {e}")


def print_result(input, output):
    inputSize = os.path.getsize(input)
    outputSize = os.path.getsize(output)
    benefit = inputSize - outputSize
    efficiency = benefit/inputSize*100
    efficiency = round(efficiency, 2)  # rounds efficiency to 2 decimal places
    print(f"{input} : original size {inputSize/1000} KB, final size : {outputSize/1000} KB, reduction= {efficiency} %")
   


def process_pdf(file_path):
    # main processing
    #print(f"Processing: {file_path}")
    input_pdf = file_path
    interim_pdf = input_pdf.replace(".pdf","_")+"interim.pdf"
    final_pdf = input_pdf.replace(".pdf","_")+"final.pdf"
    final2_pdf = input_pdf.replace(".pdf","_")+"final2.pdf"
    remove_metadata(input_pdf, interim_pdf)
    # compress_with_ghostscript(interim_pdf, final_pdf, quality="screen") 
    compress_image_with_ghostscript(interim_pdf, final_pdf, quality="screen")
    os.remove(interim_pdf)
    print_result(input_pdf,final_pdf)
    
    

folder_path = "./Input_Anu"  # Change this to your folder

for root, dirs, files in os.walk(folder_path):
    for file in files:
        if file.lower().endswith('.pdf'):
            # full_path = os.path.join(root, file)
            process_pdf(folder_path+ "/"+file)