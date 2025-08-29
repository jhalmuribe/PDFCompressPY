import pikepdf
import subprocess
import os

print(pikepdf.__version__)

input_pdf = "Form_pdf_179405430220625.pdf"
# input_pdf = "conciousness research.pdf"
# input_pdf = "email_Leaseplan.pdf"
# input_pdf = "team.pdf"
# input_pdf = "Copilot learning.pdf"

interim_pdf = input_pdf.replace(".pdf","_")+"interim.pdf"
final_pdf = input_pdf.replace(".pdf","_")+"final.pdf"
final2_pdf = input_pdf.replace(".pdf","_")+"final2.pdf"

# Removes unused objects and metadata
def remove_metadata(input_pdf, output_pdf):
    with pikepdf.open(input_pdf) as pdf:
        pdf.remove_unreferenced_resources() # Removes unused objects and metadata
        pdf.save(output_pdf,compress_streams=True) #basic optimization 
    print(f"Step 1 : remove_metadata PDF saved as {output_pdf}")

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
        print(f"Step 2: Ghostscript compression done → {output_pdf}")
    except subprocess.CalledProcessError as e:
        print(f"Ghostscript failed: {e}")



# more ideas using GhostScript
# 2. Customize Image Downsampling and Compression
# You can set specific image resolutions and compression types for color, grayscale, and monochrome images. This is often the most effective way to further reduce file size, especially for scanned or image-heavy PDFs.

# bash
# gs -q -dNOPAUSE -dBATCH -dSAFER \
# -sDEVICE=pdfwrite \
# -dCompatibilityLevel=1.4 \
# -dPDFSETTINGS=/screen \
# -dEmbedAllFonts=true -dSubsetFonts=true \
# -dColorImageDownsampleType=/Bicubic -dColorImageResolution=100 \
# -dGrayImageDownsampleType=/Bicubic -dGrayImageResolution=100 \
# -dMonoImageDownsampleType=/Subsample -dMonoImageResolution=150 \
# -sOutputFile=output.pdf input.pdf
# Lower the *ImageResolution values for higher compression.

# /Bicubic gives better visual quality than /Subsample.

# 3. Change Color Space (Optional)
# If you can accept grayscale output, converting color images to grayscale saves significant space:

# bash
# gs -sDEVICE=pdfwrite -dCompatibilityLevel=1.4 -dPDFSETTINGS=/screen \
# -sColorConversionStrategy=Gray -dProcessColorModel=/DeviceGray \
# -sOutputFile=output.pdf input.pdf
# This can reduce image data size by up to 75% for CMYK originals.

# 4. Disable Pass-Through for JPEG/JPX Images
# Ensure Ghostscript recompresses all images, even those already in JPEG/JPX format:

# bash
# -dAutoFilterColorImages=false -dColorImageFilter=/DCTEncode \
# -dAutoFilterGrayImages=false -dGrayImageFilter=/DCTEncode \
# -dPassThroughJPEGImages=false -dPassThroughJPXImages=false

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
        print(f"Step max: Ghostscript compression done → {output_pdf}")
    except subprocess.CalledProcessError as e:
        print(f"Ghostscript failed: {e}")



# main processing
remove_metadata(input_pdf, interim_pdf)
compress_with_ghostscript(interim_pdf, final_pdf, quality="screen") 
compress_image_with_ghostscript(interim_pdf, final2_pdf, quality="screen") 

