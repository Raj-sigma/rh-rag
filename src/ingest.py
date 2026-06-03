from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict
from marker.output import text_from_rendered
import os

def markdowncreate(file):
    loc = "processed/" + file
    if os.path.exists(loc):
        f = open(loc + '/text.md','r')
        return f.read()
    else:
        converter = PdfConverter(
            artifact_dict = create_model_dict(),
        )
        rendered = converter('data/' + file)
        text, _, images = text_from_rendered(rendered)
        os.makedirs(loc)
        f = open(loc + '/text.md', 'w')
        f.write(text)
        return text