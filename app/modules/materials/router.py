from fastapi import APIRouter

router = APIRouter(
    prefix="/materials",
    tags=["Materials"],
)

materials = []

@router.get("/")
def get_materials():
    return materials

@router.post("/")
def upload_material(data: dict):
    materials.append(data)
    return {
        "message": "Material uploaded successfully",
        "data": data
    }
