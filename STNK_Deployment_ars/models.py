from pydantic import BaseModel

class InterVL2Request(BaseModel):
    image_url_or_path_or_base64: str
    prompt: str

class InterVL2Response(BaseModel):
    response: str