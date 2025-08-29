import pikepdf
import ghostscript
print("Ghostscript is installed and ready!")

def compress_pdf(input_path, output_path):
    # Open the existing PDF
    with pikepdf.open(input_path) as pdf:
        pdf.remove_unreferenced_resources()
        # Optimize the PDF (compress object streams, remove junk)
        pdf.save(output_path, compress_streams=True)
    print(f"Compressed PDF saved to: {output_path}")

if __name__ == "__main__":
    input_file = "conciousness research.pdf"
    # input_pdf = "email_Leaseplan.pdf"

    output_file = input_file.replace(".pdf","_")+"interim.pdf"
    compress_pdf(input_file, output_file)
