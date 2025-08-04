from autogen import register_function
from PIL import Image
import base64
import io
@register_function
def analysize_medical_image(image_base64:str,file_name:str="") -> str:
    try:
        image_data=base64.b64decode(image_base64)
        image=Image.open(io.BytesIO(image_data))
        
        inf={
            file_name:"file_name",
            image.size:"dimension",
            image.format:"image_type",
            image.mode:"image_color",
            }
        result="\n".join([f"{K}:{v}" for k,v in info.items()])
        return f"image information:\n{result}"
    except Exception as e:
        return f"error during analysizr image:{str(e)}"






















