Contents:
cover.png — harmless image

stego.png — image with the benign payload (a simple carrier)

extractor.py — extracts extracted_payload.py from stego.png

payload_simulator.py — source of the payload

run_demo.sh / run_demo.bat 

Method used:
Dis is google definition:
The "append steganography" image method is a straightforward technique for hiding data within an 
image file by directly adding the secret data to the end of the image file. 
This method leverages the fact that many image formats, particularly JPEGs, 
can still be displayed correctly even with extra data appended to their end, 
as the image viewer typically stops reading the file at the end-of-image marker.

Toolss:
Now visit this site -
https://hexed.it      (This give you info if you upload the stego.png)
Now if you have linux install zsteg or binwalk (for png specially or any other lossless compression files)

Use Steghide(works with windows as well) if you are changing image to say Jpeg then use this tool for analyses and extraction and also to append if you need it.
but prefer appending data using hexed.it cause its easy imo ...

Now say you want to change the code simply append it to image(stego.png) the extractor will do its job but ensure the code is error free..

GGS then...


